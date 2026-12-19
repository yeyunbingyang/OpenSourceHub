# OpenSourceHub

个人开源项目与软件资源管理中心 · Markdown + HTML

**🌐 在线预览：[https://yeyunbingyang.github.io/OpenSourceHub/](https://yeyunbingyang.github.io/OpenSourceHub/)**

[进入在线页面](https://yeyunbingyang.github.io/OpenSourceHub/) · [Pages 部署记录](https://github.com/yeyunbingyang/OpenSourceHub/actions/workflows/pages.yml)

> 数据源：每项资源一份 Markdown 档案 + `registry.json` 结构化索引；`index.html` 由构建脚本生成，可离线直接打开，不依赖服务器或第三方 CDN。当前共登记 **43** 个项目，覆盖 **12** 个功能分类。

## 界面与功能

- **发现（首页）**：浅蓝主题与 Canvas 功能方向气泡图谱（12 个方向 + 项目数量，默认静止，拖动旋转、悬停查看数据、点击进入分类），保留首页介绍和搜索；按分类和平台浏览。
- **资源库**：双列卡片网格，支持关键词、子分类、资源类型、平台、状态筛选与排序；卡片展示 Stars 快照、分类标签、版本、协议、平台与收录日期，点击进入离线详情档案。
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
| [Freefall](projects/ai-agents/computer-use/freefall.md) | 开源语音与屏幕交互桌面 AI Agent，类似 Skydive；通过视觉理解、模型规划与安全校验执行鼠标键盘操作，支持多模型及 MCP 接入。 | 语音控制桌面软件与浏览器；屏幕操作指导与软件学习；重复性 GUI 操作自动化；Computer Use、MCP 与本地视觉模型研究 | AI 智能体 / computer-use | 开源项目、桌面软件 | 2026-12-17 | — |
| [Opensky](projects/ai-agents/computer-use/opensky.md) | 开源跨平台桌面 AI Agent，通过语音或文本理解屏幕、定位控件并执行电脑操作；支持 ChatGPT 登录、API、本地语音识别及本地模型。 | 语音控制桌面软件和浏览器；屏幕标注、控件定位与操作指导；重复 GUI 工作流录制与执行；本地 Computer Use 与多模型接入研究 | AI 智能体 / computer-use | 开源项目、桌面软件 | 2026-12-17 | — |
| [Argus](projects/system-tools/utilities/argus.md) | 基于 Rust 和 GPUI Kit 的原生 Windows 任务管理器，提供进程、硬件性能、服务、启动项、连接与文件占用管理，默认保留 30 天资源历史；支持可选的本地只读 MCP 查询。 | 排查 CPU、内存、磁盘及 GPU 资源占用异常；回看电脑卡顿时段的高负载进程；定位文件占用与端口所属进程；管理启动项和服务，研究本地系统监控及 MCP 集成 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | — |
| [Obscura](projects/automation/scraping/obscura.md) | 采用 Rust 编写的独立无头浏览器引擎，使用 V8 执行 JavaScript，提供 CDP 接口与 Playwright、Puppeteer 自动化兼容能力，支持网页内容提取、截图及 PDF 导出；无需启动 Chromium 浏览器进程。 | 在获授权网页上进行自动化测试与内容提取；为 AI 智能体提供网页读取与操作能力；生成网页截图和 PDF 文档；研究轻量浏览器引擎及 CDP 自动化兼容性 | 自动化与数据 / scraping | 开源项目、CLI 工具 | 2026-12-18 | — |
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
| [Cinetic](projects/ai-agents/skills-mcp/cinetic.md) | 面向编码代理的运动设计技能与工具包。Cinetic Studio 可根据自然语言 brief 辅助完成视频脚本、动画、配乐剪辑与导出检查，并交付可编辑源代码；同时提供 Codex、Claude Code 插件及 Remotion 工具包。 | 让 Codex 或 Claude Code 根据产品 brief 制作发布视频、功能演示和产品更新短片；将产品概念、技术原理或功能差异转化为带动画、配乐和字幕的解释视频；在已有 Remotion 项目中复用 Cinetic 2 工具包，或用 Studio 创建可编辑的动画源文件；在本地通过示例工程学习动效、合成、节奏审查、音频对比与视频导出检查 | AI 智能体 / skills-mcp | 开源项目、插件、知识资源 | 2026-12-19 | — |
| [ffmpeg-skill](projects/video/editing/ffmpeg-skill.md) | 面向 AI 编码 Agent 的本地视频与音频处理技能，基于 FFmpeg / FFprobe 提供结构化剪辑工具和 MCP 接口，覆盖裁剪拼接、画幅适配、字幕、静音处理、音频清理、响度标准化、多平台导出及输出验证；不依赖云端 API。 | 让 Codex、Claude Code 或 Cursor 根据自然语言指令完成视频裁剪、拼接、横竖屏适配及平台导出；为视频自动添加字幕、卡拉 OK 高亮、图文叠加，并处理静音片段与音频响度；在本地批量处理视频和音频素材，避免将原始媒体上传到云端服务；通过 FFprobe、交付检查和画面联系表验证输出文件的时长、分辨率、帧率及音频参数 | 视频处理 / editing | 开源项目、CLI 工具、插件 | 2026-12-19 | — |
| [Build Your Own X](projects/knowledge/tutorials/codecrafters-io--build-your-own-x.md) | 循序渐进的开源教程合集，汇集从零实现常见技术的学习路线，涵盖 3D 渲染、AI 模型、数据库、分布式系统、操作系统、编程语言、浏览器和 Web 服务器等主题。仓库主要聚合外部教程与示例，不是一个可直接安装的软件。 | 按主题选择教程，系统学习计算机基础与软件工程原理；通过从零实现项目理解数据库、网络协议、渲染器和编程语言；为个人学习计划或课程设计寻找结构化实践资料 | 知识与资源 / tutorials | 知识资源、开源项目 | 2026-12-19 | — |
| [Awesome](projects/knowledge/awesome-lists/sindresorhus--awesome.md) | 由 Sindre Sorhus 维护的高质量 Awesome 清单索引，按平台、编程语言、前后端、计算机科学、数据库、安全、媒体、学习和开发环境等主题汇总社区维护的专题资源列表。 | 按技术领域发现精选的开源工具、教程、书籍和资料清单；为新技术调研建立专题资源入口；通过专题 Awesome 列表扩展技术选型与学习路径 | 知识与资源 / awesome-lists | 知识资源、开源项目 | 2026-12-19 | — |
| [Public APIs](projects/automation/data/public-apis--public-apis.md) | 社区维护的公共 API 目录，按应用领域整理可供开发者集成的公开 API，并提供简要说明及相关文档入口。适合作为 API 调研和原型开发的发现索引；具体服务的可用性、认证要求、免费额度与商业条款需以 API 提供方为准。 | 寻找天气、地理、金融、媒体等领域的 API 服务；为应用原型和自动化工作流筛选数据接口；对比 API 的认证方式、文档和使用限制 | 自动化与数据 / data | 知识资源、开源项目 | 2026-12-19 | — |
| [REA — Reverse Engineer Anything](projects/developer-tools/cli/morluto--rea.md) | 面向编码智能体的逆向分析工具集。它连接原生二进制、JavaScript/Electron 应用、.NET 程序集和网站检查工具，使智能体能够调查应用功能实现、查看证据并将理解结果用于自己的项目；分析在本机执行，并强调呈现结论依据与局限。 | 让编码智能体调查桌面应用、游戏或网站的功能行为；检查二进制、Electron 应用及 .NET 程序集以辅助兼容性研究；从终端或 MCP/Agent 工具链调用分析能力 | 开发工具 / cli | 开源项目、CLI 工具、插件 | 2026-12-19 | — |
| [OpenClaw](projects/ai-agents/agent-frameworks/openclaw--openclaw.md) | 可自托管的开源个人 AI 助手，通过 Gateway 将智能体接入 WhatsApp、Telegram、Discord、Slack、Teams 等消息渠道，并提供桌面与移动端应用。模型和 Agent harness 可替换，状态、记忆及凭据由用户在自己的设备上管理。 | 搭建跨聊天平台的个人 AI 助手；将可配置的模型与工具接入日常消息工作流；在自有设备或服务器上运行个人 Gateway 并管理会话 | AI 智能体 / agent-frameworks | 开源项目、桌面软件、CLI 工具 | 2026-12-19 | — |
| [Skills for Real Engineers](projects/ai-agents/skills-mcp/mattpocock--skills.md) | Matt Pocock 维护的工程实践 Agent Skills 集合，提供可组合、可编辑的技能文件，帮助 Claude Code、Codex、GitHub Copilot、Gemini CLI 及其他兼容 Agent 执行工程设计、代码质量和日常开发任务。 | 为编码 Agent 增加工程实践和代码质量工作流；在多个 Agent 工具间复用统一的技能规范；按项目需要选取并修改技能，而非引入完整流程框架 | AI 智能体 / skills-mcp | 开源项目、插件、知识资源 | 2026-12-19 | — |
| [Superpowers](projects/ai-agents/skills-mcp/obra--superpowers.md) | 面向编码智能体的完整软件开发方法论与可组合技能框架，将需求澄清、设计确认、实施计划、测试驱动开发和子智能体协作组织成可执行流程，支持多种主流编码 Agent。 | 让编码 Agent 在写代码前先澄清需求并形成设计；把任务拆分为可审查的实施计划；在团队中复用测试驱动和子智能体协作流程 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Everything Claude Code (ECC)](projects/ai-agents/skills-mcp/affaan-m--ECC.md) | 面向 Claude Code、Codex、OpenCode、Cursor 等编码智能体的性能与工作流配置集合，涵盖 Skills、Instincts、记忆、Hooks、MCP、安全规则和研究优先的开发方法，目标是改善 Agent 的上下文管理与工程执行质量。 | 为编码 Agent 配置可复用的工程技能和规则；改进项目上下文、记忆与研究优先工作流；评估 MCP、Hooks 和安全策略如何融入开发环境 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-19 | — |
| [Hermes Agent](projects/ai-agents/agent-frameworks/NousResearch--hermes-agent.md) | Nous Research 开发的自我改进型个人 AI Agent，提供终端交互界面、跨渠道消息 Gateway、可切换模型提供方、记忆检索、技能创建与改进，以及定时自动化能力，可部署在个人设备或远程服务器。 | 搭建可通过聊天平台访问的个人 AI Agent；在远程服务器运行持续在线的助手；研究长期记忆、技能自改进与定时 Agent 工作流 | AI 智能体 / agent-frameworks | 开源项目、CLI 工具、桌面软件 | 2026-12-19 | — |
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
- Stars、Forks 与周期增量为查询快照，非实时值；下载前请核对官方发布说明、签名、哈希与系统兼容性。

### 自动化

- **Catalog validation**（`.github/workflows/catalog.yml`）：推送与 PR 时运行单元测试、`build.py --check`、重建一致性检查与浏览器走查，并上传 HTML 产物。
- **Deploy OpenSourceHub to Pages**（`.github/workflows/pages.yml`）：`index.html` 或工作流文件变更推送至 `main`、或手动触发时，发布静态站点到 GitHub Pages。首次部署需在仓库 Settings → Pages 将来源设为 **GitHub Actions**。
- `updates.json` 不再由定时工作流刷新；需要更新版本与 Stars 快照时，在本地运行 `python scripts/track_releases.py` 后执行 `python scripts/build.py`，并一并提交 `updates.json` 与 `index.html`。
