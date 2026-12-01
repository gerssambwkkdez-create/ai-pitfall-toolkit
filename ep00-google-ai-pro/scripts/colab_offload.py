"""Safe Google Colab GPU offload wrapper with mandatory auto-shutdown & file transfer guard.

Designed for Google AI Pro ($19.99/mo, 200 CU/month ≈ 103h L4 GPU) so remote L4/T4
run-times NEVER stay idle burning compute units after a job finishes or fails, while
safely uploading input files and downloading remote outputs before VM teardown.

Usage:
  python scripts/colab_offload.py check
  python scripts/colab_offload.py run --gpu L4 --script path/to/gpu_job.py
  python scripts/colab_offload.py run --gpu L4 --script path/to/gpu_job.py \
      --upload local/in.flac=/content/in.flac \
      --download /content/out.json --out-dir ./cache/music
  python scripts/colab_offload.py run --gpu L4 --script path/to/gpu_job.py -- --batch-size 8
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def _build_env() -> dict[str, str]:
    """Auto-inherit Windows system proxy into HTTP(S)_PROXY so Python requests never hits SSLEOFError."""
    env = os.environ.copy()
    env.setdefault("COLAB_CLI_REQUEST_TIMEOUT", "180")
    if env.get("HTTPS_PROXY") or env.get("HTTP_PROXY"):
        for key in ("HTTP_PROXY", "HTTPS_PROXY"):
            val = env.get(key, "")
            if val.startswith("https://127.0.0.1") or val.startswith("https://localhost"):
                env[key] = "http://" + val[len("https://") :]
        return env
    if sys.platform == "win32":
        try:
            import winreg

            with winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Internet Settings",
            ) as key:
                enabled, _ = winreg.QueryValueEx(key, "ProxyEnable")
                server, _ = winreg.QueryValueEx(key, "ProxyServer")
            if enabled and server:
                proxy = server.strip()
                if "=" in proxy:
                    # Handle per-protocol strings like "http=127.0.0.1:7688;https=127.0.0.1:7688"
                    parts = dict(p.split("=", 1) for p in proxy.split(";") if "=" in p)
                    proxy = parts.get("https") or parts.get("http") or next(iter(parts.values()))
                if not proxy.startswith(("http://", "https://", "socks")):
                    proxy = f"http://{proxy}"
                elif proxy.startswith("https://"):
                    proxy = "http://" + proxy[len("https://") :]
                env["HTTP_PROXY"] = proxy
                env["HTTPS_PROXY"] = proxy
        except Exception:
            pass
    return env


def run_cmd(
    args: list[str],
    check: bool = True,
    capture_output: bool = False,
) -> subprocess.CompletedProcess:
    print(f"[colab-offload] $ {' '.join(args)}", flush=True)
    return subprocess.run(
        args,
        check=check,
        env=_build_env(),
        capture_output=capture_output,
        text=capture_output,
    )


def ensure_cli() -> str:
    exe = shutil.which("colab")
    if not exe:
        sys.exit(
            "ERROR: `colab` CLI not found on PATH. Install via:\n"
            "  pip install -U google-colab-cli\n"
            "Then sign in once via:\n"
            "  colab usage"
        )
    return exe


def _session_is_active(exe: str, session: str) -> bool:
    res = subprocess.run(
        [exe, "sessions"],
        env=_build_env(),
        capture_output=True,
        text=True,
        check=False,
    )
    return session in (res.stdout or "")


def cmd_check() -> None:
    exe = ensure_cli()
    run_cmd([exe, "version"], check=False)
    print("\n--- Account Compute Units (Google AI Pro: 200 CU/mo) ---")
    run_cmd([exe, "usage"], check=False)
    print("\n--- Active Colab Sessions (verify 0 leaked GPUs!) ---")
    run_cmd([exe, "sessions"], check=False)


def _parse_upload_spec(spec: str) -> tuple[Path, str]:
    if "=" in spec:
        local_str, remote_path = spec.split("=", 1)
    else:
        local_str = spec
        remote_path = f"/content/{Path(spec).name}"
    local_path = Path(local_str).resolve()
    if not local_path.exists():
        sys.exit(f"ERROR: upload file not found: {local_path}")
    return local_path, remote_path


def cmd_run(
    script_path: str,
    session: str,
    gpu: str,
    timeout: float,
    uploads: list[str],
    downloads: list[str],
    out_dir: str,
    envs: list[str],
    script_args: list[str],
    debug: bool = False,
) -> None:
    exe = ensure_cli()
    base_cli = [exe, "--logtostderr"] if debug else [exe]
    p = Path(script_path).resolve()
    if not p.exists():
        sys.exit(f"ERROR: script not found: {p}")

    parsed_uploads = [_parse_upload_spec(u) for u in uploads]
    use_managed_session = bool(parsed_uploads)
    need_keep = bool(downloads) or use_managed_session

    if not need_keep:
        print(
            "[colab-offload] Note: ephemeral mode (`colab run` auto-releases VM on exit). "
            "Pass `--download /content/file` or write to Google Drive if you need output files.",
            flush=True,
        )

    try:
        if use_managed_session:
            new_cmd = [*base_cli, "new", "-s", session]
            if gpu.upper() != "CPU":
                new_cmd.extend(["--gpu", gpu.upper()])
            run_cmd(new_cmd, check=True)

            for local_path, remote_path in parsed_uploads:
                print(
                    f"[colab-offload] Uploading {local_path} -> {remote_path}",
                    flush=True,
                )
                run_cmd(
                    [*base_cli, "upload", "-s", session, str(local_path), remote_path],
                    check=True,
                )

            exec_cmd = [*base_cli, "exec", "-s", session, "--timeout", str(timeout)]
            for kv in envs:
                exec_cmd.extend(["--env", kv])
            exec_cmd.extend(["-f", str(p)])
            run_cmd(exec_cmd, check=True)
        else:
            cmd = [*base_cli, "run", "-s", session, "--timeout", str(timeout)]
            if need_keep:
                cmd.append("--keep")
            if gpu.upper() != "CPU":
                cmd.extend(["--gpu", gpu.upper()])
            for kv in envs:
                cmd.extend(["--env", kv])
            cmd.append(str(p))
            if script_args:
                cmd.extend(script_args)
            run_cmd(cmd, check=True)

        if downloads:
            dst_root = Path(out_dir).resolve()
            dst_root.mkdir(parents=True, exist_ok=True)
            for remote_path in downloads:
                local_target = dst_root / Path(remote_path).name
                print(
                    f"[colab-offload] Downloading {remote_path} -> {local_target}",
                    flush=True,
                )
                run_cmd(
                    [*base_cli, "download", "-s", session, remote_path, str(local_target)],
                    check=True,
                )
    finally:
        # Belt-and-suspenders ZERO-LEAK SHUTDOWN GUARD
        if need_keep or _session_is_active(exe, session):
            print(
                f"\n[colab-offload] Stopping remote session '{session}' to prevent idle CU burn...",
                flush=True,
            )
            run_cmd([exe, "stop", "-s", session], check=False)
        else:
            print(
                f"\n[colab-offload] Remote session '{session}' already released cleanly.",
                flush=True,
            )
        print("[colab-offload] Verifying active sessions & CU balance:", flush=True)
        run_cmd([exe, "sessions"], check=False)
        run_cmd([exe, "usage"], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Zero-leak Google Colab GPU job runner with upload/download & auto-stop guard"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="Check colab CLI version, CU balance, and active sessions")

    p_run = sub.add_parser("run", help="Run a Python script on Colab GPU and guarantee auto-stop")
    p_run.add_argument("--script", required=True, help="Local Python script to run on Colab")
    p_run.add_argument("--session", default="douyin-gpu-worker", help="Colab session name")
    p_run.add_argument("--gpu", default="L4", help="Accelerator: L4, T4, A100, or CPU")
    p_run.add_argument(
        "--timeout",
        type=float,
        default=180.0,
        help="Idle output timeout seconds (0=no limit)",
    )
    p_run.add_argument(
        "--upload",
        action="append",
        default=[],
        help="Upload local file before running: local_path=/content/remote_path (repeatable)",
    )
    p_run.add_argument(
        "--download",
        action="append",
        default=[],
        help="Remote file path to download before VM shutdown (repeatable, e.g. /content/out.wav)",
    )
    p_run.add_argument(
        "--out-dir",
        default=".",
        help="Local directory for --download outputs (default: current directory)",
    )
    p_run.add_argument(
        "--env",
        action="append",
        default=[],
        help="Environment variable KEY=VALUE passed into remote kernel (repeatable)",
    )
    p_run.add_argument(
        "--debug",
        action="store_true",
        help="Pass --logtostderr to colab CLI for verbose HTTP tracing",
    )
    p_run.add_argument(
        "script_args",
        nargs=argparse.REMAINDER,
        help="Optional extra args forwarded to the remote script in `colab run` mode (prefix with --)",
    )

    args = parser.parse_args()
    if args.cmd == "check":
        cmd_check()
    elif args.cmd == "run":
        forwarded = list(args.script_args)
        if forwarded and forwarded[0] == "--":
            forwarded = forwarded[1:]
        cmd_run(
            args.script,
            args.session,
            args.gpu,
            args.timeout,
            args.upload,
            args.download,
            args.out_dir,
            args.env,
            forwarded,
            args.debug,
        )


if __name__ == "__main__":
    main()
