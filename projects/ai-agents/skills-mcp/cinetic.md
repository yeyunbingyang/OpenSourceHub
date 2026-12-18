# Cinetic

- 编号：OSH-000046
- 登记时间：2026-12-19T01:10:00+08:00
- 一级分类 / 二级分类：AI 智能体 / skills-mcp
- 资源类型：开源项目、插件
- 平台：Windows / macOS / Linux（本地工具链；具体依赖因工作流而异）
- 标签：Coding Agent、Agent Skill、Motion Design、动态图形、视频制作、Remotion、FFmpeg、音画设计
- 协议：MIT
- 版本：v3.0.0
- 状态：待测试

## 项目介绍

面向 Codex、Claude Code 等 Coding Agent 的动态图形与视频制作技能。Cinetic Studio 将创作 brief 转化为脚本、动态排版、合成特效、音乐音效与导出审查，并交付可继续修改的影片及源代码。

Cinetic v3 的核心是 Cinetic Studio：它面向新视频创作，适配用户选择的渲染器；仓库同时保留 Cinetic 2 Remotion kit，供已有 React / Remotion 工程继续使用。项目交付目标不仅是 MP4 成片，也包括可编辑的工程源代码。

## 使用场景

- 为软件产品、开源项目和新功能制作发布宣传片与功能演示视频
- 让 Coding Agent 根据文字 brief 规划镜头、动态图形、动态字体和音画节奏
- 制作无声科普动画、产品更新短片及可循环的动态图形
- 通过节奏分析、音频比较和导出检查改进视频成片质量

以上场景依据官方 README、Studio field guide 与版本说明整理；尚未在本机安装或实机渲染验证。

## 核心能力与技术原理

- **脚本与导演规划**：从 brief 提炼叙事、镜头节奏、视觉规则和文字阅读时间。
- **动态图形与排版**：提供动态字体、轮廓变换、遮罩、合成转场及多种运动效果。
- **音画设计**：辅助筛选音乐、匹配节奏、比较混音、安排音效并生成来源与授权记录。
- **成片审查**：分析节奏与低活动区间，检查转场、画面连续性、编码输出和文字阅读节奏。
- **可编辑交付**：保留影片源代码，便于后续调整文案、颜色、镜头和动画。
- **两代工作流**：v3 Studio 使用 Python 3.10+ 与 FFmpeg 等本地工具；Cinetic 2 基于 Remotion，需要 Node.js 22+、FFmpeg 6+。

## 官方仓库、网站及软件下载

- 官方仓库：https://github.com/Leonxlnx/cinetic
- 最新发布入口：https://github.com/Leonxlnx/cinetic/releases/latest
- 当前登记版本：v3.0.0
- 发布说明：https://github.com/Leonxlnx/cinetic/blob/main/CHANGELOG.md
- Studio 使用指南：https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md
- 安装方式：`npx skills add Leonxlnx/cinetic --skill cinetic-studio`
- Codex 插件：`codex plugin marketplace add Leonxlnx/cinetic`，然后 `codex plugin add cinetic@cinetic`
- Claude Code 插件：`/plugin marketplace add Leonxlnx/cinetic`，然后 `/plugin install cinetic@cinetic`
- 未登记独立 Windows 安装包；该项目主要以 Agent Skill / 插件及本地开发工具形式分发。

## 安装方式与安全注意事项

安装前阅读官方 README 和 Studio 指南。Studio 本地工具链要求 Python 3.10+、FFmpeg（含 ffprobe）；完整工具集还涉及 NumPy、SciPy、Skia、HarfBuzz 与 OpenCV 等依赖。Cinetic 2 Remotion kit 的环境要求与 Studio 不同，需 Node.js 22+、FFmpeg 6+，首次渲染会下载 Remotion 所需的 Chromium。

音乐、音效目录提供来源链接而非将所有素材统一打包；发布作品前应逐项核对录音素材许可并保留要求的署名。登记不代表安全审计或实机测试。

## 使用记录与版本变更

- 首次登记版本：v3.0.0（官方 CHANGELOG 的 3.0.0 版本记录）
- 登记时间：2026-12-19T01:10:00+08:00
- 当前状态：待测试，尚无本机安装、渲染或质量验收记录。
- v3.0.0：推出 Cinetic Studio，覆盖创意规划、动态图形、音画设计与导出审查；保留 Cinetic 2 Remotion kit。

## 软件展示

- 官方演示：README 提供约 60 秒的 Cinetic v3 发布影片及 GIF 预览。
- 发布影片：https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3-launch.mp4
- 该演示用于展示项目能力，不代表本地环境已完成验证。

## 运行环境与优势限制

- Agent 集成：README 明确提供 Codex 与 Claude Code 插件安装方式，并支持独立 Agent Skill 安装。
- Studio：Python 3.10+、FFmpeg 与 ffprobe；完整本地工具集需安装可选 Python 依赖。
- Cinetic 2：Node.js 22+、FFmpeg 6+；首次渲染使用 Remotion headless Chromium。
- 优势：将视频导演、动态图形、声音设计和成片审查串联进 Coding Agent 工作流，且保留可编辑源代码。
- 限制：需要本地渲染环境与依赖配置；音乐及音效素材有各自授权条件；尚未实机验证性能、兼容性与输出质量。

## 相关项目及官方来源

- Remotion（OSH-000022）：可作为 Cinetic 2 工程套件相关的视频渲染技术。
- 官方仓库：https://github.com/Leonxlnx/cinetic
- 官方 README：https://github.com/Leonxlnx/cinetic/blob/main/README.md
- Studio 指南：https://github.com/Leonxlnx/cinetic/blob/main/docs/studio.md
- 版本记录：https://github.com/Leonxlnx/cinetic/blob/main/CHANGELOG.md
