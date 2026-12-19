# OpenSourceHub

个人开源项目与软件资源管理中心 · Markdown + HTML

**🌐 在线预览：[https://yeyunbingyang.github.io/OpenSourceHub/](https://yeyunbingyang.github.io/OpenSourceHub/)**

[进入在线页面](https://yeyunbingyang.github.io/OpenSourceHub/) · [Pages 部署记录](https://github.com/yeyunbingyang/OpenSourceHub/actions/workflows/pages.yml)

> 数据源：每项资源一份 Markdown 档案 + `registry.json` 结构化索引；`index.html` 由构建脚本生成，可离线直接打开，不依赖服务器或第三方 CDN。当前共登记 **43** 个项目，覆盖 **12** 个功能分类。

## 界面与功能

- **发现（首页）**：浅蓝主题与 Canvas 功能方向气泡图谱（12 个方向 + 项目数量，默认静止，拖动旋转、悬停查看数据、点击进入分类），保留首页介绍和搜索；按分类和平台浏览。
- **资源库**：双列卡片网格，支持关键词、子分类、资源类型、平台、状态筛选与排序；卡片展示联网更新的 Stars、分类标签、版本、协议、平台与收录日期，点击进入离线详情档案。
- **GitHub 热门项目**：左侧榜单导航（日榜 / 周榜 / 月榜 / 新项目 Top 50 / Stars Top 100 / 全部历史），右侧排名卡片默认展示中文项目说明，详细 GPT 项目研究可展开；仅展示 GitHub Trending 日/周/月榜、Stars 总榜、新项目搜索与历史报告，标注快照时间、统计口径与数据来源链接。
- **提示词**：打开即可阅读、复制唯一的 GitHub 热门项目维护提示词，在有 GitHub 写入权限的网页端 GPT 会话中补写项目说明或更新榜单。
- **详情与档案**：完整离线 Markdown 档案、官方来源、安装包信息与相关项目；未登记已核实 Windows 安装包时明确提示。
- **维护入口**：软件中心、下载中心、版本中心、待审核中心与管理规范保留在页脚，旧入口继续兼容。

## 快速入口

- [在线资源中心（GitHub Pages）](https://yeyunbingyang.github.io/OpenSourceHub/)
- [HTML 可视化资源库](index.html)
- [项目与软件分类规范](categories/README.md)
- [Pixel Game Craft 像素游戏制作专题](projects/game-development/pixel-art/pixel-game-craft-ecosystem.md)
- [统一注册索引](registry.json)
- [新增资源模板](templates/resource.md)
- [Agent 维护入口](AGENTS.md)
- [界面设计规范](DESIGN.md)
- [维护与 Pages 部署手册](docs/maintenance.md)
- [开发工作流与技能来源](docs/development-workflow.md)
- [界面模板](templates/index.html)
- [建设版本记录](docs/versions.json)
- [上游检测快照](updates.json)
- [待审核队列](inbox.json)
- [批量采集脚本](scripts/intake.py)
- [版本追踪脚本](scripts/track_releases.py)（本地手动运行）
- [自动校验记录](https://github.com/yeyunbingyang/OpenSourceHub/actions)

## 已登记资源

下表由 `python scripts/build.py` 根据 `registry.json` 自动同步，请勿手工修改。每行“名称”链接指向对应 Markdown 档案。

<!-- catalog:begin -->
| 名称 | 项目说明 | 使用场景 | 功能分类 | 资源类型 | 登记日期 | 下载 |
| --- | --- | --- | --- | --- | --- | --- |
| [Freefall](projects/ai-agents/computer-use/freefall.md) | 开源语音与屏幕交互桌面 AI Agent，类似 Skydive；通过视觉理解、模型规划与安全校验执行鼠标键盘操作，支持多模型及 MCP 接入。 | 语音控制桌面软件与浏览器；屏幕操作指导与软件学习；重复性 GUI 操作自动化；Computer Use、MCP 与本地视觉模型研究 | AI 智能体 / computer-use | 开源项目、桌面软件 | 2026-12-17 | [安装包 v0.3.0](https://github.com/walidboulanouar/freefall/releases/download/v0.3.0/Freefall-windows-x64.msi) |
| [Opensky](projects/ai-agents/computer-use/opensky.md) | 开源跨平台桌面 AI Agent，通过语音或文本理解屏幕、定位控件并执行电脑操作；支持 ChatGPT 登录、API、本地语音识别及本地模型。 | 语音控制桌面软件和浏览器；屏幕标注、控件定位与操作指导；重复 GUI 工作流录制与执行；本地 Computer Use 与多模型接入研究 | AI 智能体 / computer-use | 开源项目、桌面软件 | 2026-12-17 | [安装包 v0.9.0](https://github.com/saadkamal/opensky/releases/download/v0.9.0/Opensky-0.9.0-win-x64-Setup.exe) |
| [Argus](projects/system-tools/utilities/argus.md) | 基于 Rust 和 GPUI Kit 的原生 Windows 任务管理器，提供进程、硬件性能、服务、启动项、连接与文件占用管理，默认保留 30 天资源历史；支持可选的本地只读 MCP 查询。 | 排查 CPU、内存、磁盘及 GPU 资源占用异常；回看电脑卡顿时段的高负载进程；定位文件占用与端口所属进程；管理启动项和服务，研究本地系统监控及 MCP 集成 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | [安装包 v0.9.1](https://github.com/Ray-lea/Argus/releases/download/v0.9.1/Argus_0.9.1_x64-setup.exe) |
| [Obscura](projects/automation/scraping/obscura.md) | 采用 Rust 编写的独立无头浏览器引擎，使用 V8 执行 JavaScript，提供 CDP 接口与 Playwright、Puppeteer 自动化兼容能力，支持网页内容提取、截图及 PDF 导出；无需启动 Chromium 浏览器进程。 | 在获授权网页上进行自动化测试与内容提取；为 AI 智能体提供网页读取与操作能力；生成网页截图和 PDF 文档；研究轻量浏览器引擎及 CDP 自动化兼容性 | 自动化与数据 / scraping | 开源项目、CLI 工具 | 2026-12-18 | [免安装包 v0.2.9](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-x86_64-windows.zip) |
| [Agent Browser](projects/ai-agents/computer-use/agent-browser.md) | Vercel Labs 提供的 Rust 原生浏览器自动化 CLI，为 AI Agent 提供页面访问、可访问性树快照和基于元素引用的交互能力；浏览器会话可跨命令保持。 | 让 AI Agent 读取网页结构并执行点击、输入、导航等浏览器任务；以命令行方式构建可重复的网页操作流程；为浏览器 Agent 提供轻量级页面快照与动作反馈 | AI 智能体 / computer-use | 开源项目、CLI 工具 | 2026-12-18 | — |
| [Playwright MCP](projects/ai-agents/skills-mcp/playwright-mcp.md) | Microsoft 维护的 Playwright Model Context Protocol 服务，将浏览器自动化能力封装为 MCP 工具，使用结构化可访问性快照帮助大语言模型定位和操作网页。 | 在支持 MCP 的 Agent 客户端中执行网页导航、表单操作与页面检查；构建基于真实浏览器的端到端测试和探索流程；通过结构化页面信息减少对视觉模型和截图定位的依赖 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Chrome DevTools MCP](projects/ai-agents/skills-mcp/chrome-devtools-mcp.md) | Chrome DevTools 团队维护的 MCP 服务与 CLI，让 AI 编码 Agent 连接真实 Chrome，执行浏览器自动化、网络与控制台检查、截图、性能追踪和调试分析。 | 让 Agent 检查真实 Chrome 页面、网络请求和控制台错误；采集性能 trace 并分析页面加载和运行表现；自动化网页交互、截图与调试验证 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [UI UX Pro Max](projects/frontend-design/design-systems/ui-ux-pro-max.md) | 面向 AI 编码 Agent 的 UI/UX 设计技能库，提供可检索的设计风格、配色、字体、组件模式和设计推理规则，辅助生成一致且有明确视觉方向的产品界面。 | 为新产品确定设计方向、配色与字体系统；为不同页面建立一致的组件和布局规范；在编码前检索行业界面模式并形成设计决策；对 AI 生成界面提供可复用的 UI/UX 约束 | 前端与设计 / design-systems | 开源项目、知识资源 | 2026-12-18 | — |
| [Impeccable](projects/frontend-design/design-systems/impeccable.md) | 面向 AI 编码 Agent 的前端设计与审查技能集，提供设计初始化、界面改进、critique 和 audit 等工作流，帮助减少模板化视觉并提升已实现界面的完成度。 | 为现有前端项目建立视觉设计基线；改进排版、层级、色彩、间距和组件表现；使用 critique 与 audit 检查 AI 生成的界面；在多种编码 Agent 中复用统一设计工作流 | 前端与设计 / design-systems | 开源项目、知识资源 | 2026-12-18 | — |
| [Google Stitch Skills](projects/frontend-design/design-systems/google-stitch-skills.md) | Google Labs 发布的 Stitch Agent Skills 与插件集合，遵循 Agent Skills 开放规范，为编码 Agent 提供 Stitch 设计生成、编辑和设计到实现的协作能力。 | 通过自然语言生成和迭代 UI 设计稿；让 Agent 在设计工具与代码项目之间传递界面上下文；将 Stitch MCP 接入支持的编码 Agent；探索从界面原型到前端实现的设计协作流程 | 前端与设计 / design-systems | 开源项目、知识资源、插件 | 2026-12-18 | — |
| [Frontend Design（Anthropic Skills）](projects/frontend-design/design-systems/frontend-design.md) | Anthropic Skills 仓库中的 frontend-design 技能，指导 Agent 在实现界面前先明确产品内容、视觉方向、排版和设计约束，再完成实现与自评。 | 在前端开发开始前明确视觉方向和页面结构；避免套用通用模板、默认渐变和无差异卡片布局；将内容层级、排版、色彩和交互要求纳入实现计划；在完成界面后进行设计自评并结合浏览器验收 | 前端与设计 / design-systems | 知识资源、开源项目 | 2026-12-18 | — |
| [Papercraft](projects/ai-agents/skills-mcp/papercraft.md) | 面向编码代理的纸艺风格 Agent Skill，用于生成手工立体书（pop-up papercraft）风格的游戏、交互场景、网页与动画。 | 用编码代理快速制作纸艺风格的网页小游戏与交互场景；生成带有手作纸张质感的动画与展示页面；为创意原型探索立体书式的视觉与交互表达 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [OpenUI](projects/frontend-design/ui/openui.md) | 生成式 UI 开放标准，提供面向智能体的声明式界面协议与 React 渲染能力，让模型输出被约束为可交互界面。 | 为 AI 智能体构建动态生成的前端界面；把大模型输出渲染为受控的 React UI 组件；在 React 应用中接入生成式 UI 工作流 | 前端与设计 / ui | 开源项目、框架/库 | 2026-12-18 | — |
| [HyperFrames](projects/video/generation/hyperframes.md) | HeyGen 开源的 AI 视频编辑器与渲染工具，可编辑自有素材或用 HTML 编写视频，并通过 Claude Code、Codex 或 Studio 应用渲染为 MP4。 | 用 HTML 与代码生成可渲染的短视频与动效；让编码代理参与视频剪辑与批量渲染；在本地或 Studio 中编辑素材并导出 MP4 | 视频处理 / generation | 开源项目、CLI 工具 | 2026-12-18 | — |
| [Postiz](projects/automation/social/postiz.md) | 开源的代理式社交媒体排期与发布工具，支持多渠道内容排程、团队协作与 AI/CLI/MCP 工作流。 | 统一排期并发布多个社交平台的内容；为运营团队搭建自托管的内容日历；通过 API、CLI 或 MCP 把社媒发布接入自动化流程 | 自动化与数据 / social | 开源项目、Web 应用 | 2026-12-18 | — |
| [Reze Design](projects/graphics-3d/webgpu/reze-design.md) | 基于 WebGPU 的 MMD 设计、渲染与分享工具，支持在浏览器中进行 MMD 场景编辑与实时渲染。 | 在浏览器中制作和渲染 MMD 场景；对 MMD 模型与舞台进行节点式 Shader 编辑；导出并分享 MMD 渲染作品 | 3D 与图形 / webgpu | 开源项目、Web 应用 | 2026-12-18 | — |
| [Instagram Agent Skill](projects/ai-agents/skills-mcp/instagram-agent-skill.md) | 面向 Claude 的 Instagram 运营技能集，包含 13 个技能，覆盖 Reels 爆款选题、竞品研究、文案校验与拟人化表达，采用 MIT 许可。 | 用编码代理辅助 Instagram Reels 选题与脚本创作；批量检查社媒文案质量与表达风格；把内容研究、选题与审核流程沉淀为可复用技能 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [OpenMontage](projects/video/generation/openmontage.md) | 开源 AI 视频制作系统，将自然语言提示词转化为完整视频，覆盖脚本、动画、配音、剪辑与最终渲染。 | 根据一句需求生成包含脚本、画面与配音的完整视频；让 AI 智能体串联视频生成、TTS 与 FFmpeg 渲染流程；搭建可自托管的自动化视频生产管线 | 视频处理 / generation | 开源项目、框架/库 | 2026-12-18 | — |
| [Remotion](projects/video/generation/remotion.md) | 使用 React 以编程方式制作视频的开源框架，把组件、动画与数据渲染为 MP4 等视频文件。 | 用 React 组件和数据批量生成视频；制作带动态数据的宣传片、字幕与数据可视化视频；把视频渲染接入前端工程与自动化流程 | 视频处理 / generation | 开源项目、框架/库 | 2026-12-18 | — |
| [Motion Canvas](projects/video/generation/motion-canvas.md) | 用代码可视化想法的动画与视频制作工具，通过 TypeScript 与可视化编辑器生成程序化动效。 | 用代码制作技术讲解动画与演示视频；在可视化时间轴中预览并调整程序化动效；为产品发布或教程生成可重复渲染的视频 | 视频处理 / generation | 开源项目、框架/库 | 2026-12-18 | — |
| [Firecrawl](projects/automation/scraping/firecrawl.md) | 面向 AI 智能体的网页抓取与知识基础设施，可抓取网页与站点内容并整理为适合大模型使用的结构化数据。 | 为 RAG 与智能体管线批量抓取网页内容；把站点转换为 Markdown 或结构化数据；通过 API、CLI 或 MCP 为 Agent 提供实时网页数据 | 自动化与数据 / scraping | 开源项目、CLI 工具 | 2026-12-18 | — |
| [T3 Code](projects/ai-agents/coding-agents/t3code.md) | 用于从任意电脑控制 Claude Code、Codex 等编码代理的工具，方便集中管理远程或本机代理会话。 | 在远程设备上查看并继续本机编码代理任务；统一管理 Claude Code、Codex 等多个代理会话；在外出或切换设备时保持编码代理工作流连续 | AI 智能体 / coding-agents | 开源项目、桌面软件 | 2026-12-18 | — |
| [Scrapling](projects/automation/scraping/scrapling.md) | Python 网页抓取框架，覆盖从单次请求到大规模爬取，支持自适应选择器、反检测、MCP 服务与多类型解析。 | 用 Python 编写从单页请求到整站爬取的采集脚本；在页面结构变化后使用自适应选择器降低维护成本；为 AI 或 MCP 客户端提供网页抓取能力 | 自动化与数据 / scraping | 开源项目、框架/库 | 2026-12-18 | — |
| [Pixelcore](projects/ai-agents/skills-mcp/pixelcore.md) | 面向编码代理的像素艺术 Agent Skill，用于制作像素风游戏与像素动画。 | 用编码代理生成像素风小游戏与角色动画；快速制作像素艺术风格的交互场景；把像素动画流程沉淀为可复用 Agent Skill | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Diagram Design](projects/ai-agents/skills-mcp/diagram-design.md) | 面向 Claude Code、Codex、GitHub Copilot 等编码代理的编辑级图表设计技能，内置 54 种图表类型，输出自包含 HTML 与 SVG。 | 让编码代理按编辑设计规范生成信息图与架构图；批量产出不依赖 Mermaid 的自包含 HTML/SVG 图表；为文档、报告与网页生成统一风格的示意图 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [OpenMotion](projects/video/generation/openmotion.md) | 开源 AI 动效工作室，可将参考视频拆解为可编辑的动态图形并结合品牌套件导出多平台 MP4，内置 300+ Motion.md 指南并支持 22 种代理。 | 把参考视频转换为可编辑的动态图形模板；用编码代理批量制作适配 YouTube、Shorts、Reels、TikTok 的短视频；搭建本地优先的动效视频生产工作流 | 视频处理 / generation | 开源项目、Web 应用 | 2026-12-18 | — |
| [pstack](projects/ai-agents/skills-mcp/pstack.md) | 面向 Claude、Codex、Pi、Antigravity 等编码代理的严谨工程技能与原则集合，覆盖规划、规格、TDD、审查与交接等工作流。 | 为编码代理引入可重复的工程流程与质量门禁；在规划、测试、代码审查与交接环节使用结构化技能；把团队工程规范沉淀为跨代理复用的技能库 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Strata](projects/ai-models/local-inference/strata.md) | 本地大模型推理引擎，提供 Windows / Linux / macOS 一键安装，支持 Intel、AMD、NVIDIA 与 Apple 硬件运行大模型。 | 在普通消费级电脑上本地运行大模型；统一 Intel、AMD、NVIDIA、Apple 硬件的本地推理环境；为本地推理场景提供开箱即用的安装与运行入口 | AI 模型与推理 / local-inference | 开源项目、桌面软件 | 2026-12-18 | — |
| [Blender Skills](projects/ai-agents/skills-mcp/blender-skills.md) | 包含 94 个 Blender 专项技能的代理工具集，通过 MCP 把 Cursor、Claude Code、Kiro 与 Codex 接入从白模到引擎导出的制作管线。 | 让编码代理通过 MCP 操作 Blender 建模与场景制作；把白模、材质到导出流程拆分为可复用技能；为 3D 资产制作增加代理协作能力 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [MiniMind](projects/ai-models/llm/minimind.md) | 从零训练小参数大模型的教学与实践项目，主打两小时训练 64M 参数 LLM，并完整开放数据、训练与推理流程。 | 学习大模型预训练、微调与推理的完整流程；在低成本硬件上从零训练小型语言模型；作为 LLM 教学课程与实验项目的实践仓库 | AI 模型与推理 / llm | 开源项目、知识资源 | 2026-12-18 | — |
| [ARTEX](projects/ai-agents/agent-frameworks/artex.md) | 自主渗透测试 AI 系统，可自托管、模型无关，强调基于证据的发现，是 Autumn-27/ARTEX 的社区延续版本。 | 在授权范围内开展自动化的安全测试与验证；以自托管方式接入多种模型执行渗透测试任务；为安全研究记录可追溯的证据与发现 | AI 智能体 / agent-frameworks | 开源项目、框架/库 | 2026-12-18 | — |
| [Hentai-Park](projects/system-tools/utilities/hentai-park.md) | 跨平台成人内容聚合客户端，支持图集、视频、音声、小说与游戏的聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护。 | 在桌面端聚合浏览与搜索多类型内容资源；订阅并离线管理内容列表；在本地客户端中统一管理阅读、播放与下载 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | — |
| [Sculta](projects/graphics-3d/modeling/sculta.md) | 约 1.2 MB 的纯 Rust 3D 建模引擎，面向 AI 智能体提供 headless Blender 的独立替代方案，支持 B-rep 建模、CLI 与 MCP 服务。 | 让 AI 智能体通过 CLI 或 MCP 生成与修改 3D 模型；在无头环境中执行 B-rep 参数化建模；为 3D 工作流提供轻量嵌入式建模引擎 | 3D 与图形 / modeling | 开源项目、CLI 工具 | 2026-12-18 | — |
| [Magnitude](projects/ai-models/local-inference/magnitude.md) | 开源推理引擎，将模型分布到 GPU、内存与 SSD 上，让大模型可在普通 Mac 与 PC 上运行，兼容 Apple Silicon、NVIDIA、AMD、Intel 或 CPU。 | 在消费级电脑上运行超出显存容量的大模型；利用 GPU、内存与 SSD 协同扩展本地推理容量；在多种硬件平台部署本地模型推理 | AI 模型与推理 / local-inference | 开源项目、CLI 工具 | 2026-12-18 | — |
| [Context Mode](projects/ai-agents/coding-agents/context-mode.md) | 面向编码代理的本地插件，把工具输出移出上下文窗口，并通过沙箱与 SQLite FTS5 搜索按需取回结果，支持多种编码代理客户端。 | 减少编码代理处理大量工具输出时的上下文占用；在本地沙箱中索引并按需检索工具输出；为多种编码代理统一提供上下文压缩能力 | AI 智能体 / coding-agents | 开源项目、插件 | 2026-12-18 | — |
| [Taste Skill](projects/frontend-design/design-systems/taste-skill.md) | 为编码代理提供审美与设计判断的 Agent Skill，涵盖艺术指导、参考图分析与浏览器视觉检查，帮助生成更具一致性的界面。 | 在编码代理实现界面前先确定视觉方向与设计约束；用参考图和浏览器检查发现界面问题；为 AI 生成的前端页面补充审美与细节标准 | 前端与设计 / design-systems | 开源项目、插件 | 2026-12-18 | — |
| [nb3-pixel-character-craft](projects/game-development/pixel-art/nb3-pixel-character-craft.md) | 面向 AI 编码代理的像素角色与动画资产生产 Skill，提供人形及四足动物白模、方向动作、帧提取、像素稳定、自动镜像与 Sprite Sheet 组装。 | 制作等距 RPG 8 方向人形角色与动作 Sprite Sheet；制作俯视 4 方向或横版 2D 角色动画；制作猫狗等四足宠物与 NPC 伙伴；将角色参考图整理为 Godot、Unity、Phaser 等引擎可用的动画资产 | 游戏开发 / pixel-art | 开源项目、插件、CLI 工具、Web 应用 | 2026-12-19 | — |
| [nb3-pixel-scene-craft](projects/game-development/pixel-art/nb3-pixel-scene-craft.md) | 将 3D 正交灰模或 2D 布局转化为等距像素场景的 Agent Skill 与 Python 工具链，提供分块拼接、无损局部修补及全图质量审计。 | 将 Three.js、Blender 等导出的正交灰模转为等距像素地图；重绘现有 2D 等距地图的世界观与美术风格；制作街道、村落、庭院和多区域连接地图；审计瓦片接缝、像素偏移、色彩漂移与缺失道具 | 游戏开发 / pixel-art | 开源项目、插件、CLI 工具 | 2026-12-19 | — |
| [pixel-water-and-25d-layers](projects/game-development/pixel-art/pixel-water-and-25d-layers.md) | 将静态等距像素地图转换为可玩的 2.5D 场景，提供水面 Shader、SDF 可行走区域、高度信息、像素深度遮挡与 Godot 4 / Web Canvas2D 模板。 | 为海浪、瀑布、溪流、急流和镜湖添加像素水面动画；生成角色可行走区域、坡度和高度信息；实现树冠、屋檐、墙体与角色之间的前后遮挡；在 Godot 4 或 Web Canvas2D 中运行等距 2.5D 场景 | 游戏开发 / pixel-art | 开源项目、插件、框架/库 | 2026-12-19 | — |
| [Three.js](projects/graphics-3d/threejs/threejs.md) | JavaScript 3D 图形库，提供场景、相机、几何体、材质、灯光、动画与 WebGL / WebGPU 渲染能力，适合浏览器端实时 3D 和交互世界。 | 为像素场景制作流程搭建浏览器端 3D 正交灰模；构建等距像素世界的交互展示、自由镜头与缩放；实现水面、雾、光照、后处理与自定义 Shader；在网页中组合角色、建筑、地形和 2.5D 场景 | 3D 与图形 / threejs | 开源项目、框架/库 | 2026-12-19 | — |
| [Godot](projects/game-development/engines/godot.md) | 开源 2D / 3D 游戏引擎，提供场景树、节点、脚本、动画、物理、资源导入与多平台导出能力，适合构建完整像素游戏和 2.5D 交互世界。 | 将角色 Sprite Sheet 导入 AnimatedSprite2D / SpriteFrames；使用 TileMapLayer、场景节点和碰撞体组织像素地图；接入像素水面 Shader、walk/depth 图层与角色遮挡模板；构建玩家控制、NPC、交互、任务、存档和关卡系统 | 游戏开发 / engines | 开源项目、桌面软件、框架/库 | 2026-12-19 | — |
| [Pixel Game Craft](projects/game-development/pixel-art/pixel-game-craft-ecosystem.md) | OpenSourceHub 内部的像素游戏制作专题，将角色、场景、动态环境、Three.js 与 Godot 组织为从资产生产到交互运行的技术流水线。 | 为像素 RPG / HD-2D 项目选择角色、地图和运行引擎；将 AI 角色输出转为多方向 Sprite Sheet；将 3D 灰模或 2D 布局转为等距像素地图；为静态地图增加水面、碰撞、高度和深度遮挡；比较 Three.js 浏览器交互路线与 Godot 完整游戏引擎路线 | 游戏开发 / pixel-art | 知识资源 | 2026-12-19 | — |
| [Cinetic](projects/ai-agents/skills-mcp/cinetic.md) | 面向编码代理的运动设计技能与工具包。Cinetic Studio 可根据自然语言 brief 辅助完成视频脚本、动画、配乐剪辑与导出检查，并交付可编辑源代码；同时提供 Codex、Claude Code 插件及 Remotion 工具包。 | 让 Codex 或 Claude Code 根据产品 brief 制作发布视频、功能演示和产品更新短片；将产品概念、技术原理或功能差异转化为带动画、配乐和字幕的解释视频；在已有 Remotion 项目中复用 Cinetic 2 工具包，或用 Studio 创建可编辑的动画源文件；在本地通过示例工程学习动效、合成、节奏审查、音频对比与视频导出检查 | AI 智能体 / skills-mcp | 开源项目、插件、知识资源 | 2026-12-19 | [压缩包 v3.0.0](https://github.com/Leonxlnx/cinetic/releases/download/v3.0.0/cinetic-studio.skill) |
| [ffmpeg-skill](projects/video/editing/ffmpeg-skill.md) | 面向 AI 编码 Agent 的本地视频与音频处理技能，基于 FFmpeg / FFprobe 提供结构化剪辑工具和 MCP 接口，覆盖裁剪拼接、画幅适配、字幕、静音处理、音频清理、响度标准化、多平台导出及输出验证；不依赖云端 API。 | 让 Codex、Claude Code 或 Cursor 根据自然语言指令完成视频裁剪、拼接、横竖屏适配及平台导出；为视频自动添加字幕、卡拉 OK 高亮、图文叠加，并处理静音片段与音频响度；在本地批量处理视频和音频素材，避免将原始媒体上传到云端服务；通过 FFprobe、交付检查和画面联系表验证输出文件的时长、分辨率、帧率及音频参数 | 视频处理 / editing | 开源项目、CLI 工具、插件 | 2026-12-19 | — |
| [Build Your Own X](projects/knowledge/tutorials/codecrafters-io--build-your-own-x.md) | 循序渐进的开源教程合集，汇集从零实现常见技术的学习路线，涵盖 3D 渲染、AI 模型、数据库、分布式系统、操作系统、编程语言、浏览器和 Web 服务器等主题。仓库主要聚合外部教程与示例，不是一个可直接安装的软件。 | 按主题选择教程，系统学习计算机基础与软件工程原理；通过从零实现项目理解数据库、网络协议、渲染器和编程语言；为个人学习计划或课程设计寻找结构化实践资料 | 知识与资源 / tutorials | 知识资源、开源项目 | 2026-12-19 | — |
| [Awesome](projects/knowledge/awesome-lists/sindresorhus--awesome.md) | 由 Sindre Sorhus 维护的高质量 Awesome 清单索引，按平台、编程语言、前后端、计算机科学、数据库、安全、媒体、学习和开发环境等主题汇总社区维护的专题资源列表。 | 按技术领域发现精选的开源工具、教程、书籍和资料清单；为新技术调研建立专题资源入口；通过专题 Awesome 列表扩展技术选型与学习路径 | 知识与资源 / awesome-lists | 知识资源、开源项目 | 2026-12-19 | — |
| [Public APIs](projects/automation/data/public-apis--public-apis.md) | 社区维护的公共 API 目录，按应用领域整理可供开发者集成的公开 API，并提供简要说明及相关文档入口。适合作为 API 调研和原型开发的发现索引；具体服务的可用性、认证要求、免费额度与商业条款需以 API 提供方为准。 | 寻找天气、地理、金融、媒体等领域的 API 服务；为应用原型和自动化工作流筛选数据接口；对比 API 的认证方式、文档和使用限制 | 自动化与数据 / data | 知识资源、开源项目 | 2026-12-19 | — |
| [REA — Reverse Engineer Anything](projects/developer-tools/cli/morluto--rea.md) | 面向编码智能体的逆向分析工具集。它连接原生二进制、JavaScript/Electron 应用、.NET 程序集和网站检查工具，使智能体能够调查应用功能实现、查看证据并将理解结果用于自己的项目；分析在本机执行，并强调呈现结论依据与局限。 | 让编码智能体调查桌面应用、游戏或网站的功能行为；检查二进制、Electron 应用及 .NET 程序集以辅助兼容性研究；从终端或 MCP/Agent 工具链调用分析能力 | 开发工具 / cli | 开源项目、CLI 工具、插件 | 2026-12-19 | — |
| [OpenClaw](projects/ai-agents/agent-frameworks/openclaw--openclaw.md) | 可自托管的开源个人 AI 助手，通过 Gateway 将智能体接入 WhatsApp、Telegram、Discord、Slack、Teams 等消息渠道，并提供桌面与移动端应用。模型和 Agent harness 可替换，状态、记忆及凭据由用户在自己的设备上管理。 | 搭建跨聊天平台的个人 AI 助手；将可配置的模型与工具接入日常消息工作流；在自有设备或服务器上运行个人 Gateway 并管理会话 | AI 智能体 / agent-frameworks | 开源项目、桌面软件、CLI 工具 | 2026-12-19 | — |
| [Skills for Real Engineers](projects/ai-agents/skills-mcp/mattpocock--skills.md) | Matt Pocock 维护的工程实践 Agent Skills 集合，提供可组合、可编辑的技能文件，帮助 Claude Code、Codex、GitHub Copilot、Gemini CLI 及其他兼容 Agent 执行工程设计、代码质量和日常开发任务。 | 为编码 Agent 增加工程实践和代码质量工作流；在多个 Agent 工具间复用统一的技能规范；按项目需要选取并修改技能，而非引入完整流程框架 | AI 智能体 / skills-mcp | 开源项目、插件、知识资源 | 2026-12-19 | — |
| [Superpowers](projects/ai-agents/skills-mcp/obra--superpowers.md) | 面向编码智能体的完整软件开发方法论与可组合技能框架，将需求澄清、设计确认、实施计划、测试驱动开发和子智能体协作组织成可执行流程，支持多种主流编码 Agent。 | 让编码 Agent 在写代码前先澄清需求并形成设计；把任务拆分为可审查的实施计划；在团队中复用测试驱动和子智能体协作流程 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Everything Claude Code (ECC)](projects/ai-agents/skills-mcp/affaan-m--ecc.md) | 面向 Claude Code、Codex、OpenCode、Cursor 等编码智能体的性能与工作流配置集合，涵盖 Skills、Instincts、记忆、Hooks、MCP、安全规则和研究优先的开发方法，目标是改善 Agent 的上下文管理与工程执行质量。 | 为编码 Agent 配置可复用的工程技能和规则；改进项目上下文、记忆与研究优先工作流；评估 MCP、Hooks 和安全策略如何融入开发环境 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Hermes Agent](projects/ai-agents/agent-frameworks/nousresearch--hermes-agent.md) | Nous Research 开发的自我改进型个人 AI Agent，提供终端交互界面、跨渠道消息 Gateway、可切换模型提供方、记忆检索、技能创建与改进，以及定时自动化能力，可部署在个人设备或远程服务器。 | 搭建可通过聊天平台访问的个人 AI Agent；在远程服务器运行持续在线的助手；研究长期记忆、技能自改进与定时 Agent 工作流 | AI 智能体 / agent-frameworks | 开源项目、CLI 工具、桌面软件 | 2026-12-19 | — |
| [So Novel](projects/automation/scraping/freeok--so-novel.md) | 用规则从网页提取结构化文本并导出为电子书或文档，提供命令行、终端界面和 Web 界面。 | 把有授权的网页资料整理为离线阅读文档；用自定义规则批量转换自有内容 | 自动化与数据 / scraping | 开源项目、CLI 工具、桌面软件 | 2026-12-19 | [压缩包 v1.12.1](https://github.com/freeok/so-novel/releases/download/v1.12.1/sonovel-linux_x64.tar.gz) |
| [Microsandbox](projects/system-tools/utilities/superradcompany--microsandbox.md) | 在本地微型虚拟机中隔离运行任务，支持使用 OCI 镜像及快照保存环境。 | 隔离本地持续集成任务；在与主机分离的环境中验证插件或脚本 | 系统与实用软件 / utilities | 开源项目、CLI 工具、框架/库 | 2026-12-19 | [压缩包 v0.8.7](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-windows-x86_64.zip) |
| [SmartSub](projects/video/editing/buxuku--smartsub.md) | 桌面字幕制作工具，整合音视频转写、字幕翻译、校对、配音和字幕合成。 | 为自有访谈生成可编辑字幕；为授权课程制作双语字幕或配音稿 | 视频处理 / editing | 开源项目、桌面软件 | 2026-12-19 | [安装包 v3.13.0](https://github.com/buxuku/SmartSub/releases/download/v3.13.0/SmartSub_Windows_3.13.0_x64.exe) |
| [pyVideoTrans](projects/video/editing/jianchang512--pyvideotrans.md) | 用于视频翻译和配音，连接语音识别、字幕翻译、字幕校对与语音合成。 | 给有授权的教程制作外语版本；对转写字幕逐句校对后纳入视频剪辑 | 视频处理 / editing | 开源项目、桌面软件 | 2026-12-19 | — |
| [VoiceStudio](projects/audio/speech/debpalash--voicestudio.md) | 本地语音制作工作台，整合语音合成、转录及多个可选推理引擎。 | 用有许可的声音生成配音试稿；在本地比较同一段音频的转录效果 | 音频与音乐 / speech | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.6.1](https://github.com/debpalash/VoiceStudio/releases/download/v0.6.1/VoiceStudio-0.6.1-win-x64.exe) |
| [Archify](projects/ai-agents/skills-mcp/tt-a1i--archify.md) | 让编码智能体生成可交互的架构图和说明页，也可从仓库读取结构以辅助解释代码。 | 把既有仓库的服务调用关系整理成架构图；对照源码检查变更影响并生成可共享说明 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Marketing Skills](projects/ai-agents/skills-mcp/coreyhaines31--marketingskills.md) | 面向 AI 智能体的营销技能集合，覆盖文案、页面转化、搜索优化与分析等工作。 | 整理有授权网站的 SEO 检查清单；依据已有转化指标起草页面实验方案 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Zstandard](projects/system-tools/file-management/meta--zstd.md) | 无损压缩工具和 C 参考库，支持创建与解压 Zstandard 格式，并提供可选压缩级别。 | 压缩日志归档以降低存储用量；为命令行数据管道选择合适的压缩级别 | 系统与实用软件 / file-management | 开源项目、CLI 工具、框架/库 | 2026-12-19 | [压缩包 v1.6.0](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-v1.6.0-win64.zip) |
| [nvm](projects/developer-tools/cli/nvm-sh--nvm.md) | 为 POSIX 兼容 shell 提供按用户安装的 Node.js 版本管理与切换。 | 按各仓库需要切换 Node.js 版本；在多版本环境中复核命令行工具和构建兼容性 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | — |
| [AutoClip](projects/video/editing/zhouxiaoka--autoclip.md) | 把长视频整理为短片的本地剪辑工具，提供片段筛选、画面重构、字幕、标题和封面工作流。 | 从有授权的长访谈中整理短片草稿；在本地检查字幕和裁剪后导出 | 视频处理 / editing | 开源项目、CLI 工具、桌面软件 | 2026-12-19 | [安装包 v1.7.9](https://github.com/zhouxiaoka/autoclip/releases/download/v1.7.9/AutoClip.Desktop_1.7.9_x64-setup.exe) |
| [Hallmark](projects/ai-agents/skills-mcp/nutlope--hallmark.md) | 为编码智能体提供网页设计规则、主题素材和浏览器检查流程。 | 为原型选择成套的视觉方向；在交付前检查网页的焦点、对比度和移动布局 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Univer](projects/frontend-design/frameworks/dream-num--univer.md) | 用于在产品中嵌入表格与文档编辑能力的 Office Web SDK，提供公式、渲染与插件体系。 | 为业务系统嵌入可编辑表格；开发基于文档数据模型的编辑插件 | 前端与设计 / frameworks | 开源项目、框架/库 | 2026-12-19 | — |
| [OpenSRE](projects/ai-agents/agent-frameworks/tracer-cloud--opensre.md) | 面向生产事件调查的运维智能体，可将告警同日志、指标和部署记录关联。 | 在只读环境整理事件时间线；比较告警发生前后的指标与部署事件 | AI 智能体 / agent-frameworks | 开源项目、CLI 工具 | 2026-12-19 | — |
| [AFFiNE](projects/system-tools/utilities/toeverything--affine.md) | 将富文本文档与画布结合的本地优先知识工作台，支持个人笔记、块式文档和视觉整理。 | 在同一工作区整理项目笔记和白板；本地记录资料再决定是否启用同步 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.27.4](https://github.com/toeverything/AFFiNE/releases/download/v0.27.4/affine-0.27.4-stable-macos-arm64.dmg) |
| [Magic UI](projects/frontend-design/ui/magicuidesign--magicui.md) | React 界面组件集合，提供可以复制并调整的交互和动效组件。 | 为网页原型选择独立动效组件；调试组件在既有视觉系统中的可读性 | 前端与设计 / ui | 开源项目、框架/库 | 2026-12-19 | — |
| [StyleKit](projects/frontend-design/design-systems/anxforever--stylekit.md) | 可检索的界面风格库，提供视觉令牌、组件配方和可供自动化工具使用的规则。 | 为新页面选定视觉语言；把风格要求写成可交给开发成员复用的约束 | 前端与设计 / design-systems | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [Awesome DESIGN.md](projects/knowledge/awesome-lists/voltagent--awesome-design-md.md) | 收集可供智能体阅读的 DESIGN.md 文档，记录配色、排版、组件和视觉规则。 | 研究设计语言如何用文本表达；为有权使用设计素材的团队整理设计规范模板 | 知识与资源 / awesome-lists | 知识资源 | 2026-12-19 | — |
| [Video-to-3D-Mocap Studio](projects/graphics-3d/animation/cg960--video-to-3d-mocap.md) | 从单人或多人视频估算三维骨骼运动并导出动作数据，支持与常见三维制作工具衔接。 | 从授权视频提取动画参考；将动作数据导入三维工具并进行人工清理 | 3D 与图形 / animation | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Ghost Downloader](projects/system-tools/network/xiaoyouchr--ghost-downloader-3.md) | 跨平台下载管理器，提供独立下载队列，并提供 Android 构建。 | 集中管理有权下载的较大文件；在不同平台验证同一公开资源的下载行为 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | [安装包 v4.6.6](https://github.com/XiaoYouChR/Ghost-Downloader-3/releases/download/v4.6.6/Ghost-Downloader-v4.6.6-Windows-x86_64-Setup.exe) |
| [Video Shotcraft](projects/video/generation/vincentwei1021--video-shotcraft.md) | 面向编码智能体的视频制作技能，将页面素材、分镜和跨镜头动画组织成产品介绍视频。 | 给有权录制的产品界面制作演示视频；制作可继续剪辑的分镜、字幕和音轨 | 视频处理 / generation | 开源项目、插件 | 2026-12-19 | — |
| [shadcn/ui](projects/frontend-design/ui/shadcn-ui--ui.md) | 一组可复制、修改并纳入项目源码的 UI 组件，另提供以注册表分发组件的工具。 | 为 Web 产品搭建可修改的基础组件；为团队维护共享组件注册表 | 前端与设计 / ui | 开源项目、框架/库 | 2026-12-19 | — |
| [Prompt Optimizer](projects/ai-agents/workflows/linshenkx--prompt-optimizer.md) | 用于编写、改写和对比测试提示词，支持浏览器、桌面端及自托管方式。 | 迭代团队共用的提示词；比较同一需求在不同提示词下的输出 | AI 智能体 / workflows | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.19.1](https://github.com/linshenkx/prompt-optimizer/releases/download/v2.19.1/PromptOptimizer-2.19.1-win-x64.exe) |
| [Airbnb JavaScript Style Guide](projects/knowledge/tutorials/airbnb--javascript.md) | JavaScript 编码规范参考，分章节说明常见语法写法及团队代码风格。 | 制定团队 JavaScript 评审清单；查阅模块、解构和命名的具体示例 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Career Ops](projects/ai-agents/workflows/career-ops-hq--career-ops.md) | 帮助整理公开招聘信息及求职材料的本地工作流，可检查职位状态，准备候选岗位清单和材料草稿。 | 把感兴趣的职位整理成可核对的清单；用脱敏简历资料评估岗位匹配情况 | AI 智能体 / workflows | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Clash Verge Rev](projects/system-tools/network/clash-verge-rev--clash-verge-rev.md) | 基于 Tauri 的 Mihomo 桌面网络代理客户端，提供配置管理和流量状态查看。 | 为已授权网络维护代理配置；检查选择规则后实际使用的出口和连接状态 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.6.0](https://github.com/clash-verge-rev/clash-verge-rev/releases/download/v2.6.0/Clash.Verge_2.6.0_x64-setup.exe) |
| [Clash Party](projects/system-tools/network/mihomo-party-org--clash-party.md) | 围绕 Mihomo 核心的桌面代理管理工具，支持检查和修改常用规则与配置。 | 维护获授权的系统代理配置；核对现有代理规则在不同环境的行为 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.0.5](https://github.com/mihomo-party-org/clash-party/releases/download/v2.0.5/clash-party-windows-2.0.5-x64-setup.exe) |
| [e2e](projects/developer-tools/testing/e2e-inc--e2e.md) | 端到端测试框架，组合确定性断言、可选的自然语言步骤和回放缓存。 | 给 Web 应用编写发布前的回归检查；在受控测试里回放已录制步骤 | 开发工具 / testing | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [AI Film Skills](projects/ai-agents/skills-mcp/62656456--ai-film-skills.md) | 将影视创作拆成角色资产、分镜、短剧统筹等可独立使用的智能体技能。 | 把已确认的创作要求转成分镜计划；在多阶段协作中交接视觉参考和镜头约束 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Ponytail](projects/ai-agents/skills-mcp/dietrichgebert--ponytail.md) | 通过宿主技能约束编码智能体的改动范围，强调复用既有实现及保留必要校验。 | 让编码智能体优先查找仓库里已有的组件或接口；在评审中检查是否引入多余实现 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Video Subtitle Extractor](projects/video/editing/yaofanguk--video-subtitle-extractor.md) | 从视频画面识别硬字幕并生成可独立编辑的 SRT 字幕文件。 | 为有权处理的视频找回原有字幕；将识别文本送入字幕校正流程 | 视频处理 / editing | 开源项目、桌面软件 | 2026-12-19 | [安装包 2.2.0](https://github.com/YaoFANGUK/video-subtitle-extractor/releases/download/2.2.0/VSE_v2.2.0_windows_x64_cpu_Setup.exe) |
| [InvokeAI](projects/image/generation/invoke-ai--invokeai.md) | 运行在自有设备上的视觉生成工作台，提供分层画布与节点工作流。 | 用有许可的模型生成设计草图；保存并复用图像处理工作流 | 图像处理 / generation | 开源项目、Web 应用 | 2026-12-19 | — |
| [Subtitle Edit](projects/video/editing/subtitleedit--subtitleedit.md) | 用于编辑字幕内容与时间轴的桌面工具，支持字幕格式转换与同步。 | 修复字幕不同步和错误分段；在剪辑工具间转换字幕格式 | 视频处理 / editing | 开源项目、桌面软件 | 2026-12-19 | [安装包 v5.4.0](https://github.com/SubtitleEdit/subtitleedit/releases/download/v5.4.0/SubtitleEdit-Windows-x64-Setup.exe) |
| [Stability Matrix](projects/ai-models/local-inference/lykosai--stabilitymatrix.md) | 集中安装和管理 Stable Diffusion 相关软件与模型的桌面工具，内含图像推理界面。 | 同时维护多个图像生成前端；复用本机模型文件而不重复整理 | AI 模型与推理 / local-inference | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.17.0](https://github.com/LykosAI/StabilityMatrix/releases/download/v2.17.0/StabilityMatrix-macos-arm64.dmg) |
| [ComfyUI Frontend](projects/frontend-design/ui/comfy-org--comfyui_frontend.md) | ComfyUI 独立维护的图形前端，为节点式生成工作流提供编辑和执行状态界面。 | 构建和编辑 ComfyUI 节点图；对照不同前端版本核查工作流界面兼容性 | 前端与设计 / ui | 开源项目、框架/库 | 2026-12-19 | — |
| [Qwen3-TTS](projects/ai-models/speech/qwenlm--qwen3-tts.md) | Qwen 的语音合成模型系列，提供受控语音生成与可选声音设计。 | 为自有讲稿制作合成语音样音；在可控数据上比较不同语音配置 | AI 模型与推理 / speech | 开源项目、框架/库 | 2026-12-19 | — |
| [CosyVoice](projects/ai-models/speech/qwenaudio--cosyvoice.md) | 语音合成项目，提供跨语言文本转语音及参考语音适配的模型。 | 从授权讲稿生成试配音；比较多语文本的读音和节奏 | AI 模型与推理 / speech | 开源项目、框架/库 | 2026-12-19 | — |
| [GPT-SoVITS](projects/audio/speech/bilibili--gpt-sovits.md) | 少样本语音转换与文本转语音的 Web 工作台。 | 用有授权的少量语音进行本地配音验证；对比输出读音和节奏 | 音频与音乐 / speech | 开源项目、Web 应用 | 2026-12-19 | — |
| [PromptHub](projects/ai-agents/workflows/legeling--prompthub.md) | 管理提示词、技能文件和项目级智能体资源的本地工作区，支持版本记录及同步。 | 维护一套可复用提示词及变更历史；整理多客户端共用的技能文件 | AI 智能体 / workflows | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.7.1](https://github.com/legeling/PromptHub/releases/download/v0.7.1/PromptHub-Setup-0.7.1-x64.exe) |
| [LosslessCut](projects/video/editing/mifi--lossless-cut.md) | 基于 FFmpeg 的媒体剪切工具，面向快速分段、合并及音轨和字幕轨处理。 | 保留源编码快速剪出可用片段；从媒体文件分离授权的音频和字幕轨 | 视频处理 / editing | 开源项目、桌面软件 | 2026-12-19 | [安装包 v3.70.2](https://github.com/mifi/lossless-cut/releases/download/v3.70.2/LosslessCut-mac-arm64.dmg) |
| [Stable Diffusion Web UI](projects/image/generation/automatic1111--stable-diffusion-webui.md) | 基于 Gradio 的 Stable Diffusion 网页操作界面，支持文本生成图像、图生图和扩展。 | 在本机运行已授权的图像模型；对同一输入比较采样参数并保留记录 | 图像处理 / generation | 开源项目、Web 应用 | 2026-12-19 | — |
| [ComfyUI](projects/image/generation/comfy-org--comfyui.md) | 用节点图构建和复用图像等生成工作流的推理引擎，支持按阶段组织模型和参数。 | 复用可视化图像生成工作流；追踪从模型载入到输出的处理步骤 | 图像处理 / generation | 开源项目、Web 应用 | 2026-12-19 | — |
| [Everyone Can Use English](projects/knowledge/tutorials/zuodaotech--everyone-can-use-english.md) | 英语学习资料与 Enjoy 应用项目，结合学习指导与可反复练习的音视频素材处理。 | 按学习手册制定练习计划；使用 Enjoy 整理有权使用的语言练习材料 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [RAGFlow](projects/ai-agents/agent-frameworks/infiniflow--ragflow.md) | 面向文档检索增强生成的服务，提供资料解析、索引、检索及模型查询工作流。 | 建立有授权文档的可搜索集合；核对面向文档的问答能否回查原始来源 | AI 智能体 / agent-frameworks | 开源项目、Web 应用 | 2026-12-19 | — |
| [AirLLM](projects/ai-models/local-inference/lyogavin--airllm.md) | 以分层载入等方式降低大型语言模型加载时的设备内存需求。 | 在有限显存环境评估本地推理；比较层加载方案的内存和延迟取舍 | AI 模型与推理 / local-inference | 开源项目、框架/库 | 2026-12-19 | — |
| [Video2X](projects/video/restoration/k4yt3x--video2x.md) | 用于视频超分辨率和插帧的软件，有命令行与桌面界面。 | 放大有授权的低分辨率画面；检验补帧在运动画面中的效果 | 视频处理 / restoration | 开源项目、桌面软件 | 2026-12-19 | [安装包 6.4.0](https://github.com/k4yt3x/video2x/releases/download/6.4.0/video2x-qt6-windows-amd64-installer.exe) |
| [Book to Skill](projects/ai-agents/skills-mcp/virgiliojr94--book-to-skill.md) | 把有授权的书籍或资料整理为结构化智能体技能，形成可追溯的原则和决策规则。 | 将自有手册整理成团队知识技能；把可公开使用的教材提炼成分章节决策参考 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Bitchat](projects/system-tools/network/permissionlesstech--bitchat.md) | 去中心化通信项目，使用蓝牙网状网络提供近距离消息传递，并提供可选的互联网传输机制。 | 在小范围活动中试验本地消息通信；研究联网和离线两种传输路径的用户体验 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | — |
| [Emil 的界面设计技能](projects/ai-agents/skills-mcp/emilkowalski--skills.md) | 面向设计与工程协作的技能集合，为界面动效和交互设计提供操作规则。 | 讨论某段界面动画是否有助于操作；复核页面的动效时间和一致性 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Desktop Commander MCP](projects/ai-agents/skills-mcp/wonderwhy-er--desktopcommandermcp.md) | 将本地文件及进程操作接入 MCP 客户端，以支持受控的桌面开发工作流。 | 让智能体查看授权项目中的文件；在隔离工作区运行已审阅的开发验证命令 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Pascal Editor](projects/graphics-3d/modeling/pascalorg--editor.md) | 用于浏览器内创建和编辑三维建筑模型，并通过 CLI 或 MCP 管理工作流。 | 快速搭建可修改的建筑空间草图；将既有布局交给团队在浏览器中检查 | 3D 与图形 / modeling | 开源项目、Web 应用 | 2026-12-19 | — |
| [Open Code Review](projects/developer-tools/testing/alibaba--open-code-review.md) | 将代码审查任务接入本地工作流的 CLI，用于检查改动并产出可复核的审查反馈。 | 检查提交前的代码改动并整理发现；为流水线生成开发者可审阅的反馈 | 开发工具 / testing | 开源项目、CLI 工具 | 2026-12-19 | [免安装包 v1.14.15](https://github.com/alibaba/open-code-review/releases/download/v1.14.15/opencodereview-windows-amd64.exe) |
| [ego lite](projects/ai-agents/computer-use/citrolabs--ego-lite.md) | 面向智能体网页自动化的浏览器，使用独立工作空间让用户和智能体并行操作。 | 在独立工作区执行有授权的浏览器回归；让用户与自动化并行核对页面状态 | AI 智能体 / computer-use | 开源项目、桌面软件 | 2026-12-19 | — |
| [Last30Days](projects/ai-agents/skills-mcp/mvanhorn--last30days-skill.md) | 将近期公开网页与社区信息汇总为带来源的研究资料，供智能体进一步核对。 | 整理近期工具发布的公开出处；比较同一话题的近期讨论和官方更新 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Project AIRI](projects/ai-agents/agent-frameworks/moeru-ai--airi.md) | 可自托管的互动虚拟角色项目，组合模型对话、语音和角色表现。 | 在隔离环境原型化语音对话角色；调试角色表达与输入输出的联动 | AI 智能体 / agent-frameworks | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.16.2](https://github.com/moeru-ai/airi/releases/download/v0.16.2/AIRI-0.16.2-darwin-arm64.dmg) |
| [AI Agent Book](projects/knowledge/tutorials/bojieli--ai-agent-book.md) | 介绍 AI 智能体构建、工具调用和工程组织的多语言学习资料。 | 按章节复习智能体设计方法；给团队安排工具调用和评测练习 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Karakeep](projects/system-tools/utilities/karakeep-app--karakeep.md) | 可自托管的收藏工具，用于整理链接、笔记和媒体等资料，并可选自动标签。 | 整理有访问权限的网页和注记；在个人资料库中搜索过往收藏 | 系统与实用软件 / utilities | 开源项目、Web 应用 | 2026-12-19 | — |
| [Jasna](projects/video/restoration/kruk2--jasna.md) | 利用 GPU 进行视频修复的工具，提供基于 BasicVSR++ 的恢复路径，其他功能按上游条件提供。 | 在有权处理的受损素材上比较视频恢复效果；评估连续帧处理造成的细节和伪影 | 视频处理 / restoration | 开源项目、CLI 工具 | 2026-12-19 | — |
| [OfficeCLI](projects/developer-tools/cli/iofficeai--officecli.md) | 用命令行读取或修改 Word、Excel 与 PowerPoint 文件，可供脚本和智能体调用。 | 批量读取已有文档结构；在副本里生成可复核的办公文件 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | [免安装包 v1.0.165](https://github.com/iOfficeAI/OfficeCLI/releases/download/v1.0.165/officecli-win-x64.exe) |
| [AI Job Search](projects/ai-agents/workflows/ai-job-search-dev--ai-job-search.md) | 为求职岗位筛选、材料起草和面试准备组织智能体工作流。 | 根据脱敏经历对照公开岗位要求；整理面试练习题和申请材料草案 | AI 智能体 / workflows | 开源项目、插件 | 2026-12-19 | — |
| [OpenList Desktop](projects/system-tools/file-management/openlistteam--openlist-desktop.md) | 管理 OpenList 实例与 Rclone 本地挂载的跨平台图形界面。 | 在桌面上管理授权的存储连接；检查已有挂载与本地目录配置 | 系统与实用软件 / file-management | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.9.1](https://github.com/OpenListTeam/OpenList-Desktop/releases/download/v0.9.1/OpenList-Desktop_0.9.1_x64-setup.exe) |
| [Exercises Dataset](projects/knowledge/assets/hasaneyldrm--exercises-dataset.md) | 包含动作名称、器械类别、肌群标签、图像与多语说明的结构化练习数据集。 | 为检索界面测试动作分类和多语标签；验证结构化数据能否正确导入 | 知识与资源 / assets | 知识资源 | 2026-12-19 | — |
| [Baoyu Skills](projects/ai-agents/skills-mcp/jimliu--baoyu-skills.md) | 面向智能体的内容工作技能集合，按任务拆分图文制作及内容处理流程。 | 在隔离项目安装单个内容处理技能；对照业务要求选择合适的图文制作步骤 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Obsidian Skills](projects/ai-agents/skills-mcp/obsidianmd--obsidian-skills.md) | 官方 Obsidian 智能体插件与技能，提供笔记格式及库内操作的专门说明。 | 核查笔记和双向链接格式；使用虚构库试验结构化笔记维护 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Waza（tw93）](projects/ai-agents/skills-mcp/tw93--waza.md) | 将开发、验证和评审习惯拆成可加载的智能体技能。 | 把团队约定映射到可调用技能；对同类变更复用验证与评审流程 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [PageAgent](projects/ai-agents/computer-use/alibaba--page-agent.md) | 嵌入网页内部的界面智能体，处理自然语言指令并操作当前页面。 | 为自有站点验证页面内帮助与表单导航；构建仅限测试表单的交互原型 | AI 智能体 / computer-use | 开源项目、框架/库 | 2026-12-19 | — |
| [Video Use](projects/video/editing/browser-use--video-use.md) | 把本地视频素材整理为可对话驱动的剪辑流程，产出最终视频草稿。 | 对有权使用的访谈素材生成剪辑草稿；验证转写、选段和输出是否符合任务 | 视频处理 / editing | 开源项目、插件 | 2026-12-19 | — |
| [AI Berkshire](projects/ai-agents/skills-mcp/xbtlin--ai-berkshire.md) | 为智能体提供价值投资研究方法的技能集合，组织资料阅读和研究问题。 | 对公开财报整理研究提纲；核对研究笔记是否清楚列明假设与出处 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [OmniRoute](projects/ai-agents/workflows/cheaper-inference--omniroute.md) | 统一连接多个授权 AI 提供方的模型路由器，可配置兼容接口和回退逻辑。 | 在有授权的接口间管理模型选择；审查任务调用的服务来源和失败回退 | AI 智能体 / workflows | 开源项目、Web 应用 | 2026-12-19 | [安装包 v3.8.55](https://github.com/cheaper-inference/OmniRoute/releases/download/v3.8.55/OmniRoute-3.8.55-arm64.dmg) |
| [Codebase Memory MCP](projects/ai-agents/skills-mcp/deusdata--codebase-memory-mcp.md) | 把代码、文档、配置与基础设施信息整理成可查询的本地知识图谱。 | 快速找到陌生功能的相关文件；给架构审查追溯文档与代码关系 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Codex Plugin for Claude Code](projects/ai-agents/skills-mcp/openai--codex-plugin-cc.md) | 在 Claude Code 内调用 Codex 完成代码审查或委派开发任务的官方插件。 | 从现有 Claude Code 工作区请求 Codex 审查；在明确范围内交给 Codex 完成子任务 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Crawl4AI](projects/automation/scraping/unclecode--crawl4ai.md) | 为获授权网页访问提供正文提取与结构化转换，可生成 Markdown 或 JSON。 | 整理自有网站内容供检索；在授权样本上比较结构化提取质量 | 自动化与数据 / scraping | 开源项目、框架/库 | 2026-12-19 | — |
| [Browser Use](projects/ai-agents/computer-use/browser-use--browser-use.md) | 利用模型和浏览器会话完成有授权的网页操作，并可通过接口将操作反馈给模型。 | 对自有网页搭建交互验证；在隔离账号中测试表单操作与导航 | AI 智能体 / computer-use | 开源项目、框架/库 | 2026-12-19 | — |
| [MarkItDown](projects/automation/data/microsoft--markitdown.md) | 将常见办公和媒体文件转换为适合检索的 Markdown 文本。 | 把授权文档转换成可搜索文本；比较转换后表格和标题层级 | 自动化与数据 / data | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [Headroom](projects/ai-agents/workflows/headroomlabs-ai--headroom.md) | 压缩日志、检索片段和工具输出等智能体上下文，以控制请求数据量。 | 比较压缩前后的工具输出规模；验证任务关键证据在压缩后是否保留 | AI 智能体 / workflows | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [Waza（Microsoft）](projects/developer-tools/testing/microsoft--waza.md) | 用脚本化试验评估智能体技能、提示词及工作流的 Go CLI。 | 给技能建立能重复运行的评价场景；在版本更新前比较评分与运行证据 | 开发工具 / testing | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Agent Reach](projects/ai-agents/skills-mcp/panniantong--agent-reach.md) | 为智能体组合网页搜索与公开内容读取渠道，按站点使用不同适配器。 | 汇总有授权来源的公开资料；核查不同内容入口的访问和引用完整性 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [LANraragi](projects/system-tools/file-management/difegue--lanraragi.md) | 管理漫画归档并在浏览器阅读的自托管服务。 | 分类有权保存的漫画文件；在私有网络检索并浏览作品归档 | 系统与实用软件 / file-management | 开源项目、Web 应用 | 2026-12-19 | — |
| [Flutter](projects/frontend-design/frameworks/flutter--flutter.md) | 跨平台 UI SDK，可编写在移动端、Web 及桌面运行的应用。 | 构建跨平台原型；将同一组件行为在移动端和桌面进行验证 | 前端与设计 / frameworks | 开源项目、框架/库 | 2026-12-19 | [压缩包 3.50.3](https://storage.googleapis.com/flutter_infra_release/releases/stable/windows/flutter_windows_3.50.3-stable.zip) |
| [React Native](projects/frontend-design/frameworks/react--react-native.md) | 通过 React 构建原生移动应用界面，连接操作系统提供的界面和平台能力。 | 为移动端实现原生界面；复用 React 的组件和状态管理方式 | 前端与设计 / frameworks | 开源项目、框架/库 | 2026-12-19 | — |
| [Rust](projects/developer-tools/cli/rust-lang--rust.md) | Rust 语言工具链源码仓库，包含编译器、标准库和语言文档。 | 安装指定工具链构建 Rust 项目；查阅标准库接口及编译器实现 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | — |
| [TypeScript](projects/developer-tools/cli/microsoft--typescript.md) | 给 JavaScript 提供静态类型检查和编译器，支持类型标注、类型推断及编辑器集成。 | 让团队在提交前检查类型错误；把同一源码编译为项目目标 JS 版本 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Vite](projects/frontend-design/frameworks/vitejs--vite.md) | 前端开发服务器和构建工具，连接框架插件、模块转换与生产打包。 | 让组件开发支持即时刷新；生成可部署的前端构建结果 | 前端与设计 / frameworks | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Tailwind CSS](projects/frontend-design/design-systems/tailwindlabs--tailwindcss.md) | 以工具类组合构建界面的 CSS 框架，支持在项目中配置主题与构建集成。 | 将团队设计令牌应用到网页；为现有站点建立一致的响应式样式 | 前端与设计 / design-systems | 开源项目、框架/库 | 2026-12-19 | [免安装包 v4.3.5](https://github.com/tailwindlabs/tailwindcss/releases/download/v4.3.5/tailwindcss-windows-x64.exe) |
| [Anthropic Financial Services Plugins](projects/ai-agents/skills-mcp/anthropics--financial-services.md) | 金融研究与文档工作流的参考智能体、技能及数据连接器集合。 | 用模拟数据整理研究模板；比较资金资料摘要是否保留出处与计算假设 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Anthropic Knowledge Work Plugins](projects/ai-agents/skills-mcp/anthropics--knowledge-work-plugins.md) | 为知识工作任务提供技能、工具连接与工作流的示例插件集合。 | 在测试空间试用资料整理工作流；把可重复的审阅步骤封装成团队插件 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Understand Anything](projects/ai-agents/skills-mcp/knowifylab--understand-anything.md) | 分析代码仓库并生成可导航的知识图谱，便于查找文件、函数与类及其关系。 | 交接陌生代码库时梳理功能入口；追溯调用关系用于人工评审 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [OpenCLI](projects/automation/data/jackwener--opencli.md) | 把网页与应用的获授权任务封装为统一命令行，适用于可复用的数据读取流程。 | 将可重复的公开资料查询接入终端；用 JSON 输出整理授权测试结果 | 自动化与数据 / data | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Ghost](projects/system-tools/utilities/tryghost--ghost.md) | 用于运营内容站点和通讯订阅的发布平台，可部署到自有服务器。 | 维护独立内容站点及文章草稿；在授权范围内管理订阅列表 | 系统与实用软件 / utilities | 开源项目、Web 应用 | 2026-12-19 | — |
| [Medusa](projects/developer-tools/cli/medusajs--medusa.md) | 面向可定制电商应用的框架，提供产品、购物车、订单与支付等业务模块。 | 用虚构数据验证采购与订单流程；在自有前端接入独立业务模块 | 开发工具 / cli | 开源项目、框架/库 | 2026-12-19 | — |
| [AI Agents for Beginners](projects/knowledge/tutorials/microsoft--ai-agents-for-beginners.md) | Microsoft 发布的多语言智能体入门课程，按课组织概念、实现和练习。 | 学习智能体工具调用及任务编排；为内部培训选择可独立演示的练习 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Open Generative AI](projects/image/generation/anil-matcha--open-generative-ai.md) | 将多种图像和视频生成服务接入工作台，便于在同一处组织生成任务。 | 比较经授权模型的生成结果；用实验素材复核图像工作流 | 图像处理 / generation | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.1.0](https://github.com/Anil-matcha/Open-Generative-AI/releases/download/v2.1.0/Open.Generative.AI-2.1.0-arm64.dmg) |
| [OpenHuman](projects/ai-agents/agent-frameworks/tinyhumansai--openhuman.md) | 提供桌面智能体应用与供开发者集成的 Rust 库，用于本地组织交互与工作流。 | 在隔离测试账户试用桌面助理；调研本地智能体界面与库的连接方式 | AI 智能体 / agent-frameworks | 开源项目、桌面软件 | 2026-12-19 | — |
| [CodeGraph](projects/ai-agents/skills-mcp/colbymchenry--codegraph.md) | 在本地构建代码结构关系，用于协助智能体定位实现和理解变更影响。 | 追查接口的调用方；辅助人工确认代码修改涉及的测试范围 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [AiToEarn](projects/automation/social/yikart--aitoearn.md) | 用于组织内容生成、发布排程和社交账号运营的自托管平台。 | 用测试账号验证内容审批流程；统一安排已授权平台的发布计划 | 自动化与数据 / social | 开源项目、Web 应用 | 2026-12-19 | — |
| [9Router](projects/ai-agents/workflows/decolua--9router.md) | 协调多个授权 AI 提供方的接口路由工具，支持模型选择和可选回退。 | 为测试客户端统一模型调用入口；比较不同模型路线的费用、延迟与错误处理 | AI 智能体 / workflows | 开源项目、Web 应用 | 2026-12-19 | — |
| [Bun](projects/developer-tools/cli/oven-sh--bun.md) | JavaScript 与 TypeScript 工具链，提供运行时、包管理、测试和打包能力。 | 在项目中比较安装和构建流程；验证 Node.js 项目在兼容运行时中的行为 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Scrapy](projects/automation/scraping/scrapy--scrapy.md) | 用于受控网页抓取和结构化资料抽取的 Python 框架。 | 抓取有授权的公开页面形成结构化数据；给自有站点构建可重复的内容检查 | 自动化与数据 / scraping | 开源项目、框架/库 | 2026-12-19 | — |
| [FFmpeg Builds](projects/video/editing/ffmpeg-builds--ffmpeg-builds.md) | 为 Windows 和 Linux 提供 FFmpeg 的持续构建，区分开发分支、发行分支及编译选项。 | 为有权处理的媒体选择转换工具；在自动化环境中固定 FFmpeg 构建 | 视频处理 / editing | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Real-ESRGAN](projects/image/editing/xinntao--real-esrgan.md) | 用于图像超分辨率和修复的模型及推理工具。以历史档案收录。 | 用许可样本比较图像放大效果；研究模型推理与不同退化输入间的关系 | 图像处理 / editing | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [wigolo](projects/automation/scraping/knockoutez--wigolo.md) | 为智能体提供搜索、正文提取及缓存的本地服务，支持 MCP 和程序接口。 | 在获授权内容上比较正文抽取；为可重复的内部资料研究保存本地检索缓存 | 自动化与数据 / scraping | 开源项目、CLI 工具、框架/库 | 2026-12-19 | — |
| [ControlNet](projects/ai-models/vision/lllyasviel--controlnet.md) | 为扩散模型增加外部条件控制的参考实现。以历史研究档案收录。 | 用有权使用的示意图测试生成构图；研究条件输入如何影响扩散生成 | AI 模型与推理 / vision | 开源项目、框架/库 | 2026-12-19 | — |
| [TrackersListCollection](projects/knowledge/assets/xiu2--trackerslistcollection.md) | 维护公开 BitTorrent tracker 的列表，可供兼容客户端选择连接入口。 | 比较公开列表的协议与更新策略；为授权镜像选择可用的种子发现入口 | 知识与资源 / assets | 知识资源 | 2026-12-19 | — |
| [qBittorrent](projects/system-tools/network/qbittorrent--qbittorrent.md) | 基于 Qt 和 libtorrent 的 BitTorrent 客户端，用于管理种子和传输任务。 | 分发开放许可数据集；有序下载和校验已授权的大文件 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | [安装包 release-5.3.1](https://github.com/qbittorrent/qBittorrent/releases/download/release-5.3.1/qbittorrent_5.3.1_x64_setup.exe) |
| [Motrix](projects/system-tools/network/agalwood--motrix.md) | 支持 HTTP、FTP 和 BitTorrent 的跨平台下载管理器。 | 集中排队下载有授权的数据文件；在桌面端观察多个大型下载任务进度 | 系统与实用软件 / network | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.7.1](https://github.com/agalwood/Motrix/releases/download/v2.7.1/Motrix-2.7.1-arm64.dmg) |
| [trackerslist](projects/knowledge/assets/ngosang--trackerslist.md) | 自动维护的公开 BitTorrent tracker 列表，按上游规则定期更新。 | 研究公开 tracker 清单的变化；为获授权的数据分发登记可用入口 | 知识与资源 / assets | 知识资源 | 2026-12-19 | — |
| [DKVideoPlayer](projects/video/editing/doikki--dkvideoplayer.md) | 面向 Android 应用的播放器组件，以历史档案收录。 | 研究 Android 视频播放器可替换的控制层；维护已经使用该库的旧应用 | 视频处理 / editing | 开源项目、框架/库 | 2026-12-19 | — |
| [Animeko](projects/system-tools/utilities/open-ani--animeko.md) | 多平台动画播放与追番记录管理工具，支持选用数据源及同步观看进度。 | 管理有权访问的动画内容和观看记录；在兼容设备间核对同步是否正常 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 v6.4.1](https://github.com/open-ani/animeko/releases/download/v6.4.1/ani-6.4.1-universal.apk) |
| [DPlayer](projects/video/editing/diygod--dplayer.md) | 嵌入网页的 HTML5 视频播放器，支持弹幕界面与播放交互。 | 为有授权的视频页面加入播放器；使用虚构弹幕测试前端渲染 | 视频处理 / editing | 开源项目、框架/库 | 2026-12-19 | — |
| [ZY Player](projects/system-tools/utilities/hunlongyu--zy-player.md) | 跨平台媒体播放及内容记录工具。仅作为旧版项目资料登记。 | 理解旧版跨平台播放器的历史进度设计；帮助维护仍在使用的旧环境 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [GSYVideoPlayer](projects/video/editing/carguo--gsyvideoplayer.md) | 为 Android 应用提供视频播放、视觉滤镜和多种媒体界面扩展的库。 | 为自有应用集成播放器；评估滤镜及播放界面的运行效果 | 视频处理 / editing | 开源项目、框架/库 | 2026-12-19 | — |
| [IINA](projects/system-tools/utilities/iina--iina.md) | 基于 mpv 的 macOS 媒体播放器，提供字幕、播放列表和章节等功能。 | 播放本地授权媒体并调整字幕；利用章节与播放列表管理多段素材 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [Komikku](projects/system-tools/utilities/komikku-app--komikku.md) | 基于 Mihon 相关代码演进的 Android 漫画阅读器，提供可配置的阅览与书库管理。 | 在 Android 管理自有漫画书库；试用适合不同页面方向的阅读设置 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 v1.14.2](https://github.com/komikku-app/komikku/releases/download/v1.14.2/Komikku-arm64-v8a-v1.14.2.apk) |
| [Neko](projects/system-tools/utilities/nekomangaorg--neko.md) | 面向 MangaDex 的非官方 Android 阅读器，提供阅读与收藏管理。 | 在有授权的来源上整理收藏和阅读计划；比较阅读窗口与本地缓存 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 3.8.8](https://github.com/nekomangaorg/Neko/releases/download/3.8.8/neko-arm64-v8a.apk) |
| [Aidoku](projects/system-tools/utilities/aidoku--aidoku.md) | 适用于 Apple 平台的开源漫画阅读器。 | 在 Apple 设备上整理授权漫画；用允许的来源验证阅读与管理方式 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [eso](projects/system-tools/utilities/mabdc--eso.md) | 使用 Flutter 的多平台阅读工具，可按规则组织内容源和浏览记录。作为历史档案收录。 | 研究规则化阅读器的历史设计；维护自有旧版客户端中的书库数据 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [Mihon](projects/system-tools/utilities/mihonapp--mihon.md) | Android 漫画和绘本阅读器，支持阅读方向、不同查看模式和书库管理。 | 导入有权保存的漫画并在设备上归类；为不同版式调整观看方向 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 v0.21.3](https://github.com/mihonapp/mihon/releases/download/v0.21.3/mihon-arm64-v8a-v0.21.3.apk) |
| [NovelReader](projects/system-tools/utilities/newbiechen1024--novelreader.md) | 早期 Android 阅读器示例，含书库和阅读记录持久化。仅作历史参考。 | 研究旧版 Android 阅读应用的数据结构；从隔离环境查看历史项目实现 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [LNReader](projects/system-tools/utilities/lnreader--lnreader.md) | Android 轻小说阅读器，提供书库、阅读界面和可独立配置的来源。 | 整理有权保存的阅读资料；在本机选择适合的阅读样式 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | [安装包 v2.1.5](https://github.com/lnreader/lnreader/releases/download/v2.1.5/LNReader-v2.1.5-universal.apk) |
| [轻小说文库 Android](projects/system-tools/utilities/mewx--light-novel-library_wenku8_android.md) | 使用 Kotlin 和 Jetpack Compose 重写的 Android 阅读客户端，保留旧版历史源码。 | 在授权服务上组织阅读记录；研究传统 Android 视图迁移到 Compose 的方式 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [Kubernetes](projects/system-tools/utilities/kubernetes--kubernetes.md) | 跨主机编排容器化应用的系统，管理副本、部署和服务运行状态。 | 用隔离集群复核容器发布流程；验证应用副本和服务网络的行为 | 系统与实用软件 / utilities | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Electron](projects/frontend-design/frameworks/electron--electron.md) | 用 Web 技术构建跨平台桌面应用的框架。 | 把现有 Web 工作流变成桌面工具；在不同操作系统验证原生窗口行为 | 前端与设计 / frameworks | 开源项目、框架/库 | 2026-12-19 | — |
| [Go](projects/developer-tools/cli/golang--go.md) | Go 语言编译器、标准库和工具链的源码仓库。 | 为项目安装固定 Go 工具链；在隔离环境编译、测试和审查 Go 模块 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | [安装包 go1.27.5](https://go.dev/dl/go1.27.5.windows-amd64.msi) |
| [youtube-dl](projects/automation/scraping/ytdl-org--youtube-dl.md) | 命令行媒体下载工具，支持若干视频服务的公开内容入口。 | 下载拥有保存权利的自有资料；使用授权样本核查元数据及格式 | 自动化与数据 / scraping | 开源项目、CLI 工具 | 2026-12-19 | — |
| [JavaGuide](projects/knowledge/tutorials/snailclimb--javaguide.md) | 面向 Java 后端和计算机基础的系统化学习资料，包含开发实践与面试主题。 | 整理 Java 后端复习计划；定位计算机网络和操作系统学习资料 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Transformers](projects/ai-models/local-inference/huggingface--transformers.md) | 为机器学习模型提供统一的载入、推理与训练接口，覆盖文本、音频、图像及多模态任务。 | 使用已授权的模型完成本地推理；复核模型配置及处理流程是否可复现 | AI 模型与推理 / local-inference | 开源项目、框架/库 | 2026-12-19 | — |
| [Ollama](projects/ai-models/local-inference/ollama--ollama.md) | 用于在设备上运行模型并提供命令行或本地接口的运行环境。 | 建立本地模型推理环境；让授权客户端连接可控的测试模型 | AI 模型与推理 / local-inference | 开源项目、CLI 工具 | 2026-12-19 | [压缩包 v0.40.24](https://github.com/ollama/ollama/releases/download/v0.40.24/ollama-linux-amd64.tar.zst) |
| [System Design Primer](projects/knowledge/tutorials/donnemartin--system-design-primer.md) | 面向可扩展系统的设计学习资料，覆盖缓存、存储、分区、负载均衡和设计练习。 | 准备系统设计学习提纲；用虚构负载场景讨论技术权衡 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [FormCreate Designer](projects/frontend-design/ui/xaboy--form-create-designer.md) | 基于 FormCreate 和 Vue 的界面表单设计器，用于构建可配置表单。 | 为内部工具生成可编辑的表单配置；在浏览器里校对字段和校验规则 | 前端与设计 / ui | 开源项目、框架/库 | 2026-12-19 | — |
| [RuoYi-Vue3](projects/frontend-design/frameworks/yangzongzhuan--ruoyi-vue3.md) | 基于 Vue 3 的 RuoYi 管理端实现，提供组织、角色、菜单及权限界面。 | 用虚构组织数据构建管理后台原型；核对自有应用的菜单与角色配置 | 前端与设计 / frameworks | 开源项目、Web 应用 | 2026-12-19 | — |
| [Spring Boot Demo](projects/knowledge/tutorials/xkcoding--spring-boot-demo.md) | 分模块展示 Spring Boot 与数据库、日志和常用组件集成的示例仓库。以历史资料收录。 | 按模块研究旧版 Spring Boot 的集成方式；为已有旧系统查阅示例配置 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [vue-element-admin](projects/frontend-design/frameworks/panjiachen--vue-element-admin.md) | 以 Vue 和 Element 组件构建的管理端模板。作为历史资料登记。 | 研究旧版后台导航组织；维护使用同一技术栈的内部页面 | 前端与设计 / frameworks | 开源项目、Web 应用 | 2026-12-19 | — |
| [Axios](projects/developer-tools/cli/axios--axios.md) | 支持浏览器和 Node.js 的 HTTP 客户端，提供请求配置、响应处理与拦截器。 | 在前端与服务器端统一组织 API 请求；在测试中验证超时和错误处理 | 开发工具 / cli | 开源项目、框架/库 | 2026-12-19 | — |
| [Sandboxie Classic / Plus](projects/system-tools/utilities/sandboxie-plus--sandboxie.md) | 在 Windows 上为应用提供隔离运行环境，并通过 Classic 和 Plus 两种界面分发。 | 在有授权的 Windows 环境隔离测试程序行为；为本地应用配置独立的文件和注册表写入环境 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-19 | — |
| [God’s Eye View](projects/automation/data/bilawalsidhu--gods-eye-view.md) | 在浏览器中将公开地理与环境数据叠加到三维地球的自托管客户端。 | 用公开地形和环境数据研究地理可视化；评估多图层浏览器界面在团队教学中的表现 | 自动化与数据 / data | 开源项目、Web 应用 | 2026-12-19 | — |
| [lemo-animi](projects/video/generation/lemomo-ai--lemo-animi.md) | 面向 Codex 等智能体的定格动画短片制作技能，组织故事、分镜、图像生成、逐帧动画和声音处理。 | 非商业条件下用自有素材试作短片；比较不同风格的分镜和逐帧动画方案 | 视频处理 / generation | 插件 | 2026-12-19 | — |
| [App Store Compliance Playbook](projects/ai-agents/skills-mcp/mjmirza--app-store-compliance.md) | 提供移动应用商店提交前的检查清单和可选扫描脚本，面向 iOS 与 Android 开发流程。 | 为自有应用安排提交前人工检查；在测试仓库核对扫描规则是否覆盖常见问题 | AI 智能体 / skills-mcp | 插件 | 2026-12-19 | — |
| [React Bits](projects/frontend-design/ui/davidhdev--react-bits.md) | 可预览并按需集成的 React 动效和界面组件集合，提供不同语言及样式方案。 | 为用户自有应用试用单个动效组件；复核组件的交互与浏览器表现 | 前端与设计 / ui | 框架/库 | 2026-12-19 | — |
| [AnyPS5](projects/developer-tools/cli/boykopovar--anyps5.md) | 用于可执行文件互操作性研究的实验性重链接工具，可将特定输入转换成目标平台的本地格式。 | 使用自行生成且具备授权的测试文件研究互操作性；检查工具的转换诊断信息 | 开发工具 / cli | 开源项目、CLI 工具 | 2026-12-19 | — |
| [Waifu2x-Extension-GUI](projects/video/restoration/aaronfeng753--waifu2x-extension-gui.md) | Windows 图形工具，整合多个图像及视频放大、恢复处理引擎，面向个人媒体处理。 | 使用本人拥有权利的图片比较放大效果；离线检查视频恢复前后的画面 | 视频处理 / restoration | 桌面软件 | 2026-12-19 | [压缩包 v3.144.01](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/releases/download/v3.144.01/Waifu2x-Extension-GUI-v3.144.01-Win64.7z) |
| [LunaTV](projects/system-tools/utilities/moontechlab--lunatv.md) | 通过浏览器使用的自托管媒体记录和播放工作台，支持可选存储及观看进度管理。 | 在个人非商业环境管理有权访问的素材；测试个人观看记录同步和数据备份 | 系统与实用软件 / utilities | Web 应用 | 2026-12-19 | — |
| [IndexTTS](projects/ai-models/speech/index-tts--index-tts.md) | 面向文本转语音的模型与推理项目，提供可控发音和零样本参考语音条件。 | 用本人或明确获授权的语音测试配音稿；比较同一文本在不同语音设置下的效果 | AI 模型与推理 / speech | 框架/库 | 2026-12-19 | — |
| [n8n](projects/automation/data/n8n-io--n8n.md) | 用于工作流与智能体编排的可视化自动化平台，结合节点、代码步骤和外部连接器。 | 在隔离测试环境编排自有数据处理任务；验证自动化中的人工审批和失败重试步骤 | 自动化与数据 / data | Web 应用 | 2026-12-19 | — |
| [Awesome Claude Skills](projects/knowledge/awesome-lists/composiohq--awesome-claude-skills.md) | 汇总 Claude 及其他智能体宿主的技能与插件资料索引。 | 按任务查找公开技能来源；对照原作者资料评估兼容性 | 知识与资源 / awesome-lists | 知识资源 | 2026-12-19 | — |
| [Andrej Karpathy Skills](projects/knowledge/tutorials/multica-ai--andrej-karpathy-skills.md) | 公开的编码智能体协作原则资料，聚焦先澄清目标、保持实现简明及控制改动范围。 | 复核团队的任务说明是否含可检验目标；在代码评审中检查无关改动 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Awesome Codex Skills](projects/knowledge/awesome-lists/composio-community--awesome-codex-skills.md) | 围绕 Codex 的技能和工作流公开资源索引，包括指向独立项目的资料。 | 按办公或开发任务检索相关技能；核对独立技能与本地客户端的接入要求 | 知识与资源 / awesome-lists | 知识资源 | 2026-12-19 | — |
| [Scientific Agent Skills](projects/ai-agents/skills-mcp/k-dense-ai--scientific-agent-skills.md) | 面向科研资料整理、数据分析、科学计算与方法复现的智能体技能集合。 | 整理公开文献的来源及检索证据；用公开非敏感数据复核数据分析流程 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Hello Algo](projects/knowledge/tutorials/krahets--hello-algo.md) | 以图解和多语言示例介绍常见数据结构及算法的入门教材。 | 非商业学习中按章节复习算法；用虚构输入核查各种数据结构的基本行为 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [GitHub 中文排行榜（历史快照）](projects/knowledge/awesome-lists/cailun521--growinggit-github-chinese-top-charts.md) | 中文 GitHub 项目排行榜及分类导航的历史资料。 | 观察历史项目分类方式；在有需要时从原始项目核对其当前功能 | 知识与资源 / awesome-lists | 知识资源 | 2026-12-19 | — |
| [RINGS](projects/system-tools/utilities/yeyunbingyang--rings.md) | 个人事务与计划管理工作台，将资料捕捉、目标、任务和时间调度纳入同一工作流。 | 了解目标和任务之间的组织方式；用虚构个人计划评估时间调度工作台 | 系统与实用软件 / utilities | Web 应用 | 2026-12-19 | — |
| [AI Website Cloner Template](projects/ai-agents/workflows/jcodesmore--ai-website-cloner-template.md) | 为已有授权的网站迁移任务提供页面梳理、实现和浏览器比较的智能体工程模板。 | 将本人拥有的网站内容迁移到新的技术栈；在受授权的测试原型上核对组件迁移后的页面交互 | AI 智能体 / workflows | 开源项目、插件 | 2026-12-19 | — |
| [Python 100 Days](projects/knowledge/tutorials/jackfrued--python-100-days.md) | 按阶段组织 Python 基础知识、练习及开发方向的中文学习资料。 | 按章节制定 Python 入门计划；从原文定位工程练习主题 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [Springboot Notebook](projects/knowledge/tutorials/chengxy-nds--springboot-notebook.md) | 围绕 Spring Boot 与常见服务集成的中文案例索引和学习资料。以历史资料收录。 | 查找旧版 Spring Boot 的集成主题；整理 Java 后端学习资料的出处 | 知识与资源 / tutorials | 知识资源 | 2026-12-19 | — |
| [musicdl](projects/audio/editing/charlespikachu--musicdl.md) | 面向学习和测试的 Python 音乐资料搜索与获取工具，包含多个独立平台接入模块。 | 在许可明确的公开音乐样本上研究元数据字段；以拥有下载权利的内容测试个人非商业资料整理流程 | 音频与音乐 / editing | CLI 工具、框架/库 | 2026-12-19 | — |
<!-- catalog:end -->

## 维护方式

1. 先阅读 [AGENTS.md](AGENTS.md)、[分类规范](categories/README.md)、[registry.json](registry.json) 与 [新增资源模板](templates/resource.md)。
2. 新增资源时在 `projects/<一级分类>/<二级分类>/<slug>.md` 建立档案（须含“## 使用场景”），并在 `registry.json` 追加登记；更新资源时保留首次登记时间与历史版本。
3. 修改后运行构建与校验：

```bash
python scripts/build.py
python scripts/build.py --check
python -m unittest discover -s scripts -p 'test_*.py'
```

4. 本地预览：在仓库根目录运行 `python -m http.server 8765`，浏览 `http://127.0.0.1:8765/index.html`。

### 数据原则

- 每个资源只建立一份 Markdown 档案，`registry.json` 维护名称、说明、使用场景、分类、类型、平台、标签、协议、版本与官方来源等结构化字段。
- 不在本仓库转载第三方安装包，只登记官方来源与已核实的固定版本下载；登记不代表已安装、实机测试或安全审计，新资源默认状态为「待测试」。
- 资源库 Stars、Forks 在联网时自动查询，断网或查询失败时显示最后成功快照；热门榜单和周期增量仍使用历史查询快照。下载前请核对官方发布说明、签名、哈希与系统兼容性。

### 自动化

- **Catalog validation**（`.github/workflows/catalog.yml`）：推送与 PR 时运行单元测试、`build.py --check`、重建一致性检查与浏览器走查，并上传 HTML 产物。
- **Deploy OpenSourceHub to Pages**（`.github/workflows/pages.yml`）：`index.html` 或工作流文件变更推送至 `main`、或手动触发时，发布静态站点到 GitHub Pages。首次部署需在仓库 Settings → Pages 将来源设为 **GitHub Actions**。
- `updates.json` 为离线基线，仍可通过本地 `python scripts/track_releases.py` 和 `python scripts/build.py` 手动更新。在线资源页通过 GitHub API 自动更新 Stars、Forks，并在浏览器缓存最后成功值；查询不会写回仓库。
