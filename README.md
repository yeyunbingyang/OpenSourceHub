# OpenSourceHub

个人开源项目与软件资源管理中心 · Markdown + HTML

**🌐 在线管理中心：[https://yeyunbingyang.github.io/OpenSourceHub/](https://yeyunbingyang.github.io/OpenSourceHub/)**

[进入在线页面](https://yeyunbingyang.github.io/OpenSourceHub/) · [Pages 部署记录](https://github.com/yeyunbingyang/OpenSourceHub/actions/workflows/pages.yml)

首次使用须完成 GitHub Pages 部署；若出现 404，请检查部署工作流是否成功。

## 阶段 05 · 智能资源管理

保留原有界面与上游版本追踪；新增公开 Stars / URL 批量采集、分类建议、待审核中心、显式批准及导出。

## 快速入口

- [HTML 可视化资源库](index.html)
- [在线资源中心（GitHub Pages）](https://yeyunbingyang.github.io/OpenSourceHub/)
- [项目与软件分类规范](categories/README.md)
- [统一注册索引](registry.json)
- [新增资源模板](templates/resource.md)
- [Agent 统一维护入口](AGENTS.md)
- [开发工作流与技能来源](docs/development-workflow.md)
- [界面设计规范](DESIGN.md)
- [维护与 Pages 部署手册](docs/maintenance.md)
- [建设版本记录](docs/versions.json)
- [上游检测快照](updates.json)
- [待审核队列](inbox.json)
- [批量采集脚本](scripts/intake.py)
- [版本追踪工作流](https://github.com/yeyunbingyang/OpenSourceHub/actions/workflows/releases.yml)
- [自动校验记录](https://github.com/yeyunbingyang/OpenSourceHub/actions)

## 已登记资源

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
| [Microsoft PowerToys](projects/system-tools/utilities/powertoys.md) | 微软维护的 Windows 系统增强工具集，包含窗口置顶、FancyZones、PowerToys Run、键盘管理器、颜色选择器、批量重命名和多种效率工具。 | 自定义窗口布局和多显示器工作区；快速启动应用、文件和命令；重映射键盘快捷键及鼠标行为；批量重命名文件、取色和提升日常 Windows 操作效率 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | — |
| [UniGetUI](projects/system-tools/utilities/unigetui.md) | Devolutions 维护的图形化软件包管理前端，聚合 WinGet、Scoop、Chocolatey 等包管理器，帮助用户统一搜索、安装、更新和卸载应用。 | 集中搜索和安装 Windows 常用软件；检查并批量更新已安装应用；统一管理多个包管理器的软件清单；通过图形界面执行软件包安装、升级和卸载 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | — |
| [Ventoy](projects/system-tools/utilities/ventoy.md) | 开源多系统启动 USB 制作工具。安装 Ventoy 后可直接将多个 ISO、WIM、IMG、VHD(x) 或 EFI 镜像复制到 U 盘，通过启动菜单选择镜像，无需每次重新格式化。 | 制作包含多个系统镜像的维护启动 U 盘；在同一介质中管理 Windows、Linux 和 WinPE 镜像；维护电脑、安装操作系统和运行诊断环境 | 系统与实用软件 / utilities | 开源项目、桌面软件 | 2026-12-18 | — |
| [UI UX Pro Max](projects/frontend-design/design-systems/ui-ux-pro-max.md) | 面向 AI 编码 Agent 的 UI/UX 设计技能库，提供可检索的设计风格、配色、字体、组件模式和设计推理规则，辅助生成一致且有明确视觉方向的产品界面。 | 为新产品确定设计方向、配色与字体系统；为不同页面建立一致的组件和布局规范；在编码前检索行业界面模式并形成设计决策；对 AI 生成界面提供可复用的 UI/UX 约束 | 前端与设计 / design-systems | 开源项目、知识资源 | 2026-12-18 | — |
| [Impeccable](projects/frontend-design/design-systems/impeccable.md) | 面向 AI 编码 Agent 的前端设计与审查技能集，提供设计初始化、界面改进、critique 和 audit 等工作流，帮助减少模板化视觉并提升已实现界面的完成度。 | 为现有前端项目建立视觉设计基线；改进排版、层级、色彩、间距和组件表现；使用 critique 与 audit 检查 AI 生成的界面；在多种编码 Agent 中复用统一设计工作流 | 前端与设计 / design-systems | 开源项目、知识资源 | 2026-12-18 | — |
| [Google Stitch Skills](projects/frontend-design/design-systems/google-stitch-skills.md) | Google Labs 发布的 Stitch Agent Skills 与插件集合，遵循 Agent Skills 开放规范，为编码 Agent 提供 Stitch 设计生成、编辑和设计到实现的协作能力。 | 通过自然语言生成和迭代 UI 设计稿；让 Agent 在设计工具与代码项目之间传递界面上下文；将 Stitch MCP 接入支持的编码 Agent；探索从界面原型到前端实现的设计协作流程 | 前端与设计 / design-systems | 开源项目、知识资源、插件 | 2026-12-18 | — |
| [Frontend Design（Anthropic Skills）](projects/frontend-design/design-systems/frontend-design.md) | Anthropic Skills 仓库中的 frontend-design 技能，指导 Agent 在实现界面前先明确产品内容、视觉方向、排版和设计约束，再完成实现与自评。 | 在前端开发开始前明确视觉方向和页面结构；避免套用通用模板、默认渐变和无差异卡片布局；将内容层级、排版、色彩和交互要求纳入实现计划；在完成界面后进行设计自评并结合浏览器验收 | 前端与设计 / design-systems | 知识资源、开源项目 | 2026-12-18 | — |
<!-- catalog:end -->

## 维护方式

每个资源只建立一份 Markdown 档案；`registry.json` 管理项目说明、使用场景、分类、平台、登记时间及下载等结构化字段。README 的已登记资源表由构建脚本自动同步。编辑后运行 `python scripts/build.py` 重新生成 `index.html`，并执行 `python scripts/build.py --check`。GitHub Actions 自动检查并构建 HTML artifact。HTML 支持直接在本地浏览器打开，不依赖服务器或第三方 CDN。GitHub Pages 使用专用 pages.yml 工作流发布，首次部署需在 Settings → Pages 选择 GitHub Actions。

不在本仓库转载第三方安装包，仅登记官方来源。登记不代表已安装或通过安全审计。
