# Video-to-3D-Mocap Studio

- 编号：OSH-000074
- 登记时间：2026-12-19T19:49:27+08:00
- 一级分类 / 二级分类：graphics-3d / animation
- 资源类型：开源项目、CLI 工具
- 平台：macOS（文档提及）
- 标签：animation、3d-pose-estimation、blender、bvh、computer-vision、fbx
- 协议：MIT（项目代码）
- 版本：未知
- 状态：待测试

## 项目介绍

从单人或多人视频估算三维骨骼运动并导出动作数据，支持与常见三维制作工具衔接。

## 使用场景

- 从授权视频提取动画参考
- 将动作数据导入三维工具并进行人工清理

## 核心能力与技术原理

结合姿态估计、跨帧跟踪、骨骼解算和时序处理，支持 BVH 等动画输出，部分格式需要 Blender。

## 官方仓库、网站及软件下载

查询时未确认 GitHub 正式发布。 本次未登记独立安装包。

- [官方仓库](https://github.com/cg960/video-to-3d-mocap)
- [官方 README](https://github.com/cg960/video-to-3d-mocap/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/cg960/video-to-3d-mocap/main/LICENSE)

## 安装方式与安全注意事项

根据 README 为 Python 源码配置依赖及模型，按需要设置 Blender。其他操作系统的完整兼容范围暂未核实。

检查视频中人物的授权、模型权重许可以及模型下载脚本。生成动作需要人工复核。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-11-04。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-ec621e09d5cd。
