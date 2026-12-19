# Microsandbox

- 编号：OSH-000058
- 登记时间：2026-12-19T19:47:00+08:00
- 一级分类 / 二级分类：system-tools / utilities
- 资源类型：开源项目、CLI 工具、框架/库
- 平台：Windows、macOS、Linux
- 标签：utilities、agents、docker、golang、linux、local、macos
- 协议：Apache-2.0
- 版本：v0.8.7
- 状态：待测试

## 项目介绍

在本地微型虚拟机中隔离运行任务，支持使用 OCI 镜像及快照保存环境。

## 使用场景

- 隔离本地持续集成任务
- 在与主机分离的环境中验证插件或脚本

## 核心能力与技术原理

使用硬件虚拟化提供隔离，通过 CLI 或 SDK 管理微虚拟机。不同平台的虚拟化要求和发布架构需按上游文档检查。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v0.8.7（2026-12-19）。

- [官方仓库](https://github.com/superradcompany/microsandbox)
- [官方 README](https://github.com/superradcompany/microsandbox/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/superradcompany/microsandbox/main/LICENSE)
- [核对时的最新正式发布](https://github.com/superradcompany/microsandbox/releases/tag/v0.8.7)
- [最新发布入口](https://github.com/superradcompany/microsandbox/releases/latest)
- [microsandbox-windows-x86_64.zip](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-windows-x86_64.zip)
- [microsandbox-windows-aarch64.zip](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-windows-aarch64.zip)
- [microsandbox-darwin-aarch64.tar.gz](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-darwin-aarch64.tar.gz)
- [microsandbox-linux-x86_64.tar.gz](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-linux-x86_64.tar.gz)
- [microsandbox-linux-aarch64.tar.gz](https://github.com/superradcompany/microsandbox/releases/download/v0.8.7/microsandbox-linux-aarch64.tar.gz)

## 安装方式与安全注意事项

使用官方 CLI 安装文档或对应系统与架构的 Release 压缩包。

限制虚拟机的网络和主机目录访问。使用隔离环境时仍需审查镜像、挂载和插件权限。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-19。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-da430b1f53e3。
