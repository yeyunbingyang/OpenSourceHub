# Obscura

- 编号：OSH-000004
- 登记时间：2026-12-18T11:45:42+08:00
- 一级分类 / 二级分类：自动化与数据 / scraping
- 资源类型：开源项目、CLI 工具
- 平台：Windows、macOS、Linux
- 标签：无头浏览器、网页自动化、网页采集、Rust、V8、CDP、Playwright、Puppeteer、MCP
- 协议：Apache-2.0
- 版本：v0.2.9
- 状态：待测试

## 项目介绍

采用 Rust 编写的独立无头浏览器引擎，使用 V8 执行 JavaScript，提供 CDP 接口与 Playwright、Puppeteer 自动化兼容能力，支持网页内容提取、截图及 PDF 导出；无需启动 Chromium 浏览器进程。

## 使用场景

- 在获授权网页上进行自动化测试与内容提取
- 为 AI 智能体提供网页读取与操作能力
- 生成网页截图和 PDF 文档
- 研究轻量浏览器引擎及 CDP 自动化兼容性

## 核心能力与技术原理

- Rust 独立引擎与 V8 JavaScript 执行
- CDP 接口及 Playwright、Puppeteer 接入
- 原生渲染、截图与 PDF 导出
- 标准包包含 obscura 与 obscura-worker

## 运行环境与优势限制

- Windows x86_64，仅 64 位；保留随包运行时 DLL
- Linux x86_64 / aarch64；macOS Intel / Apple Silicon
- 标准发行包无需 Chrome 或 Node.js；浏览器功能覆盖与兼容性因构建而异

## 官方仓库、网站及软件下载

- [官方源码](https://github.com/h4ckf0r0day/obscura)
- [官方网站](https://obscura.sh)
- [固定版本发布](https://github.com/h4ckf0r0day/obscura/releases/tag/v0.2.9)（2026-12-10T13:15:33Z）
- [最新发布入口](https://github.com/h4ckf0r0day/obscura/releases/latest)

以下大小与 SHA256 来自官方 GitHub Release 资产元数据，未下载文件进行本地校验。

| 平台 / 架构 | 文件 | 类型 | 大小（字节） | SHA256 |
| --- | --- | --- | ---: | --- |
| Windows / x64 | [obscura-x86_64-windows.zip](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-x86_64-windows.zip) | 免安装/解压版 | 72908826 | `3f0b770e5eee4aa2f3de8c0fff871cab47f5ec3c315312f7659b420acc9554e9` |
| Linux / x64 | [obscura-x86_64-linux.tar.gz](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-x86_64-linux.tar.gz) | 压缩包 | 72493499 | `c96b3997f6a9993b113d3f680d4c0799583dace51bc6329803b34d9ec9c71b25` |
| Linux / ARM64 | [obscura-aarch64-linux.tar.gz](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-aarch64-linux.tar.gz) | 压缩包 | 70372192 | `ef709abd0ebe8f1c777c8bf6b143420a9469a4982e3426f3eb626adcf029a527` |
| macOS / x64 | [obscura-x86_64-macos.tar.gz](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-x86_64-macos.tar.gz) | 压缩包 | 70265972 | `0d5a69b6a6cdecb3632df354962fe539f51640b8e0b8f79476a9134ceab817ef` |
| macOS / ARM64 | [obscura-aarch64-macos.tar.gz](https://github.com/h4ckf0r0day/obscura/releases/download/v0.2.9/obscura-aarch64-macos.tar.gz) | 压缩包 | 68043151 | `4b3dbc9326c935954c6e7f7f119d5e0919b7e9c8647e713f415b87bd036813ca` |

## 安装方式与安全注意事项

Windows 标准 ZIP 解压到自选目录，将目录加入 PATH，保留两份可执行文件及运行时 DLL；不是传统浏览器安装程序。其他平台按官方安装文档解压。仅针对获授权网页操作，遵守站点条款、访问限制和隐私要求。本次不登记特殊构建或访问限制规避功能。兼容性待实测。

## 软件展示

暂无经核实的独立界面截图；这是命令行无头浏览器，不是日常图形界面浏览器。

## 相关项目及官方来源

[官方文档](https://github.com/h4ckf0r0day/obscura/tree/v0.2.9/docs)；[安装说明](https://github.com/h4ckf0r0day/obscura/blob/v0.2.9/docs/Installation.md)。

- [固定版本 README](https://github.com/h4ckf0r0day/obscura/blob/v0.2.9/README.md)
- [固定版本 LICENSE](https://github.com/h4ckf0r0day/obscura/blob/v0.2.9/LICENSE)

## 使用记录与版本变更

- 2026-12-18T11:45:42+08:00：用户明确授权正式收录；已核对 README、许可证、正式版本及官方资产元数据。尚未安装、运行或安全审计。
