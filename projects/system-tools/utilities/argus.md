# Argus

- 编号：OSH-000003
- 登记时间：2026-12-18T11:45:42+08:00
- 一级分类 / 二级分类：系统与实用软件 / utilities
- 资源类型：开源项目、桌面软件
- 平台：Windows
- 标签：任务管理器、系统监控、进程管理、历史回溯、Rust、GPUI Kit、MCP
- 协议：AGPL-3.0-or-later
- 版本：v0.9.1
- 状态：待测试

## 项目介绍

基于 Rust 和 GPUI Kit 的原生 Windows 任务管理器，提供进程、硬件性能、服务、启动项、连接与文件占用管理，默认保留 30 天资源历史；支持可选的本地只读 MCP 查询。

## 使用场景

- 排查 CPU、内存、磁盘及 GPU 资源占用异常
- 回看电脑卡顿时段的高负载进程
- 定位文件占用与端口所属进程
- 管理启动项和服务，研究本地系统监控及 MCP 集成

## 核心能力与技术原理

- 应用、进程树与列表视图
- 性能曲线与 30 天历史回溯（默认）
- 文件占用、网络连接、服务和启动项
- 可选的本地只读 MCP 接入

## 运行环境与优势限制

- Windows 10 22H2（19045）及以上版本，包含 Windows 11
- x64 或 ARM64；支持 DirectX 11 的图形设备与驱动
- 特权服务、内核传感器及管理员功能需按需授权

## 官方仓库、网站及软件下载

- [官方源码](https://github.com/Ray-lea/Argus)
- [官方网站](https://argustask.com)
- [固定版本发布](https://github.com/Ray-lea/Argus/releases/tag/v0.9.1)（2026-12-17T20:01:33Z）
- [最新发布入口](https://github.com/Ray-lea/Argus/releases/latest)

以下大小与 SHA256 来自官方 GitHub Release 资产元数据，未下载文件进行本地校验。

| 平台 / 架构 | 文件 | 类型 | 大小（字节） | SHA256 |
| --- | --- | --- | ---: | --- |
| Windows / x64 | [Argus_0.9.1_x64-setup.exe](https://github.com/Ray-lea/Argus/releases/download/v0.9.1/Argus_0.9.1_x64-setup.exe) | 安装版 | 15117731 | `8c77e69b1467583408d2921f0a025a4cd51c494456d05f90190c26233b3af918` |
| Windows / x64 | [Argus_0.9.1_x64.exe](https://github.com/Ray-lea/Argus/releases/download/v0.9.1/Argus_0.9.1_x64.exe) | 免安装/解压版 | 60072448 | `5a31d747612d70aaa94b4ea3822defb1ca948f0c1aa236446dc56589cd53d541` |
| Windows / ARM64 | [Argus_0.9.1_arm64-setup.exe](https://github.com/Ray-lea/Argus/releases/download/v0.9.1/Argus_0.9.1_arm64-setup.exe) | 安装版 | 12971257 | `484ab42f009af91e832ea0d91dd8c7fed69af8c88fb832115d1f0fcbe7350423` |
| Windows / ARM64 | [Argus_0.9.1_arm64.exe](https://github.com/Ray-lea/Argus/releases/download/v0.9.1/Argus_0.9.1_arm64.exe) | 免安装/解压版 | 54334976 | `ccbdd00e3eb15de7643af1c1be4555e1bb2d155b7f01a16e1f401d69706cb77d` |

## 安装方式与安全注意事项

按系统架构选择安装版或免安装版。先以普通用户权限运行；仅在确有需求时开启特权服务或内核传感器。避免随意终止系统关键进程、修改服务及启动项。MCP 默认关闭，按需授权本地只读访问。官方性能对比并非本站实测。

## 软件展示

[官方浅色界面截图](https://github.com/Ray-lea/Argus/blob/v0.9.1/docs/images/screenshot-light.png)；[官方深色界面截图](https://github.com/Ray-lea/Argus/blob/v0.9.1/docs/images/screenshot-dark.png)。

## 相关项目及官方来源

[安装与更新](https://github.com/Ray-lea/Argus/blob/v0.9.1/docs/start/install.md)；[官方文档](https://argustask.com/docs/)。

- [固定版本 README](https://github.com/Ray-lea/Argus/blob/v0.9.1/README.md)
- [固定版本 LICENSE](https://github.com/Ray-lea/Argus/blob/v0.9.1/LICENSE)

## 使用记录与版本变更

- 2026-12-18T11:45:42+08:00：用户明确授权正式收录；已核对 README、许可证、正式版本及官方资产元数据。尚未安装、运行或安全审计。
