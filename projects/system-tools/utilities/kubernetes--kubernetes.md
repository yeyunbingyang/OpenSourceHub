# Kubernetes

- 编号：OSH-000176
- 登记时间：2026-12-19T19:57:25+08:00
- 一级分类 / 二级分类：system-tools / utilities
- 资源类型：开源项目、CLI 工具
- 平台：Linux（集群）、Windows（受支持节点）
- 标签：utilities、cncf、containers、go、kubernetes
- 协议：Apache-2.0
- 版本：v1.38.0
- 状态：待测试

## 项目介绍

跨主机编排容器化应用的系统，管理副本、部署和服务运行状态。

## 使用场景

- 用隔离集群复核容器发布流程
- 验证应用副本和服务网络的行为

## 核心能力与技术原理

由控制平面与节点协作管理声明式资源，客户端工具和组件版本需对应。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v1.38.0。 本次未登记独立安装包。

- [官方仓库](https://github.com/kubernetes/kubernetes)
- [官方 README](https://github.com/kubernetes/kubernetes/tree/master#readme)
- [许可文件](https://raw.githubusercontent.com/kubernetes/kubernetes/master/LICENSE)
- [核对时的最新正式发布](https://github.com/kubernetes/kubernetes/releases/tag/v1.38.0)
- [最新发布入口](https://github.com/kubernetes/kubernetes/releases/latest)

## 安装方式与安全注意事项

按官方安装文档选择集群部署方式与客户端版本，平台角色要求分别核对。

限制集群账户权限，不把管理端口暴露给无关网络；测试集群应与生产隔离。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-19。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-ad2a39cb3d2a。
