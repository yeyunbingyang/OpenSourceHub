# IndexTTS

- 编号：OSH-000197
- 登记时间：2026-12-19T20:08:00+08:00
- 一级分类 / 二级分类：ai-models / speech
- 资源类型：框架/库
- 平台：Windows、Linux、Python
- 标签：speech、bigvgan、cross-lingual、indextts、text-to-speech、tts、voice-clone
- 协议：bilibili Model Use License Agreement（包含上游发布的模型权重与代码）
- 版本：v2.5.0
- 状态：待测试

## 项目介绍

面向文本转语音的模型与推理项目，提供可控发音和零样本参考语音条件。

## 使用场景

- 用本人或明确获授权的语音测试配音稿
- 比较同一文本在不同语音设置下的效果

## 核心能力与技术原理

上游提供 IndexTTS 2 系列的语音合成、参考语音及控制入口，发行文档中另有 vLLM 部署说明。

## 官方仓库、网站及软件下载

核对时最新正式发布为 v2.5.0。 本次未登记独立安装包。

- [官方仓库](https://github.com/index-tts/index-tts)
- [官方 README](https://github.com/index-tts/index-tts/tree/main#readme)
- [许可文件](https://raw.githubusercontent.com/index-tts/index-tts/main/LICENSE)
- [核对时的最新正式发布](https://github.com/index-tts/index-tts/releases/tag/v2.5.0)
- [最新发布入口](https://github.com/index-tts/index-tts/releases/latest)

## 安装方式与安全注意事项

按官方指南通过 uv 配置依赖并获取官方模型资料。系统、GPU 和 CUDA 要求随所选推理方式变化。

模型使用协议明确涵盖上游发布的代码及权重，并约束部分衍生训练用途。必须核对目标版本完整协议。只有明确同意的声音才可用于参考，不允许利用合成语音冒充个人。

## 使用记录与版本变更

上游尚未归档，最近可见推送 2026-09-29。本次以公开上游文档与发布记录作静态核对，未安装或运行软件，未下载发布资产或实测兼容性。

## 软件展示

未登记。

## 运行环境与优势限制

平台及安装方式以上游声明为准。见上面的安装与验证记录。

## 相关项目及官方来源

来源见上面的官方仓库、README、许可文件与发布记录。候选编号为 IN-23126ca6cea0。
