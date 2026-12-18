# Godot｜开源 2D / 3D 游戏引擎

- 编号：OSH-000041
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：游戏开发 / engines
- 资源类型：开源项目、桌面软件、框架/库
- 平台：Windows、macOS、Linux、Web、Android、iOS
- 标签：Godot 4、GDScript、C#、2D 游戏、3D 游戏、Shader、场景系统、开源引擎
- 协议：MIT
- 版本：master（滚动更新；实际项目应选择官方稳定版）
- 状态：待测试

## 项目介绍

[Godot Engine](https://github.com/godotengine/godot) 是开源的 2D / 3D 游戏引擎，提供场景树、节点系统、脚本、动画、物理、输入、资源导入和多平台导出能力。它适合将像素角色、地图图层与交互逻辑整合为可运行的游戏或交互式世界。

在本专题中，Godot 是偏向完整游戏运行时的选择，尤其适合使用 TileMap、Sprite2D、AnimationPlayer、Shader、碰撞与导航等功能组织 2D / 2.5D 项目。

## 使用场景

- 将角色 Sprite Sheet 导入为 SpriteFrames / AnimatedSprite2D 动画。
- 使用 TileMapLayer、场景节点与碰撞体组织像素地图。
- 接入 pixel-water-and-25d-layers 的水面 Shader、walk/depth 图层与角色遮挡模板。
- 构建 NPC、玩家控制、交互、任务、存档与关卡系统。
- 将项目导出为 Windows、macOS、Linux、移动端或 Web（具体支持以目标版本和导出模板为准）。

## 核心能力与技术原理

- **Node / Scene**：以节点树组织对象与可复用场景。
- **GDScript / C#**：提供游戏逻辑脚本能力。
- **2D 渲染与动画**：Sprite2D、AnimatedSprite2D、AnimationPlayer 等用于精灵和动画管理。
- **TileMapLayer 与碰撞**：组织瓦片地图、物理碰撞和场景布局。
- **Shader**：使用 Godot Shader Language 实现水面、遮挡、后处理等效果。
- **导出模板**：通过官方导出模板为不同目标平台打包。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/godotengine/godot
- 官方网站：https://godotengine.org/
- 官方文档：https://docs.godotengine.org/
- 下载页面：https://godotengine.org/download/
- 官方许可证：https://github.com/godotengine/godot/blob/master/LICENSE.txt

## 安装方式与安全注意事项

建议从 Godot 官方下载页获取稳定版编辑器，并按项目目标安装对应导出模板。不要直接把 master 分支构建当作稳定发行版。项目应记录 Godot 主次版本，避免编辑器或导出模板版本不一致。

导入上游 Shader 和 GDScript 模板时，应先在独立测试场景中验证节点路径、纹理通道、过滤模式和输入映射，再合并到正式工程。

## 使用记录与版本变更

- 2026-12-19：首次收录；依据官方仓库、文档入口与 MIT LICENSE 登记。此档案按官方稳定版下载入口使用，不绑定未经核实的具体版本号。

## 软件展示

官方文档与演示项目展示 2D / 3D 场景、动画、物理、Shader 和跨平台导出能力。

## 运行环境与优势限制

- 支持 Windows、macOS、Linux 编辑器运行；目标平台导出能力需核对对应稳定版本。
- 2D 像素项目通常对显卡要求较低；3D 场景和复杂 Shader 的性能取决于渲染器、分辨率与场景规模。
- Godot 是完整游戏引擎，但并非像素资产生成工具；角色和场景素材仍需由独立工具生产。

## 相关项目及官方来源

- 角色制作：[OSH-000037 nb3-pixel-character-craft](../pixel-art/nb3-pixel-character-craft.md)
- 场景制作：[OSH-000038 nb3-pixel-scene-craft](../pixel-art/nb3-pixel-scene-craft.md)
- 水面与 2.5D：[OSH-000039 pixel-water-and-25d-layers](../pixel-art/pixel-water-and-25d-layers.md)
- 专题总览：[OSH-000042 Pixel Game Craft](../pixel-art/pixel-game-craft-ecosystem.md)
- 上游许可证：https://github.com/godotengine/godot/blob/master/LICENSE.txt
