# Zstandard

- 编号：OSH-000064
- 登记时间：2026-12-19T19:47:00+08:00
- 一级分类 / 二级分类：system-tools / file-management
- 资源类型：开源项目、CLI 工具、框架/库
- 平台：Windows、macOS、Linux
- 标签：file-management
- 协议：BSD-3-Clause OR GPL-2.0-only
- 版本：v1.6.0
- 状态：待测试

## 项目介绍

无损压缩工具和 C 参考库，支持创建与解压 Zstandard 格式，并提供可选压缩级别。

## 使用场景

- 压缩日志归档以降低存储用量
- 为命令行数据管道选择合适的压缩级别

## 核心能力与技术原理

格式由 RFC 8878 描述，参考实现包含 C 压缩库和命令行工具，使用 Huff0 和 FSE 等熵编码实现。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v1.6.0（2026-11-23）。

- [官方仓库](https://github.com/meta/zstd)
- [官方 README](https://github.com/meta/zstd/tree/dev#readme)
- [BSD 许可文件](https://raw.githubusercontent.com/meta/zstd/dev/LICENSE)
- [GPL v2 许可文件](https://raw.githubusercontent.com/meta/zstd/dev/COPYING)
- [核对时的最新正式发布](https://github.com/meta/zstd/releases/tag/v1.6.0)
- [最新发布入口](https://github.com/meta/zstd/releases/latest)
- [zstd-v1.6.0-win64.zip](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-v1.6.0-win64.zip)
- [zstd-v1.6.0-win-arm64.zip](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-v1.6.0-win-arm64.zip)
- [zstd-v1.6.0-win32.zip](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-v1.6.0-win32.zip)
- [zstd-1.6.0.tar.gz](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-1.6.0.tar.gz)
- [zstd-1.6.0.tar.gz.sha256](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-1.6.0.tar.gz.sha256)
- [zstd-1.6.0.tar.gz.sig](https://github.com/meta/zstd/releases/download/v1.6.0/zstd-1.6.0.tar.gz.sig)

## 安装方式与安全注意事项

Windows 可使用上游压缩包。Linux 和 macOS 可从官方源码构建，按上游构建说明选择工具链。

优先核验官方校验材料。解压不可信文件时限制输出大小和目标目录。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-19。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-7bb17af1f67f。
