# Freefall

> 开源语音与屏幕交互桌面 AI Agent，类似 Skydive；通过视觉理解、模型规划与安全校验执行鼠标键盘操作，支持多模型及 MCP 接入。

| 字段 | 内容 |
|---|---|
| 编号 | OSH-000001 |
| 登记时间 | 2026-12-17T21:44:32+08:00 |
| 分类 | AI 智能体 / Computer Use |
| 类型 | 开源项目、桌面软件 |
| 协议 | MIT |
| 版本 | v0.3.0 |
| 状态 | 已收藏、待测试 |
| 平台 | macOS 14+ Apple silicon；Windows x64、Linux x86_64 预览版 |

## 项目介绍

Freefall 是面向语音与屏幕交互的桌面智能体。通过连续屏幕捕获、语音转写、快速决策模型与规划模型协作，将动作流式送入安全校验与桌面执行器，再通过新屏幕帧反馈。支持 OpenAI、Anthropic、Gemini、OpenRouter、Ollama 等模型接口，以及 MCP 接入。各平台功能并不完全一致，Windows 本地模型与权限兼容性待实测。

## 使用场景

- **语音桌面控制**：通过自然语言请求打开软件、切换窗口、点击控件或滚动页面。
- **软件操作指导**：利用屏幕理解定位界面元素，辅助学习陌生软件；指导模式以官方实际平台支持为准。
- **重复性 GUI 自动化**：探索表单操作、网页导航等低风险重复任务，涉及发送、删除或付款时应人工确认。
- **Agent 技术研究**：研究实时语音、视觉定位、桌面执行、MCP 接入及本地模型组合。

以上是基于官方项目能力的典型应用方向，不代表已在 Windows 预览版实机验证。

## Windows 下载与安装

- [固定版本 MSI](https://github.com/walidboulanouar/freefall/releases/download/v0.3.0/Freefall-windows-x64.msi)
- [官方发布说明](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0) / [最新发布](https://github.com/walidboulanouar/freefall/releases/latest)
- 文件：Freefall-windows-x64.msi，30,965,847 bytes（29.53 MiB）。
- 官方发布时间：2026-12-17 06:43:31 UTC。
- SHA256：`3d8e58fe9de50db96f83176f8855cac56ed002b3a0c885660820832f03c96da9`
- 在下载目录运行 PowerShell：`Get-FileHash .\Freefall-windows-x64.msi -Algorithm SHA256`，对比上述值。
- MSI 包含客户端及核心；校验后双击安装。预览版未签名，不应盲目绕过 SmartScreen；请先核实来源和权限。使用云端模型可能上传屏幕与语音数据。

## 技术路线

语音/屏幕 → 决策与规划 → 安全门 → 鼠标键盘执行 → 屏幕反馈。

## 官方来源

- [GitHub README](https://github.com/walidboulanouar/freefall)
- [Release v0.3.0](https://github.com/walidboulanouar/freefall/releases/tag/v0.3.0)
- [官网](https://freefall.run/)

## 登记记录

2026-12-17：首次登记；官方发布元数据已核对，未实机安装，未审计源码或下载文件。
