# nb3-pixel-scene-craft｜等距像素地图与场景制作

- 编号：OSH-000038
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：游戏开发 / pixel-art
- 资源类型：开源项目、插件、CLI 工具
- 平台：Windows、macOS、Linux
- 标签：像素艺术、等距地图、场景生成、3D 灰模、Domino Tiles、地图拼接、完整性审计、Agent Skill
- 协议：MIT（脚本、提示词与文档）；CC0 1.0（samples，按上游 LICENSE 目录范围）
- 版本：V6.2
- 状态：待测试

## 项目介绍

[nb3-pixel-scene-craft](https://github.com/cayden970207/nb3-pixel-scene-craft) 是面向等距像素游戏场景的 Agent Skill 与 Python 工具链，可将 3D 正交灰模或 2D 布局转化为高精度等距像素场景，并对拼接、偏移、色彩漂移和地图完整性进行检查。

上游 V6.2 强调从小尺寸样板场景开始验证，再逐步扩展到多区域地图；提供 3D 灰模转像素、纯 2D 世界观重绘和局部无损修补三种模式。

## 使用场景

- 从 Three.js、Blender 或其他 3D 工具导出的正交灰模制作等距像素地图。
- 将已有 2D 等距地图重绘为新的美术世界观。
- 制作街道、村落、庭院、建筑与多区域连接地图。
- 对地图瓦片接缝、像素偏移、色彩漂移和缺失道具执行自动审计。
- 为角色、树木和场景道具预留 2.5D 合成锚点。

## 核心能力与技术原理

- **Mode A：3D Greybox → Pixel Art**：先进行结构审计，再用小样板锁定风格，分块生成并拼接。
- **Mode B：Pure-2D Reskin**：不依赖 3D 建模，基于 2D 布局进行等距世界观重绘。
- **Mode C：局部无损修补**：针对冻结的主地图执行 1:1 局部微调，避免重新生成整张地图。
- **Domino 拼接工具链**：包含分块引导、提交、DP restitch、缝隙桥接与多区块并行处理。
- **全图质量审计**：检查接缝、色彩漂移、残留物和地图完整性，并可对最终主图进行只读锁定。
- **Three.js 模板**：上游仓库包含 Three.js 场景模板，便于把灰模构建与像素化制作衔接起来。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/cayden970207/nb3-pixel-scene-craft
- 上游说明与安装：README、SKILL.md。
- 安装为 Agent Skill：`npx skills add cayden970207/nb3-pixel-scene-craft`
- Python 工具链依赖以当前上游 README 为准；V6.2 主流程采用 Pillow、NumPy、SciPy 等 Python 库。

## 安装方式与安全注意事项

建议先以 640×360 的小场景验证风格、像素线宽和拼接流程，再扩大分辨率。执行批量生成前，应先审核 3D 灰模结构和 C0 风格样板；不要跳过上游要求的 Pilot Gate 与完整性审计。

场景主图、地图分块和中间产物应写入用户项目工作目录，不应写入 Skill 安装目录。上游声称的像素偏移、色彩阈值和耗时属于项目设计指标，本站未独立复测。

## 使用记录与版本变更

- 2026-12-19：首次收录；依据上游 README V6.2、SKILL.md 与 LICENSE 登记。尚未完成本站 Windows 实机测试。

## 软件展示

上游 README 提供 3D 灰模转像素街景、分块拼接与地图对比示例；查看上游仓库获取原始动图和图片。

## 运行环境与优势限制

- V6.2 主流程以 Python 图像处理为主，不要求 CUDA。
- 若灰模由 Blender 或 Three.js 生成，3D 建模与渲染成本取决于对应工具和场景规模。
- 大地图分块数量、图像分辨率和并行度会影响内存与处理时间。
- Windows、RTX 4060 8GB 环境尚未在本站实测；不能将上游展示数据当作本机基准。

## 相关项目及官方来源

- 角色制作：[OSH-000037 nb3-pixel-character-craft](nb3-pixel-character-craft.md)
- 水面与 2.5D：[OSH-000039 pixel-water-and-25d-layers](pixel-water-and-25d-layers.md)
- Three.js 灰模与渲染：[OSH-000040 Three.js](../../../../graphics-3d/threejs/threejs.md)
- Godot 运行目标：[OSH-000041 Godot](../../engines/godot.md)
- 专题总览：[OSH-000042 Pixel Game Craft](pixel-game-craft-ecosystem.md)
- 上游许可证：https://github.com/cayden970207/nb3-pixel-scene-craft/blob/main/LICENSE
