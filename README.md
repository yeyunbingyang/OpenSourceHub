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
| [UI UX Pro Max](projects/ai-agents/skills-mcp/ui-ux-pro-max.md) | 面向编码 Agent 的 UI/UX 设计知识库与检索工具，按产品类型、风格、配色、字体、交互及技术栈生成设计系统，并提供响应式和无障碍检查规则。 | 为前端新页面生成可复用的颜色、排版和间距规范；为 OpenSourceHub 资源检索、分类导航和响应式布局制定设计方案；对照可访问性、交互反馈和页面性能规则开展设计评审 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Frontend Design](projects/ai-agents/skills-mcp/frontend-design.md) | Anthropic 官方技能集合中的 frontend-design，依据真实业务内容进行独立艺术指导、色彩与字体规划、构图设计、前端实现和自我审查，减少通用模板化界面。 | 为开源资源门户建立具有辨识度的视觉方向；根据同一业务需求独立设计差异明显的页面结构；审查标题排版、视觉层级、内容真实性及无意义装饰 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Taste Skill](projects/ai-agents/skills-mcp/taste-skill.md) | 为编码 Agent 提供艺术指导、视觉参考选择、内容写作、布局及本地浏览器审查的前端技能，强调主题辨识度、真实内容、克制装饰和实际响应式体验。 | 构建独立前端竞稿并研究同类产品；检查 OpenSourceHub 桌面与移动端的视觉层级和阅读效率；通过浏览器截图定位问题并开展修改前后对比审查 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Impeccable](projects/ai-agents/skills-mcp/impeccable.md) | 用于编码 Agent 的前端设计与审计工具，提供 critique、audit、polish、typeset、layout 等针对性操作及确定性设计问题检测，帮助改善已有 UI 的视觉和工程质量。 | 审查现有 Light Atlas 界面的视觉质量并确定修正优先级；检测通用 AI 模板痕迹、排版与间距问题；对页面进行响应式、可访问性及前端性能审计 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
| [Google Stitch Skills](projects/ai-agents/skills-mcp/google-stitch-skills.md) | Google Labs 的 Stitch Agent Skills 与插件集合，遵循 Agent Skills 开放标准，围绕 Stitch MCP 提供从设计、设计规范提取到代码及视觉迭代的工作流。 | 将设计构思转化为可评审的 Stitch 界面方案；提取并维护 DESIGN.md 设计规范；在支持的编码 Agent 内衔接设计、前端代码与视觉迭代 | AI 智能体 / skills-mcp | 开源项目、插件 | 2026-12-18 | — |
<!-- catalog:end -->

## 维护方式

每个资源只建立一份 Markdown 档案；`registry.json` 管理项目说明、使用场景、分类、平台、登记时间及下载等结构化字段。README 的已登记资源表由构建脚本自动同步。编辑后运行 `python scripts/build.py` 重新生成 `index.html`，并执行 `python scripts/build.py --check`。GitHub Actions 自动检查并构建 HTML artifact。HTML 支持直接在本地浏览器打开，不依赖服务器或第三方 CDN。GitHub Pages 使用专用 pages.yml 工作流发布，首次部署需在 Settings → Pages 选择 GitHub Actions。

不在本仓库转载第三方安装包，仅登记官方来源。登记不代表已安装或通过安全审计。
