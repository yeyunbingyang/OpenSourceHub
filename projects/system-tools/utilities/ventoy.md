# Ventoy

- 编号：OSH-000010
- 登记时间：2026-12-18T12:00:00+08:00
- 一级分类 / 二级分类：系统与实用软件 / utilities
- 资源类型：开源项目、桌面软件
- 平台：Windows、Linux
- 标签：启动盘、ISO、多系统启动、USB、UEFI、MBR、GPT
- 协议：GPL-3.0
- 版本：v1.1.19
- 状态：待测试

## 项目介绍

开源多系统启动 USB 制作工具。安装 Ventoy 后可直接将多个 ISO、WIM、IMG、VHD(x) 或 EFI 镜像复制到 U 盘，通过启动菜单选择镜像，无需每次重新格式化。

## 使用场景

- 制作包含多个系统镜像的维护启动 U 盘
- 在同一介质中管理 Windows、Linux 和 WinPE 镜像
- 维护电脑、安装操作系统和运行诊断环境

## 核心能力与技术原理

- 一个 U 盘存放多个启动镜像
- 支持 ISO、WIM、IMG、VHD(x)、EFI
- 支持 MBR 与 GPT
- 支持多种 BIOS/UEFI 架构

## 运行环境与优势限制

- 需要可写入的 USB 存储设备，安装过程会修改目标盘分区结构
- 写入前务必备份 U 盘数据并确认目标磁盘
- 具体系统镜像兼容性参考官方已测试列表

## 官方仓库、网站及软件下载

- [官方源码与项目说明](https://github.com/ventoy/Ventoy)
- [官方网站/文档](https://www.ventoy.net/)
- [登记版本发布](https://github.com/ventoy/Ventoy/releases/tag/v1.1.19)
- [最新发布入口](https://github.com/ventoy/Ventoy/releases/latest)

本档案仅登记官方源码、版本和项目能力，不在本仓库转载第三方安装包。未登记未经核实的直链、哈希或资产信息；登记不代表已安装、运行或完成安全审计。

## 安装方式与安全注意事项

按官方 README 与发布说明安装，下载前核对仓库所有者、版本和文件来源。涉及浏览器页面、系统权限、启动盘写入或 MCP 数据访问时，先确认目标范围和授权；不要将 API Key、Cookie、个人资料或敏感页面内容交给不可信 Agent。

## 相关项目及官方来源

- OSH-000008
- OSH-000009

- [官方仓库](https://github.com/ventoy/Ventoy)
- [官方发布](https://github.com/ventoy/Ventoy/releases/tag/v1.1.19)

## 使用记录与版本变更

- 2026-12-18T12:00:00+08:00：首次登记；已核对官方仓库 README、许可证信息（如仓库提供）及发布版本。尚未进行本机安装、实机运行或独立安全审计。
