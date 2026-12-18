# Pixel Game Craft｜像素游戏资产与交互世界制作专题

- 编号：OSH-000045
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：知识与资源 / tutorials
- 资源类型：知识资源
- 平台：Windows、Web
- 标签：像素游戏、像素艺术、HD-2D、Sprite Sheet、等距地图、2.5D、Three.js、Godot、Agent Workflow
- 协议：文档内容 MIT；各上游项目按各自 LICENSE
- 版本：专题方案 v1
- 状态：待测试

## 项目介绍

Pixel Game Craft 是 OpenSourceHub 内部的像素游戏制作专题，不是一个独立游戏引擎或新的上游代码仓库。它将角色、场景、动态环境和运行引擎组织为一条可理解、可组合的生产流水线，帮助从单张像素素材走向可交互的 2D / 2.5D 世界。

专题采用“上游项目独立维护、OpenSourceHub 统一索引”的方式：不复制上游源码，不把第三方仓库改造成一个混合工程，而是通过资源档案、技术关系、安装入口和验证记录建立导航。

## 使用场景

- 为像素 RPG / HD-2D 项目选择角色生成、地图制作和运行引擎。
- 将 AI 生成角色转成可复用的多方向 Sprite Sheet。
- 将 3D 灰模或 2D 布局转化为等距像素地图。
- 为静态场景增加动态水面、行走区域、高度与深度遮挡。
- 对比 Three.js 浏览器运行路线与 Godot 完整游戏引擎路线。

## 核心能力与技术原理

### 1. 角色资产生产

[nb3-pixel-character-craft（OSH-000040）](nb3-pixel-character-craft.md) 负责角色设计与动作资产，覆盖 iso8、topdown4、side2、quad_iso8 等模式。输出以逐帧 PNG / Sprite Sheet 为主，可进入 Godot 等运行时。

### 2. 等距场景生产

[nb3-pixel-scene-craft（OSH-000041）](nb3-pixel-scene-craft.md) 负责地图与建筑场景制作，提供 3D 灰模转像素、纯 2D 重绘和局部无损修补流程。输出地图主图、分块和 QA 结果。

### 3. 动态环境与 2.5D 数据

[pixel-water-and-25d-layers（OSH-000042）](pixel-water-and-25d-layers.md) 将场景组织为 base_clean、water、walk、depth 四类数据图层，使水面 Shader、可行走区域、高度和角色遮挡能够由运行时读取。

### 4. 运行与渲染引擎

- [Three.js（OSH-000043）](../../graphics-3d/threejs/threejs.md)：适合浏览器端实时 3D、交互式世界、灰模搭建与 Web Shader 展示。
- [Godot（OSH-000044）](../engines/godot.md)：适合完整游戏逻辑、2D / 2.5D 场景、碰撞、动画、UI 与多平台导出。

### 5. 既有像素 Agent Skill

[Pixelcore（OSH-000027）](../../../ai-agents/skills-mcp/pixelcore.md) 仍作为通用像素艺术 Agent Skill 入口保留。它与三个专用制作项目互补，不重复登记或替代它们。

## 官方仓库、网站及软件下载

- 角色制作：https://github.com/cayden970207/nb3-pixel-character-craft
- 场景制作：https://github.com/cayden970207/nb3-pixel-scene-craft
- 水面与 2.5D：https://github.com/cayden970207/pixel-water-and-25d-layers
- Three.js：https://github.com/mrdoob/three.js
- Godot：https://github.com/godotengine/godot
- Pixelcore：https://github.com/xikhar/pixelcore

## 安装方式与安全注意事项

不要把五个项目理解为一个需要一次性全部安装的套件。建议按实际目标选择：

- 只做角色：先安装 Character Craft，再使用其本地提取与预览工具。
- 只做地图：先安装 Scene Craft，从 640×360 小样板开始。
- 要做动态等距环境：再接入 Pixel Water & 2.5D Layers。
- 做浏览器交互展示：选择 Three.js。
- 做完整游戏：选择 Godot。

三个 NB3 项目在图像生成环节依赖 Nano Banana 3 或相应的外部图像生成能力；本地脚本负责白模、提取、拼接和 QA 的具体部分。不能将整条流水线误称为完全离线生成。

## 使用记录与版本变更

- 2026-12-19：建立专题总览，关联五个正式资源与既有 Pixelcore。所有项目均为待测试状态。

## 软件展示

专题展示素材应优先引用各上游仓库的官方 README 和 samples；OpenSourceHub 不复制未经单独授权的第三方素材。

## 运行环境与优势限制

- 角色和场景的 Python 后处理可在普通 Windows 开发环境中运行，具体依赖按各项目说明安装。
- Nano Banana 3 图像生成依赖可用的外部模型或网页端服务。
- Three.js 的 WebGL / WebGPU 表现依赖浏览器和驱动。
- Godot 的实际性能取决于场景复杂度、渲染器与目标平台。
- RTX 4060 Laptop 8GB、32GB RAM 尚未对这套组合完成统一实测；专题不会将上游演示指标当作本机测试结论。

## 相关项目及官方来源

- [OSH-000040 角色制作](nb3-pixel-character-craft.md)
- [OSH-000041 场景制作](nb3-pixel-scene-craft.md)
- [OSH-000042 动态环境](pixel-water-and-25d-layers.md)
- [OSH-000043 Three.js](../../graphics-3d/threejs/threejs.md)
- [OSH-000044 Godot](../engines/godot.md)
- [OSH-000027 Pixelcore](../../../ai-agents/skills-mcp/pixelcore.md)
