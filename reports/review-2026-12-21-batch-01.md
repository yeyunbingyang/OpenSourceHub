# GitHub Trending 项目审核记录：第一批（5 项）

- 审核日期：2026-12-21
- 范围：今日汇总中新增的前 5 个候选项目
- 审核方式：核对官方 GitHub README、LICENSE、项目元数据及文档；不执行第三方代码或安装脚本。
- 结论性质：本报告是审核建议，不等于正式批准入库。5 项仍保留在 inbox 的 pending 状态，等待维护者最终审批。

## 总览

| 候选 ID | 项目 | 建议分类 | 审核建议 |
|---|---|---|---|
| IN-2cea992e444a | [ag-ui](https://github.com/ag-ui-protocol/ag-ui) | ai-agents / agent-frameworks | 通过（建议批准） |
| IN-f9d109b36990 | [jcode](https://github.com/1jehuang/jcode) | ai-agents / coding-agents | 有条件通过 |
| IN-f7e80c5b258e | [ds4 / DwarfStar](https://github.com/antirez/ds4) | ai-models / local-inference | 有条件通过 |
| IN-8e6e9a9cb1ca | [agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | ai-agents / skills-mcp | 有条件通过 |
| IN-fe144c269fb7 | [harness2](https://github.com/google-research/harness2) | ai-agents / agent-frameworks | 有条件通过 |

## 1. AG-UI

- 官方证据：README 描述其为双向、事件驱动的 Agent-应用交互协议；明确区分 AG-UI、MCP 与 A2A 的职责；标注 1.0 规范稳定并提供 TypeScript、Python、.NET SDK。
- 许可：MIT。
- 用途：把 Agent 的流式事件、工具调用、共享状态和人工介入事件统一传递到 Web、移动端、终端或聊天客户端。
- 风险/限制：它是协议，不是完整 Agent 框架或 UI 组件库；模板示例会调用 OpenAI API，使用者需自行配置密钥和承担费用。
- 建议：通过；归入 ai-agents / agent-frameworks。
- 验证边界：未安装 SDK、未运行示例。

## 2. jcode

- 官方证据：README 描述 Rust 编写的 coding-agent harness、共享后台进程、多 Agent swarm、跨会话消息和协作冲突提示；提供 Windows PowerShell 安装说明。
- 许可：MIT。
- 用途：在大型代码库中并行运行多个编码 Agent；研究低开销会话调度。
- 风险/限制：README 安装方式包含远程脚本管道执行（curl | bash、irm | iex）；执行前应先检查脚本和发布来源。Agent 工具权限、文件修改隔离与回滚仍需实机验证。性能对比属于项目方自述。
- 建议：有条件通过；归入 ai-agents / coding-agents。
- 验证边界：未执行安装脚本、未运行二进制或独立复测基准。

## 3. ds4 / DwarfStar

- 官方证据：README 描述其为面向少数指定模型的原生本地推理引擎，不是通用 GGUF runner；提供 Metal、CUDA、ROCm 路径以及 CLI、Agent、HTTP server。
- 许可：MIT；保留 GGML 作者版权声明，README 说明部分代码/布局/内核参考或适配自 llama.cpp/GGML。
- 用途：在高内存 Mac、DGX Spark、Strix Halo 或多 GPU CUDA 环境研究指定模型的本地推理。
- 风险/限制：硬件门槛高、模型范围窄；README 明确标注 Beta，可能出现不稳定和回归。模型权重许可需按模型上游另行核验。
- 建议：有条件通过；归入 ai-models / local-inference。
- 验证边界：未下载模型、未编译运行、未验证性能数字。

## 4. Agentic Awesome Skills

- 官方证据：README 描述 3,882+ 可安装 Skills，提供 SKILL.md、目录检索和选择能力；兼容 Codex、Claude Code、Cursor、Gemini CLI 等。LICENSE 与 LICENSE-CONTENT 区分原始代码/工具 MIT、原始文字 CC BY 4.0，并声明导入技能受第三方条款约束。
- 用途：检索并筛选可复用 Agent Skills；为选定技能建立独立审核记录。
- 风险/限制：主仓库 MIT 不代表所有导入技能的许可；每个技能和引用资产均需检查来源与许可。SKILL.md 可影响 Agent 行为，安装前应审查提示注入、命令执行、网络访问、凭据读取和文件操作。应固定 release/tag 与 commit。
- 建议：有条件通过，作为技能目录收录；具体技能不随目录自动背书。归入 ai-agents / skills-mcp。
- 验证边界：未安装或执行任何技能。

## 5. Harness²

- 官方证据：README 描述开放世界任务中的递归 Agent harness 优化，支持并行/顺序递归、OpenCode/Codex executor，以及 JobBench、LAB、WorkBuddy-Bench；提供 deterministic demo 与模型评测流程。
- 许可：Apache-2.0；第三方代码、基准和数据集遵循各自上游许可。README 声明并非 Google 官方支持产品。
- 用途：研究 Agent harness 自动改进、递归优化和证据驱动的 prompt/tool/skills 调整；复现实验。
- 风险/限制：属于研究/评测框架而非普通用户一键产品；模型评测可能产生 API 费用。README 提示执行器网络访问不受限、Codex sandbox disabled，运行前应限制网络和权限，避免访问基准答案/评分标准。
- 建议：有条件通过；归入 ai-agents / agent-frameworks。
- 验证边界：未安装依赖、未运行 demo/benchmark，未独立验证论文结果。

## 本批结论

- 建议通过：1 项（AG-UI）。
- 有条件通过：4 项（jcode、DwarfStar、Agentic Awesome Skills、Harness²）。
- 暂缓/拒绝：0 项。
- 正式批准入库：0 项。
- inbox 状态：5 项仍为 pending；审核结论只记录在 review 字段，未改变正式资源库 registry.json。

## 官方来源

- https://github.com/ag-ui-protocol/ag-ui
- https://github.com/1jehuang/jcode
- https://github.com/antirez/ds4
- https://github.com/sickn33/agentic-awesome-skills
- https://github.com/google-research/harness2
