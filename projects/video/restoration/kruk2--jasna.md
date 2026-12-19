# Jasna

- 编号：OSH-000113
- 登记时间：2026-12-19T19:51:36+08:00
- 一级分类 / 二级分类：video / restoration
- 资源类型：开源项目、CLI 工具
- 平台：Windows、Linux
- 标签：restoration
- 协议：AGPL-3.0（代码）
- 版本：v0.13.1
- 状态：待测试

## 项目介绍

利用 GPU 进行视频修复的工具，提供基于 BasicVSR++ 的恢复路径，其他功能按上游条件提供。

## 使用场景

- 在有权处理的受损素材上比较视频恢复效果
- 评估连续帧处理造成的细节和伪影

## 核心能力与技术原理

基于 GPU 和模型处理视频时序信息。恢复结果属于模型估计，无法保证与原画面一致。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v0.13.1。 本次未登记独立安装包。

- [官方仓库](https://github.com/Kruk2/jasna)
- [官方 README](https://github.com/Kruk2/jasna/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/Kruk2/jasna/main/LICENSE)
- [核对时的最新正式发布](https://github.com/Kruk2/jasna/releases/tag/v0.13.1)
- [最新发布入口](https://github.com/Kruk2/jasna/releases/latest)

## 安装方式与安全注意事项

从官方 Release 选择系统和显卡支持的构建，按上游要求核对 GPU、驱动和文件系统。

仅处理有授权的素材，不用于恢复有意保护的个人隐私信息。核对各模型和附加功能的使用条件。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-12-18。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-1b3902e23087。
