# OmniRoute

- 编号：OSH-000124
- 登记时间：2026-12-19T19:54:14+08:00
- 一级分类 / 二级分类：ai-agents / workflows
- 资源类型：开源项目、Web 应用
- 平台：macOS、Linux、自托管
- 标签：workflows、a2a、ai-agents、ai-gateway、anthropic、claude、claude-code
- 协议：MIT
- 版本：v3.8.55
- 状态：待测试

## 项目介绍

统一连接多个授权 AI 提供方的模型路由器，可配置兼容接口和回退逻辑。

## 使用场景

- 在有授权的接口间管理模型选择
- 审查任务调用的服务来源和失败回退

## 核心能力与技术原理

将上游接口接入统一 API，通过配置控制请求路由与执行策略。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v3.8.55。

- [官方仓库](https://github.com/cheaper-inference/OmniRoute)
- [官方 README](https://github.com/cheaper-inference/OmniRoute/tree/release/v3.8.56#readme)
- [许可文件](https://raw.githubusercontent.com/cheaper-inference/OmniRoute/release/v3.8.56/LICENSE)
- [核对时的最新正式发布](https://github.com/cheaper-inference/OmniRoute/releases/tag/v3.8.55)
- [最新发布入口](https://github.com/cheaper-inference/OmniRoute/releases/latest)
- [OmniRoute-3.8.55-arm64.dmg](https://github.com/cheaper-inference/OmniRoute/releases/download/v3.8.55/OmniRoute-3.8.55-arm64.dmg)
- [OmniRoute-3.8.55-arm64.AppImage](https://github.com/cheaper-inference/OmniRoute/releases/download/v3.8.55/OmniRoute-3.8.55-arm64.AppImage)

## 安装方式与安全注意事项

按官方说明部署服务，或选用发布页桌面构建。

各上游凭据和使用范围单独授权。限制中转站网络访问和日志中的敏感数据。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-19。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-67bed84ea570。
