# Go

- 编号：OSH-000178
- 登记时间：2026-12-19T19:57:25+08:00
- 一级分类 / 二级分类：developer-tools / cli
- 资源类型：开源项目、CLI 工具
- 平台：Windows、macOS、Linux
- 标签：cli、go、golang、language、programming-language
- 协议：BSD-3-Clause
- 版本：go1.27.5
- 状态：待测试

## 项目介绍

Go 语言编译器、标准库和工具链的源码仓库。

## 使用场景

- 为项目安装固定 Go 工具链
- 在隔离环境编译、测试和审查 Go 模块

## 核心能力与技术原理

编译、模块管理、格式化及测试工具协作，稳定构建从官网独立发布。

## 官方仓库、网站及软件下载

GitHub 未提供该工具链的正式发布入口。官网当前稳定版为 go1.27.5，以下校验值来自官网。

- [官方仓库](https://github.com/golang/go)
- [官方 README](https://github.com/golang/go/tree/master#readme)
- [许可文件](https://raw.githubusercontent.com/golang/go/master/LICENSE)

- [官方稳定发行渠道](https://go.dev/dl/)
- [go1.27.5.windows-amd64.msi](https://go.dev/dl/go1.27.5.windows-amd64.msi)，官方 SHA256：`aa4ca18ae9a33bf7b2ef598cd761df627b8b20f1eca38b9e45ea57e65fd3d164`
- [go1.27.5.darwin-arm64.pkg](https://go.dev/dl/go1.27.5.darwin-arm64.pkg)，官方 SHA256：`43fef1a7f943c66f787a6faa68e63214c8b7005fe68545fc98316150dd1dc2f8`
- [go1.27.5.linux-amd64.tar.gz](https://go.dev/dl/go1.27.5.linux-amd64.tar.gz)，官方 SHA256：`174b28eaedab04ef98bf14ee72d24122d14f66fcde618c76028b61d9f88fff91`

## 安装方式与安全注意事项

从 go.dev 的官方发布列表选择平台及 CPU 架构；源码构建按独立指南。

核对工具链的 SHA256 及依赖模块来源。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-18。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-8fe554da9df9。
