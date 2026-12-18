# Agent Browser

- 编号：OSH-000005
- 登记时间：2026-12-18T12:00:00+08:00
- 一级分类 / 二级分类：AI 智能体 / computer-use
- 资源类型：开源项目、CLI 工具
- 平台：Windows、macOS、Linux
- 标签：AI Agent、浏览器自动化、Rust、CLI、Playwright
- 协议：Apache-2.0
- 版本：v0.45.1
- 状态：待测试

## 项目介绍

Vercel Labs 提供的 Rust 原生浏览器自动化 CLI，为 AI Agent 提供页面访问、可访问性树快照和基于元素引用的交互能力；浏览器会话可跨命令保持。

## 使用场景

- 让 AI Agent 读取网页结构并执行点击、输入、导航等浏览器任务
- 以命令行方式构建可重复的网页操作流程
- 为浏览器 Agent 提供轻量级页面快照与动作反馈

## 核心能力与技术原理

- Rust 原生 CLI
- 可访问性树快照与元素 ref
- 跨命令保持浏览器会话
- 支持 npm、npx 与 Homebrew 安装

## 运行环境与优势限制

- 需要 Node.js/npm 运行安装命令
- 首次使用需下载 Chrome for Testing 浏览器
- 具体系统权限与浏览器依赖按官方安装文档配置

## 官方仓库、网站及软件下载

- [官方源码与项目说明](https://github.com/vercel-labs/agent-browser)
- [登记版本发布](https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.1)
- [最新发布入口](https://github.com/vercel-labs/agent-browser/releases/latest)

本档案仅登记官方源码、版本和项目能力，不在本仓库转载第三方安装包。未登记未经核实的直链、哈希或资产信息；登记不代表已安装、运行或完成安全审计。

## 安装方式与安全注意事项

按官方 README 与发布说明安装，下载前核对仓库所有者、版本和文件来源。涉及浏览器页面、系统权限、启动盘写入或 MCP 数据访问时，先确认目标范围和授权；不要将 API Key、Cookie、个人资料或敏感页面内容交给不可信 Agent。

## 相关项目及官方来源

- OSH-000006
- OSH-000007

- [官方仓库](https://github.com/vercel-labs/agent-browser)
- [官方发布](https://github.com/vercel-labs/agent-browser/releases/tag/v0.45.1)

## 使用记录与版本变更

- 2026-12-18T12:00:00+08:00：首次登记；已核对官方仓库 README、许可证信息（如仓库提供）及发布版本。尚未进行本机安装、实机运行或独立安全审计。
