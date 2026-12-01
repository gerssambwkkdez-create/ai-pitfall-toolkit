# AI 踩坑日志 · 开源实战工具箱（AI Pitfall Toolkit）

> 抖音 / B 站 / 小红书 **「AI 踩坑日志」** 全系列配套开源脚本、配置清单、Prompt 与跨 AI 工程模板。  
> 所有工具均为实战自用、开箱即用，持续随连载更新。觉得有用点个 **Star ⭐** 防走丢！

---

## 📦 连载目录

| 期数 | 主题 | 核心内容 | 直达目录 |
| :---: | :--- | :--- | :---: |
| **EP00** | **花 `$19.99` 订 Google AI Pro，隐藏超 `$200` 的 10 项权益实算** | 10 项权益官方入口、每月 `$10` 官方 API 赠金领法、**Colab 云显卡防漏电一键脚本**、AI Studio 盲审 Prompt、4 文件跨 AI 总线模板 | [进入 ep00-google-ai-pro/](./ep00-google-ai-pro/) |
| **EP01** | **工具拉满还越改越乱？开工前必建的 3 份救命文档** *(即将更新)* | `PRD.md` / `ARCH.md` / `RULES.md` 实战空白模板与防失控规则 | *Coming Soon* |

---

## ⚡ 新手一键下载方式（不会 Git 也能 10 秒拿走）

1. **网页打包下载**：点击本页面右上角绿色 **`<> Code`** 按钮 → 选择 **`Download ZIP`**，解压即可看到所有指南、模板与脚本。
2. **命令行克隆（开发者推荐）**：
   ```bash
   git clone https://github.com/gerssambwkkdez-create/ai-pitfall-toolkit.git
   cd ai-pitfall-toolkit/ep00-google-ai-pro
   ```

---

## 🛡️ 安全与开源说明

- 本仓库**不包含**任何个人 API Key、账号凭据或敏感信息；
- 所有脚本均采用 MIT 协议开源，欢迎自由修改与二次分发；
- 使用 `colab_offload.py` 调用 Google Colab 云显卡时，请务必确认最后一行输出 `Active assignments: 0`，避免后台闲置扣减算力单元（CU）。
