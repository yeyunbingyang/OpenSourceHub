# Impeccable

- 编号：OSH-000008
- 登记时间：2026-12-18T12:48:00+08:00
- 一级分类 / 二级分类：AI 智能体 / skills-mcp
- 资源类型：开源项目、插件
- 平台：跨平台（依赖 Agent）
- 标签：Agent Skills、前端设计、设计审计、无障碍、CLI
- 协议：Apache-2.0
- 版本：4.13.16（main package.json）
- 状态：待测试

## 项目介绍

用于编码 Agent 的前端设计与审计工具，提供 critique、audit、polish、typeset、layout 等针对性操作及确定性设计问题检测，帮助改善已有 UI 的视觉和工程质量。

## 使用场景

- 审查现有 Light Atlas 界面的视觉质量并确定修正优先级
- 检测通用 AI 模板痕迹、排版与间距问题
- 对页面进行响应式、可访问性及前端性能审计

## 核心能力与技术原理

- 针对组件的 critique 和 audit
- 设计问题检测 CLI
- PRODUCT.md 与 DESIGN.md 上下文维护

## 官方仓库、网站及软件下载

- 官方仓库：https://github.com/pbakaus/impeccable
- 技能文档：https://github.com/pbakaus/impeccable/blob/main/README.md
- 许可证：https://github.com/pbakaus/impeccable/blob/main/LICENSE
- 官方网站：https://impeccable.style
- 源码版本依据：https://github.com/pbakaus/impeccable/blob/main/package.json
- 未登记独立 Windows 安装包，不将技能安装命令冒充软件安装包下载。

## 安装方式与安全注意事项

官方或兼容安装方式（仅记录，未执行）：

```bash
npx impeccable install
```

安装前检查当前客户端、依赖、权限和官方文档；不自动安装或执行第三方脚本。

## 使用记录与版本变更

- 2026-12-18：首次登记，来源核实；未进行安装、运行或安全审计。
- 登记版本为 main 分支 package.json 的 CLI 源码版本，并非已确认的 npm 稳定发布。上游最新扩展版 ext-v1.5.6 与 Skill/CLI 版本体系不同，不混用。

## 软件展示

暂无已登记的官方截图或视频；可从官方仓库查看演示。

## 运行环境与优势限制

- 支持的编码 Agent
- Node.js 18.19+（当前 package.json engines）；部分浏览器功能需要 Chrome 或 Edge
- 具体客户端与版本兼容性以官方文档及实际测试为准。

## 相关项目及官方来源

- UI UX Pro Max：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Frontend Design：https://github.com/anthropics/skills
- Taste Skill：https://github.com/Leonxlnx/taste-skill
- Google Stitch Skills：https://github.com/google-labs-code/stitch-skills
