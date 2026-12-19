# Open Code Review

- 编号：OSH-000107
- 登记时间：2026-12-19T19:51:36+08:00
- 一级分类 / 二级分类：developer-tools / testing
- 资源类型：开源项目、CLI 工具
- 平台：Windows、macOS、Linux
- 标签：testing、agent、agent-skills、code-review、code-review-assistant、harness、repository-level-context
- 协议：Apache-2.0
- 版本：v1.14.15
- 状态：待测试

## 项目介绍

将代码审查任务接入本地工作流的 CLI，用于检查改动并产出可复核的审查反馈。

## 使用场景

- 检查提交前的代码改动并整理发现
- 为流水线生成开发者可审阅的反馈

## 核心能力与技术原理

上游按平台提供 CLI。审查结果需人工对照实际代码和测试复核。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v1.14.15。

- [官方仓库](https://github.com/alibaba/open-code-review)
- [官方 README](https://github.com/alibaba/open-code-review/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/alibaba/open-code-review/main/LICENSE)
- [核对时的最新正式发布](https://github.com/alibaba/open-code-review/releases/tag/v1.14.15)
- [最新发布入口](https://github.com/alibaba/open-code-review/releases/latest)
- [opencodereview-windows-amd64.exe](https://github.com/alibaba/open-code-review/releases/download/v1.14.15/opencodereview-windows-amd64.exe)
- [opencodereview-windows-arm64.exe](https://github.com/alibaba/open-code-review/releases/download/v1.14.15/opencodereview-windows-arm64.exe)

## 安装方式与安全注意事项

官方 Release 提供 Windows 可执行程序与其他平台资产，选用对应架构。

接入模型前确认内部代码的发送范围，禁止将密钥、私密配置和未授权代码用于外部检查。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-18。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-c8f5678810f1。
