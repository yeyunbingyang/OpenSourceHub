# Chrome DevTools MCP

- 编号：OSH-000007
- 登记时间：2026-12-18T12:00:00+08:00
- 一级分类 / 二级分类：AI 智能体 / skills-mcp
- 资源类型：开源项目、插件
- 平台：Windows、macOS、Linux
- 标签：MCP、Chrome DevTools、浏览器调试、性能分析、Puppeteer
- 协议：BSD-3-Clause
- 版本：chrome-devtools-mcp-v1.17.0
- 状态：待测试

## 项目介绍

Chrome DevTools 团队维护的 MCP 服务与 CLI，让 AI 编码 Agent 连接真实 Chrome，执行浏览器自动化、网络与控制台检查、截图、性能追踪和调试分析。

## 使用场景

- 让 Agent 检查真实 Chrome 页面、网络请求和控制台错误
- 采集性能 trace 并分析页面加载和运行表现
- 自动化网页交互、截图与调试验证

## 核心能力与技术原理

- Chrome DevTools 调试能力
- 性能追踪与分析
- 网络请求、控制台和截图检查
- 同时提供 MCP 与 CLI 工作方式

## 运行环境与优势限制

- 官方支持 Google Chrome 与 Chrome for Testing
- 需要 Node.js 运行服务
- 浏览器内容会暴露给已连接的 MCP 客户端，避免在敏感页面启用

## 官方仓库、网站及软件下载

- [官方源码与项目说明](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [登记版本发布](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.17.0)
- [最新发布入口](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/latest)

本档案仅登记官方源码、版本和项目能力，不在本仓库转载第三方安装包。未登记未经核实的直链、哈希或资产信息；登记不代表已安装、运行或完成安全审计。

## 安装方式与安全注意事项

按官方 README 与发布说明安装，下载前核对仓库所有者、版本和文件来源。涉及浏览器页面、系统权限、启动盘写入或 MCP 数据访问时，先确认目标范围和授权；不要将 API Key、Cookie、个人资料或敏感页面内容交给不可信 Agent。

## 相关项目及官方来源

- OSH-000005
- OSH-000006

- [官方仓库](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [官方发布](https://github.com/ChromeDevTools/chrome-devtools-mcp/releases/tag/chrome-devtools-mcp-v1.17.0)

## 使用记录与版本变更

- 2026-12-18T12:00:00+08:00：首次登记；已核对官方仓库 README、许可证信息（如仓库提供）及发布版本。尚未进行本机安装、实机运行或独立安全审计。
