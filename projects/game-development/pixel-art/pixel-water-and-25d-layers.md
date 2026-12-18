# pixel-water-and-25d-layers｜像素水面与 2.5D 可玩场景图层

- 编号：OSH-000039
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：游戏开发 / pixel-art
- 资源类型：开源项目、插件、框架/库
- 平台：Windows、macOS、Linux、Web
- 标签：像素水面、2.5D、Godot 4、Canvas2D、Shader、SDF 碰撞、深度遮挡、等距地图
- 协议：MIT（Shader、模板、脚本与文档）；CC0 1.0（samples，按上游 LICENSE 目录范围）
- 版本：main（上游 README 未标注固定发行版本）
- 状态：待测试

## 项目介绍

[pixel-water-and-25d-layers](https://github.com/cayden970207/pixel-water-and-25d-layers) 将静态等距像素地图转换为具有动态水面、角色移动、坡度信息和前后遮挡的可玩场景。它提供 Godot 4 Shader 与脚本模板，也提供 Web Canvas2D 场景实现方向。

项目核心不是单纯的水面动画，而是通过分离的地图数据层，将视觉底图、水体类型、可行走区域、高度和遮挡关系交给运行时处理。

## 使用场景

- 为像素 RPG 的海浪、瀑布、溪流、急流和镜湖添加分帧水面动画。
- 从静态地图生成角色可行走区域与坡度/高度信息。
- 让角色在树冠、屋檐、墙体等前后层之间正确遮挡。
- 构建等距 2.5D 场景，并在 Godot 4 或 Web Canvas2D 中运行。
- 对水面动画、碰撞连通性和深度遮挡进行离线 QA。

## 核心能力与技术原理

- **四层数据契约**：base_clean、water、walk、depth 四类图层分别保存底图、水体类型与岸线信息、可行走距离场/高度/脚步材质、遮挡掩码与深度。
- **像素水面 Shader**：通过离散帧率、Bayer 抖动等方式表现海浪、瀑布、溪流、镜湖与湿沙。
- **SDF Walkability**：使用连续有符号距离场表示可行走区域，支持平滑墙面滑动和门口转角辅助。
- **Depth Occlusion**：基于角色脚底深度与遮挡图层实现像素级前后关系，并支持树冠/屋檐的 X-Ray 显示逻辑。
- **离线质量检查**：提供水面 QA 帧条、行走区域连通性、高度断层与遮挡检查脚本。
- **双路线场景数据**：上游说明包含 Blender BVHTree 3D Raycast 路线和纯 2D 图像后备路线。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/cayden970207/pixel-water-and-25d-layers
- 上游说明与安装：README、SKILL.md。
- 安装为 Agent Skill：`npx skills add cayden970207/pixel-water-and-25d-layers`
- Godot 4 Shader、脚本模板与 Python QA 工具均位于上游仓库。

## 安装方式与安全注意事项

按照上游 README 安装 Python 3、ImageMagick 及对应依赖；具体脚本可能有不同依赖要求，应以目标命令的说明为准。Godot 运行时需要将提供的 Shader 与脚本模板接入场景节点，并正确绑定四层 PNG 数据。

项目的四层图像是有约定的机器可读数据，不应只当作普通贴图编辑；修改通道含义、尺寸或缩放过滤方式可能破坏碰撞与遮挡。像素场景通常应使用 nearest / 整数倍缩放，避免插值模糊。

## 使用记录与版本变更

- 2026-12-19：首次收录；依据上游 README、SKILL.md 与 LICENSE 登记。上游 README 未标注固定发行版本，按主分支滚动更新记录。尚未完成本站实机测试。

## 软件展示

上游 README 提供瀑布、海浪动图及四层图像拆解示例；查看上游仓库获取原始演示素材。

## 运行环境与优势限制

- Python QA 与图层生成属于本地处理流程；Godot Shader 在引擎运行时执行。
- Web Canvas2D 是另一种运行路径，不能与 Godot Shader 的性能表现直接等同。
- 图层分辨率、动画帧数和场景尺寸会影响运行时开销。
- 上游示例中的 7/9 FPS 是其像素动画节奏设计，不是显卡性能测试结果。
- Windows、RTX 4060 8GB 环境尚未在本站实测。

## 相关项目及官方来源

- 角色制作：[OSH-000037 nb3-pixel-character-craft](nb3-pixel-character-craft.md)
- 场景制作：[OSH-000038 nb3-pixel-scene-craft](nb3-pixel-scene-craft.md)
- Godot 运行目标：[OSH-000041 Godot](../../engines/godot.md)
- Three.js / Web 3D：[OSH-000040 Three.js](../../../../graphics-3d/threejs/threejs.md)
- 专题总览：[OSH-000042 Pixel Game Craft](pixel-game-craft-ecosystem.md)
- 上游许可证：https://github.com/cayden970207/pixel-water-and-25d-layers/blob/main/LICENSE
