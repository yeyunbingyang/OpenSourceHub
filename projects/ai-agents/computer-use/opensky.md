# Opensky

> 开源跨平台桌面 AI Agent，通过语音或文本理解屏幕、定位控件并执行电脑操作；支持 ChatGPT 登录、API、本地语音识别及本地模型。

| 字段 | 内容 |
|---|---|
| 编号 | OSH-000002 |
| 登记时间 | 2026-12-17T22:07:07+08:00 |
| 功能分类 | AI 智能体 / Computer Use |
| 类型 | 开源项目、桌面软件 |
| 协议 | MIT |
| 版本 | v0.9.0 |
| 状态 | 已收藏、待测试 |
| 平台 | Windows x64、macOS Apple silicon、Linux x64 |

## 项目介绍

Opensky 是 Skydive 类开源桌面智能体，通过语音或文字执行打开应用、点击、滚动、输入等操作。优先利用活动窗口控件信息定位目标，必要时结合截图与视觉模型。Windows 和 macOS 的 v0.9.0 内置语音识别；支持 ChatGPT 登录、API 密钥、自有模型服务及本地模式。

## 使用场景

- 语音控制桌面软件和浏览器，减少手动鼠标键盘操作。
- 屏幕标注、控件定位与操作指导，辅助学习软件。
- 重复 GUI 工作流录制与执行，重要操作保留人工确认。
- 本地 Computer Use 与多模型接入研究，测试语音、视觉及桌面控制组合。

## Windows 下载与安装

**推荐：Windows x64 EXE 安装版。** 适合当前 Windows、RTX 4060 Laptop 8GB、32GB RAM 配置；硬件性能与模型兼容性尚未实测。

- [EXE 安装版](https://github.com/saadkamal/opensky/releases/download/v0.9.0/Opensky-0.9.0-win-x64-Setup.exe)：187,201,912 bytes（178.53 MiB）。
- [ZIP 便携版](https://github.com/saadkamal/opensky/releases/download/v0.9.0/Opensky-0.9.0-win-x64.zip)：223,571,017 bytes（213.21 MiB）。完整解压后运行 Opensky.exe。
- 安装版 SHA256：`031d7b133ca0627a0963169d86b73eefac20b5500afcad61f8b03260768c07e8`
- 便携版 SHA256：`84857a05bd83cdfee9ce8b9e1ddfa73e258b822c82000c9cc37c5e8f7b66a776`
- 官方发布时间：2026-12-17T10:25:58Z。
- [官方 SHA256SUMS](https://github.com/saadkamal/opensky/releases/download/v0.9.0/SHA256SUMS)
- PowerShell 校验：`Get-FileHash .\Opensky-0.9.0-win-x64-Setup.exe -Algorithm SHA256`。
- 官方发布说明称 Windows 安装包已签名；尚未实际下载验证数字签名或文件哈希。

## 使用方式与技术路线

1. 运行 EXE 安装程序，按向导授权麦克风及必要权限。
2. 选择 Use ChatGPT、Keep it on this PC（官方说明一次约 1.9 GB 下载）、API key 或自有服务（Ollama、LM Studio 等）。
3. 使用 Ctrl+Space（默认快捷键，可修改），输入或说出任务，先用低风险指令测试。
4. 检查 Settings → Voice、Ask before，了解数据流向并保持高风险操作确认。

技术路线：语音/文本 → 本地识别或实时模型 → 控件定位/屏幕视觉 → 动作校验 → GUI 执行 → 反馈。云端实时会话可能发送麦克风和屏幕信息；具体功能以平台和模型实际支持为准。

## 官方来源

- [GitHub README](https://github.com/saadkamal/opensky)
- [官方发布](https://github.com/saadkamal/opensky/releases/tag/v0.9.0)
- [官网](https://saadkamal.github.io/opensky/)
- [本地运行指南](https://github.com/saadkamal/opensky/blob/v0.9.0/docs/local.md)

## 登记记录

2026-12-17：首次登记，官方发布元数据已核实，未实机安装或安全审计。
