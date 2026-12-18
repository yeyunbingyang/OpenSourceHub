# ffmpeg-skill

- 编号：OSH-000047
- 登记时间：2026-12-19T01:14:00+08:00
- 一级分类 / 二级分类：视频处理 / editing
- 资源类型：开源项目、CLI 工具、插件
- 平台：Windows、macOS、Linux（上游提供安装说明，尚未实机验证）
- 标签：FFmpeg、Agent Skill、MCP、视频剪辑、音频处理、自动化、质量验证
- 协议：MIT
- 版本：v4.40.29
- 状态：待测试

## 项目介绍

ffmpeg-skill 是面向 AI 编码 Agent 的本地视频与音频处理技能。它将 FFmpeg / FFprobe 的常见工作封装为结构化脚本和 MCP 工具，让 Agent 能够根据自然语言需求执行剪辑、转码、字幕、音频处理和平台化导出。

项目强调“探测素材 → 执行编辑 → 检查结果”的闭环。Agent 先读取媒体真实参数，再调用具有类型化参数的工具；处理完成后检查输出文件，并在画面发生变化时生成联系表供视觉复核。它负责执行和测量，不替用户决定哪些片段值得保留，也不替代人工审美判断。

项目 README 当前列出 41 个工具，MCP 默认公开核心 12 个工具以控制客户端上下文规模；完整工具集可通过配置公开。项目同时提供本地 HTML Review Page，用于查看素材、编辑步骤、输出预览与时间线，并整理修改意见。

## 使用场景

- 让 Codex、Claude Code 或 Cursor 根据自然语言指令完成视频裁剪、拼接、横竖屏适配及平台导出。
- 为视频自动添加字幕、卡拉 OK 高亮、图文叠加，并处理静音片段与音频响度。
- 在本地批量处理视频和音频素材，避免将原始媒体上传到云端服务。
- 通过 FFprobe、交付检查和画面联系表验证输出文件的时长、分辨率、帧率及音频参数。

## 核心能力与技术原理

- **媒体探测：** 使用 FFprobe 读取时长、帧率、分辨率、色彩和音轨信息，避免仅根据文件名猜测素材属性。
- **视频编辑：** 提供裁剪、拼接、速度调整、画幅适配、旋转、稳定、HDR 转 SDR、图形叠加和多机位同步等工具。
- **字幕与音频：** 支持 SRT / 文本字幕、动态字幕、静音检测与移除、音频清理、响度标准化和音画同步。
- **平台导出：** 提供 TikTok、Reels、Shorts、YouTube、X、LinkedIn、Facebook、Podcast 和 Audiogram 等模板。
- **质量验证：** 对生成文件再次探测，并按目标平台检查格式、时长、画幅、帧率及响度；画面编辑可生成联系表供 Agent 检查。
- **MCP 接口：** 工具定义由同一套 CLI 参数解析器派生，减少命令行参数与 MCP Schema 不一致的风险。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/kajisho5/ffmpeg-skill
- 官方网站：https://kajisho5.github.io/ffmpeg-skill/
- 最新 Release：https://github.com/kajisho5/ffmpeg-skill/releases/latest
- 登记版本：v4.40.29（2026-12-18 发布）
- 固定版本：https://github.com/kajisho5/ffmpeg-skill/releases/tag/v4.40.29
- npm：https://www.npmjs.com/package/ffmpeg-skill

当前 Release 未提供 GitHub 二进制附件；项目通过 npm / npx 分发。未登记未经核实的安装包或 SHA256。

## 安装方式与安全注意事项

快速安装并为检测到的 Agent 配置技能：

```bash
npx ffmpeg-skill setup
```

仅安装 Skill：

```bash
npx ffmpeg-skill
```

检查本机 FFmpeg 环境：

```bash
npx ffmpeg-skill doctor
```

上游要求 Node.js 16+ 和 Python 3.10+；FFmpeg / FFprobe 需为 6.1 或更新版本。Windows、macOS、Linux 的 FFmpeg 安装方式请以官方 README 为准。

安全边界：
- 默认在本机处理媒体文件，不要求上传到云端。
- 工具使用类型化参数构建 FFmpeg 命令，不接受调用方直接传入任意 filter graph。
- 项目声明会拒绝将输出目标指向已声明的输入源文件；覆盖已有输出需要显式参数。
- 不要对来源不明的媒体或脚本放宽系统权限；安装与执行前应审阅上游代码和依赖。
- 本档案仅依据公开文档登记，尚未完成本机安装、媒体样例测试或安全审计。

## 使用记录与版本变更

- 2026-12-19：首次登记，记录上游最新 Release v4.40.29。
- 当前状态：待测试；未执行安装、转码或 MCP 联调。

## 软件展示

官方 README 提供字幕动画、画幅重构、静音移除、响度处理及 Review Page 截图 / 演示。展示素材见官方仓库 README 与 docs/demos.md。

## 运行环境与优势限制

**优势**
- 本地优先，不依赖云端 API Key。
- Agent 可通过 Skill 或 MCP 调用统一工具集。
- 覆盖视频、音频和多平台交付，且强调输出验证。
- 既可独立使用，也可接入更完整的视频制作 Agent 流程。

**限制**
- 该工具主要负责媒体执行和测量，不负责判断故事结构、亮点选择或最终审美。
- 字幕转写依赖另行安装的本地语音识别引擎；不是所有功能都由基础安装自动具备。
- FFmpeg 构建所含编码器、滤镜和授权组件可能影响部分功能；需用 doctor 检查当前环境。
- OpenSourceHub 尚未进行 Windows / macOS / Linux 实机兼容性验证。

## 相关项目及官方来源

- [Cinetic](https://github.com/Leonxlnx/cinetic)（OSH-000046）：面向编码 Agent 的动效与视频制作技能；ffmpeg-skill 可作为本地媒体处理与交付验证工具。
- FFmpeg：https://ffmpeg.org/
- 官方使用场景：https://github.com/kajisho5/ffmpeg-skill/tree/main/docs/use-cases
- 官方工具文档：https://github.com/kajisho5/ffmpeg-skill/blob/main/references/scripts.md
- 官方安全说明：https://github.com/kajisho5/ffmpeg-skill/blob/main/SECURITY.md
