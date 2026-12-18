# Playwright MCP

- 编号：OSH-000006
- 登记时间：2026-12-18T12:00:00+08:00
- 一级分类 / 二级分类：AI 智能体 / skills-mcp
- 资源类型：开源项目、插件
- 平台：Windows、macOS、Linux
- 标签：MCP、Playwright、浏览器自动化、可访问性树、测试
- 协议：Apache-2.0
- 版本：v0.0.88
- 状态：待测试

## 项目介绍

Microsoft 维护的 Playwright Model Context Protocol 服务，将浏览器自动化能力封装为 MCP 工具，使用结构化可访问性快照帮助大语言模型定位和操作网页。

## 使用场景

- 在支持 MCP 的 Agent 客户端中执行网页导航、表单操作与页面检查
- 构建基于真实浏览器的端到端测试和探索流程
- 通过结构化页面信息减少对视觉模型和截图定位的依赖

## 核心能力与技术原理

- Playwright 驱动真实浏览器
- MCP 工具接口
- 基于可访问性快照的页面理解
- 适合需要持续浏览器上下文的 Agent 工作流

## 运行环境与优势限制

- Node.js 20 或更新版本
- 需要兼容的 MCP 客户端
- Playwright 浏览器运行依赖按官方配置安装

## 官方仓库、网站及软件下载

- [官方源码与项目说明](https://github.com/microsoft/playwright-mcp)
- [登记版本发布](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)
- [最新发布入口](https://github.com/microsoft/playwright-mcp/releases/latest)

本档案仅登记官方源码、版本和项目能力，不在本仓库转载第三方安装包。未登记未经核实的直链、哈希或资产信息；登记不代表已安装、运行或完成安全审计。

## 安装方式与安全注意事项

按官方 README 与发布说明安装，下载前核对仓库所有者、版本和文件来源。涉及浏览器页面、系统权限、启动盘写入或 MCP 数据访问时，先确认目标范围和授权；不要将 API Key、Cookie、个人资料或敏感页面内容交给不可信 Agent。

## 相关项目及官方来源

- OSH-000005
- OSH-000007

- [官方仓库](https://github.com/microsoft/playwright-mcp)
- [官方发布](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88)

## 使用记录与版本变更

- 2026-12-18T12:00:00+08:00：首次登记；已核对官方仓库 README、许可证信息（如仓库提供）及发布版本。尚未进行本机安装、实机运行或独立安全审计。
