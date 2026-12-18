# Three.js｜Web 端 3D 图形引擎

- 编号：OSH-000040
- 登记时间：2026-12-19T00:00:00+08:00
- 一级分类 / 二级分类：3D 与图形 / threejs
- 资源类型：开源项目、框架/库
- 平台：Windows、macOS、Linux、Web
- 标签：JavaScript、WebGL、WebGPU、3D 渲染、浏览器、交互场景、Shader
- 协议：MIT
- 版本：dev（滚动更新；使用时应锁定 npm 版本）
- 状态：待测试

## 项目介绍

[Three.js](https://github.com/mrdoob/three.js) 是 JavaScript 3D 图形库，提供场景、相机、几何体、材质、灯光、纹理、动画和渲染器等基础设施，让开发者在浏览器中构建实时 3D 内容。

在像素游戏制作体系中，Three.js 适合承担 Web 端灰模搭建、等距场景预览、交互式世界展示和自定义 Shader 渲染。它不是专门的像素艺术生成器，也不是完整游戏编辑器。

## 使用场景

- 在浏览器中构建 3D 正交灰模，为 nb3-pixel-scene-craft 提供结构参考。
- 制作等距像素世界的交互式展示、自由镜头、缩放和场景浏览。
- 实现水面、雾、光照、后处理与自定义 Shader。
- 在 Web 页面中展示角色、建筑、地形和场景资产。
- 将像素场景与普通 3D 模型组合为 2.5D 交互世界。

## 核心能力与技术原理

- **Scene / Camera / Renderer**：管理场景图、相机投影与渲染输出。
- **Geometry / Material / Texture**：组织模型网格、材质与贴图。
- **Animation System**：支持关键帧动画、骨骼动画与混合。
- **WebGLRenderer / WebGPURenderer**：在浏览器图形 API 上执行实时渲染；具体 API 支持取决于浏览器、驱动与设备。
- **Shader 与后处理**：可实现水面、像素化、雾效、描边和自定义渲染效果。
- **生态扩展**：可与 GLTFLoader、后处理模块、物理引擎及各类 Web UI 框架配合。

## 官方仓库、网站及软件下载

- GitHub：https://github.com/mrdoob/three.js
- 官方网站：https://threejs.org/
- 官方文档：https://threejs.org/docs/
- 官方示例：https://threejs.org/examples/
- npm：https://www.npmjs.com/package/three
- 当前开发分支为 dev；生产项目建议固定依赖版本并阅读对应版本文档。

## 安装方式与安全注意事项

常见安装方式为 npm 项目依赖：`npm install three`。也可以按官方文档使用构建工具或 CDN；对于离线项目，建议将依赖固定并随项目管理，不要依赖不受控的第三方 CDN。

WebGL / WebGPU 实际能力受浏览器、显卡驱动、系统图形设置和设备支持影响。部署时应提供兼容性回退，并避免把 WebGPU 可用性假设为所有用户环境均成立。

## 使用记录与版本变更

- 2026-12-19：首次收录；依据官方仓库、文档入口与 MIT LICENSE 登记。尚未完成本站特定硬件的性能测试。

## 软件展示

官方 examples 页面提供实时 3D、材质、动画、后处理与 WebGPU 演示。

## 运行环境与优势限制

- 主要运行环境为支持 WebGL 的现代浏览器；WebGPU 能力需单独检查。
- Windows、RTX 4060 Laptop 8GB 可作为浏览器端 3D 开发和展示设备，但具体帧率取决于场景复杂度、分辨率、后处理和驱动。
- Three.js 是渲染库，游戏循环、物理、存档、关卡编辑与资源管理通常需要项目自行组织或引入其他库。

## 相关项目及官方来源

- 场景制作：[OSH-000038 nb3-pixel-scene-craft](../../game-development/pixel-art/nb3-pixel-scene-craft.md)
- 水面与 2.5D：[OSH-000039 pixel-water-and-25d-layers](../../game-development/pixel-art/pixel-water-and-25d-layers.md)
- 专题总览：[OSH-000042 Pixel Game Craft](../../game-development/pixel-art/pixel-game-craft-ecosystem.md)
- 上游许可证：https://github.com/mrdoob/three.js/blob/dev/LICENSE
