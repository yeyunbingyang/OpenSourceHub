# Archify

- 编号：OSH-000062
- 登记时间：2026-12-19T19:47:00+08:00
- 一级分类 / 二级分类：ai-agents / skills-mcp
- 资源类型：开源项目、插件
- 平台：依宿主
- 标签：skills-mcp、agent-skills、ai-agents、architecture-diagram、claude-code、claude-skills、code-analysis
- 协议：Apache-2.0
- 版本：v3.4.0
- 状态：待测试

## 项目介绍

让编码智能体生成可交互的架构图和说明页，也可从仓库读取结构以辅助解释代码。

## 使用场景

- 把既有仓库的服务调用关系整理成架构图
- 对照源码检查变更影响并生成可共享说明

## 核心能力与技术原理

以智能体技能提供架构图、解释页和交互输出工作流。仓库模式可以让智能体把说明追溯到源码，仍需人工核对。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v3.4.0（2026-12-18）。

- [官方仓库](https://github.com/tt-a1i/archify)
- [官方 README](https://github.com/tt-a1i/archify/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/tt-a1i/archify/main/LICENSE)
- [核对时的最新正式发布](https://github.com/tt-a1i/archify/releases/tag/v3.4.0)
- [最新发布入口](https://github.com/tt-a1i/archify/releases/latest)
- [archify.zip](https://github.com/tt-a1i/archify/releases/download/v3.4.0/archify.zip)

## 安装方式与安全注意事项

按官方文档选择对应宿主的安装方式，或使用官方 Release 中的技能压缩包。宿主与 Node.js 等运行要求以对应入口为准。

限制技能读取的仓库范围。分享生成物前检查路径、代码片段、环境信息与可能泄露的内部拓扑。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-19。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-c29003d458e0。
