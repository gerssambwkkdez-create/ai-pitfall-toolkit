# EP00 · Google AI Pro（`$19.99/月`）10 项隐藏权益榨干指南与防漏电工具包

> 配套视频：**《90% 的人都不知道！19.99 刀谷歌 Pro，藏了超 200 刀权益》**（抖音：AI 踩坑日志）  
> 目标：把 `$19.99` 背后隐藏的 **10 大权益（真实市价合计超 `$204/月`）** 一次领齐，并用防漏电脚本把重负载安全甩上 Colab 云显卡，省下 **70%–80%** 的本地编程额度。

---

## 📂 本期文件一览

| 文件 / 目录 | 用途 |
| :--- | :--- |
| [README.md](./README.md) | 你正在看的一页纸完整配置指南（10 项官方入口 + `$10` 赠金领法 + 避坑清单） |
| [scripts/colab_offload.py](./scripts/colab_offload.py) | **Colab 云显卡防漏电一键遥控脚本**（自动上传输入 / 下载产物 / 修复 Windows 代理 `SSLEOFError` / `finally` 强制 `colab stop` 防空跑） |
| [scripts/demo_gpu_check.py](./scripts/demo_gpu_check.py) | **15 秒新手测试脚本**：一键验证你的 Colab 云端 NVIDIA GPU 型号与显存，跑完自动关机 |
| [prompts/ai_studio_blind_review.md](./prompts/ai_studio_blind_review.md) | **AI Studio 免费百万上下文盲审 Prompt**（含短视频 6 维度逐秒审片 + 纯代码架构体检双版） |
| [templates-4-file-bus/](./templates-4-file-bus/) | **跨 AI 零复制互通 4 文件空白模板**（`CONTEXT.md` / `STATUS.md` / `INBOX.md` / `HANDOFF.md`） |

---

## 一、10 大权益与官方直达入口总表（`$19.99` → `$204+`）

| 序号 | 权益项目 | Pro 订阅实际包含（2026 最新） | 真实市价 | 官方入口 / 领取位置 |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **反重力（Antigravity）+ Jules** | 订阅高配 Agent 编程额度 + 异步云端代码代理 Jules | `$20` | 本地 IDE + https://jules.google |
| **2** | **网页端 Gemini + 全家桶 AI** | 旗舰模型、百万上下文、Deep Research + Gmail/Docs/表格/Chrome 内置 AI（不抢本地编程额度） | `$20` | https://gemini.google.com |
| **3** | **NotebookLM Pro** | 专业大知识库 + 扩展音频播客 / 视频概览额度 | `$10` | https://notebooklm.google.com |
| **4** | **AI Studio + 每月 `$10` 官方 API 赠金** | 百万上下文审片池 + **每月实送 `$10` 官方 API / Cloud 现金赠金**（有效 12 个月，可跨月叠加） | `$10` | https://aistudio.google.com |
| **5** | **Colab `200 CU/月` 云端显卡** | 每月 **200 算力单元** ≈ **103 小时 NVIDIA L4 24GB**（或约 170 小时 T4 16GB） | `$75` | https://colab.research.google.com |
| **6** | **Google One `5 TB` 超大云盘** | Drive / 相册 / 邮箱通用 **5 TB**，支持最多 5 人家庭组共享 | `$25` | https://one.google.com |
| **7** | **Google Flow 视频/音乐生成** | 每月 **1,000 Flow 积分** 生成 Veo 视频与音乐（原 Whisk 已并入 Flow） | `$15` | https://labs.google/flow |
| **8** | **YouTube Premium Lite** *(部分地区含)* | 大多数非音乐视频免广告、后台播放与离线下载 | `$9` | https://one.google.com/benefits |
| **9** | **Google Home Premium** *(部分地区含)* | 原 Nest Aware 标准版，智能家居扩展录像与 AI 自动化 | `$10` | https://one.google.com/benefits |
| **10** | **Google Health Premium** *(部分地区含)* | 原 Fitbit Premium + Gemini 健康教练与睡眠洞察 | `$10` | https://one.google.com/benefits |

---

## 二、最容易漏领的 2 项核心权益实操步骤

### 1. 领取每月 `$10` 官方 API / Cloud 赠金（不点领会白浪费）
1. 登录 [Google AI Studio](https://aistudio.google.com/)，确认当前账号已开通 Google AI Pro；
2. 点击左侧导航栏的 **Developer / 开发者权益** 或打开 https://developers.google.com/program 激活 Pro 附带的 **Google Developer Program Premium** 权益；
3. 每月手动领取 **`$10` API / Cloud 信用抵扣券**（单笔有效 12 个月，可跨月累积，自动抵扣 Gemini API 或 Google Cloud 账单）。

### 2. 5 分钟接通本地命令行遥控 Colab 云端显卡（防漏电）

#### 第 1 步：安装官方 `google-colab-cli`（需要 Python 3.10+）
```bash
pip install -U google-colab-cli
```

#### 第 2 步：首次 OAuth 登录并检查算力余额（零扣费）
```bash
python scripts/colab_offload.py check
```
> **Windows 避坑提醒**：`colab_offload.py` 会自动读取 Windows 系统代理并把 `HTTPS_PROXY` 协议头规范为 `http://127.0.0.1:<端口>`，避免 Python `requests` 报错 `SSLEOFError`。首次运行会弹出浏览器 Google 授权页面，登录你的 Pro 账号后凭证会自动保存在系统凭据管理器中。

看到如下输出即配置成功：
```text
Current balance: 200.00 compute units
Usage rate: 0.00/hr
Active assignments: 0
```

#### 第 3 步：先跑一遍 15 秒安全测试脚本验证显卡连通
```bash
python scripts/colab_offload.py run --gpu T4 --script scripts/demo_gpu_check.py
```
*(若想体验 24G L4，把 `--gpu T4` 改为 `--gpu L4` 即可。)*

#### 第 4 步：正式上云跑重活（自动上传素材 + 拉回产物 + 强制关机防漏电）
```bash
python scripts/colab_offload.py run --gpu L4 \
  --script your_gpu_job.py \
  --upload ./input.flac=/content/input.flac \
  --download /content/result.json \
  --out-dir ./output
```

> **实战避坑 3 条**：
> 1. 无论远程脚本成功还是中途报错，`colab_offload.py` 的 `finally` 块都会强制执行 `colab stop` 并复查 `sessions` 与 `usage`；**每次跑完请留意末尾必须是 `Active assignments: 0`**；
> 2. 如果某时段节点内 `L4` 队列拥堵导致分配超时，直接切 `--gpu T4`（16GB 显存秒开，且每小时 CU 消耗更低）；
> 3. 几十秒的轻量单次任务放本地即可；攒一批重活（Demucs 分轨、Whisper 字级对齐、开源 TTS 批跑、重度生图/3D）再开一次云卡集中跑完秒关，算力利用率最高。

---

## 三、3 步跑通「AI Studio 免费百万上下文审片 + 四文件回流」
1. 把 [templates-4-file-bus/](./templates-4-file-bus/) 里的 4 个 Markdown 复制到你项目的 `.ai/` 目录；
2. 打开 [Google AI Studio](https://aistudio.google.com/)，拖入你的高清视频或项目代码 + `.ai/CONTEXT.md`，粘贴 [prompts/ai_studio_blind_review.md](./prompts/ai_studio_blind_review.md)；
3. 把输出的问题清单粘进 `.ai/INBOX.md`，回到本地 IDE 只需说一句：`读取 .ai/CONTEXT.md 和 .ai/INBOX.md，逐项修复`——把昂贵的本地编程额度 100% 留在刀刃上！
