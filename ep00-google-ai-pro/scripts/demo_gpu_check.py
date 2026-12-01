"""15-second safe smoke test to verify your Google Colab cloud GPU via colab_offload.py.

Run locally:
  python scripts/colab_offload.py run --gpu T4 --script scripts/demo_gpu_check.py
  python scripts/colab_offload.py run --gpu L4 --script scripts/demo_gpu_check.py
"""
from __future__ import annotations

import platform
import subprocess


def main() -> None:
    print("=== Google Colab Cloud GPU Smoke Check ===", flush=True)
    print(f"Python: {platform.python_version()} | OS: {platform.platform()}", flush=True)
    try:
        import torch

        cuda_ok = torch.cuda.is_available()
        print(f"PyTorch: {torch.__version__} | CUDA available: {cuda_ok}", flush=True)
        if cuda_ok:
            name = torch.cuda.get_device_name(0)
            vram_gb = torch.cuda.get_device_properties(0).total_memory / (1024**3)
            print(f"GPU: {name} | VRAM: {vram_gb:.1f} GB", flush=True)
    except ImportError:
        print("PyTorch not installed in this runtime.", flush=True)

    res = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode == 0 and res.stdout.strip():
        print(f"nvidia-smi: {res.stdout.strip()}", flush=True)
    print("=== Done! colab_offload.py will now auto-stop this VM. ===", flush=True)


if __name__ == "__main__":
    main()
