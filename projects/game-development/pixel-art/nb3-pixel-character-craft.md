# nb3-pixel-character-craft｜AI 像素角色与动画制作

- 编号：OSH-000037
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：游戏开发 / pixel-art
- 资源类型：开源项目、插件、CLI 工具、Web 应用
- 平台：Windows、macOS、Linux
- 标签：像素艺术、角色生成、Sprite Sheet、等距 8 方向、骨骼白模、2D 动画、Agent Skill、Nano Banana 3
- 协议：MIT（工具、查看器与文档）；CC0 1.0（指定样例、Mannequins 与素材，按上游 LICENSE 目录范围）
- 版本：V3.0.0
- 状态：待测试

## 项目介绍

[nb3-pixel-character-craft](https://github.com/cayden970207/nb3-pixel-character-craft) 是一套面向 AI 编码代理的像素游戏角色资产生产 Skill。它把角色风格模板、程序化动作白模、AI 重绘、帧提取、像素稳定、方向镜像和 Sprite Sheet 组装组织成可复用流程。

V3 除了人形角色，还加入参数化四足动物角色工作流，覆盖猫、柴犬、茶杯猪、灵狐等预设，以及可调节身体比例的自定义动物白模。

## 使用场景

- 制作等距 RPG 的 8 方向人形角色、行走/跑步/待机动作。
- 制作俯视 4 方向角色或横版 2D 角色。
- 制作猫、狗、宠物猪、狐狸等四足伙伴与 NPC。
- 将角色参考图转化为游戏可用的逐帧 Sprite Sheet。
- 为 Godot、Unity、Phaser 3、RPG Maker 等引擎准备角色动画素材。

## 核心能力与技术原理

- **角色模板与风格锁定**：从 starter 样式起步，使用角色参考控制造型和画风。
- **程序化动作白模**：提供 CC0 2-Bone IK 人形白模与四足动物步态白模，用于约束动作姿态。
- **四种视角模式**：iso8 等距 8 方向、topdown4 俯视 4 方向、side2 横版 2 方向、quad_iso8 四足动物 8 方向。
- **帧提取与稳定**：通过 Python 工具进行色键处理、固定槽位提取、像素位置稳定与步态质量检查。
- **自动镜像与组装**：从规范方向生成镜像方向并组装 Sprite Sheet，减少重复生图。
- **本地预览**：提供浏览器查看器与可交互预览场景。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/cayden970207/nb3-pixel-character-craft
- 上游说明与安装：见 README、SKILL.md。
- 安装为 Agent Skill：`npx skills add cayden970207/nb3-pixel-character-craft`
- 项目采用双通道生图：支持 Agent 可调用图像模型的自动模式，也支持网页端生成后交给本地脚本处理的 Web Relay 模式。

## 安装方式与安全注意事项

后处理工具可通过 Python 与 uv 运行，常用依赖包括 Pillow、NumPy。按照上游 SKILL.md 将 Skill 安装到 Agent 可识别的技能目录；角色输出必须放在当前项目的独立工作目录，不要写入已安装 Skill 的只读素材目录。

角色 AI 重绘依赖 Nano Banana 3 或兼容的网页端图像生成流程；不能将其描述为完全离线的本地图像生成器。生成结果、参考图和授权素材应在正式商用前逐项核对来源。

## 使用记录与版本变更

- 2026-12-19：首次收录；依据上游 README、SKILL.md 与 LICENSE 登记 V3.0.0 能力。尚未完成本站 Windows 实机测试。

## 软件展示

上游 README 提供角色白模、四足动物、方向动作与 Sprite Sheet 动图示例；请从上游仓库查看原始样例，本站不复制上游素材。

## 运行环境与优势限制

- 本地后处理以 Python 图像处理工具为主，不要求 CUDA。
- 角色生成阶段需要外部图像生成能力；网页中转模式需要人工保存生成结果。
- 输出质量依赖角色参考、动作白模、生成模型与帧提取参数。
- Windows、RTX 4060 8GB 环境尚未在本站实测；显存消耗主要取决于外部图像生成服务或模型，而不是本地提取脚本。

## 相关项目及官方来源

- 场景制作：[OSH-000038 nb3-pixel-scene-craft](nb3-pixel-scene-craft.md)
- 水面与 2.5D：[OSH-000039 pixel-water-and-25d-layers](pixel-water-and-25d-layers.md)
- 像素艺术 Agent 技能：[OSH-000027 Pixelcore](../../../ai-agents/skills-mcp/pixelcore.md)
- 引擎：[OSH-000040 Three.js](../../../../graphics-3d/threejs/threejs.md)、[OSH-000041 Godot](../../engines/godot.md)
- 专题总览：[OSH-000042 Pixel Game Craft](pixel-game-craft-ecosystem.md)
- 上游许可证：https://github.com/cayden970207/nb3-pixel-character-craft/blob/main/LICENSE
