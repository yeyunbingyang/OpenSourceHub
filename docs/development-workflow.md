# 开发工作流与技能来源

## 权威入口和边界
- [Agent Memory Hub](https://github.com/yeyunbingyang/Agent-Memory-Hub)
- [公开工作流模板](https://github.com/yeyunbingyang/Agent-Memory-Hub/blob/main/app/frontend/src/multiAgentTemplates.js)
- [前端流程示例](https://github.com/yeyunbingyang/Agent-Memory-Hub/blob/main/app/frontend/src/prototypeWorkflow.json)

公开 pages.json 当前为空；以上是公开模板，不代表已读取用户本机工作流或技能注册库。只引用公开来源，不复制私人配置。

## 本项目执行路线
需求及验收范围 → sharpen 深化 → frontend-design 视觉方案 → 实现与数据约束 → 浏览器行为验收 → GitHub 提交与证据交付。复杂任务采用规划、执行、独立只读验收分工；未能调度独立 Agent 时明确说明，不能假称独立评审。

## 已核实技能入口
- [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)：先确定真实内容、风格与排版，再实现、自评。
- [sharpen](https://github.com/backnotprop/pstack/blob/main/skills/sharpen/SKILL.md)：深化任务、原始材料、方法和外部验证。
- [create-verification-skill](https://github.com/backnotprop/pstack/blob/main/skills/create-verification-skill/SKILL.md)：真实用户路径及证据。
- [Matt Pocock skills](https://github.com/mattpocock/skills)：规格、任务拆解、TDD、审查及交接；具体技能按当前仓库路径核实。
- [Poteto pstack](https://github.com/backnotprop/pstack)：工程规划、验证、影响范围和复盘。
- [Anthropic skills](https://github.com/anthropics/skills)：前端设计等。

这些是可读取的远程参考，不声称在网页会话已安装。后续修改先读取本文件、AGENTS.md 和适用原始 SKILL.md。


## 本轮补充的前端设计技能

- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)：设计风格、设计令牌、组件与页面模式检索。
- [Impeccable](https://github.com/pbakaus/impeccable)：设计初始化、界面改进、critique 与 audit 审查流程。
- [Google Stitch Skills](https://github.com/google-labs-code/stitch-skills)：Stitch MCP 与 Agent Skills 协作；密钥仅放在本地配置/环境变量。
- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design)：内容优先、风格方向、排版与实现自评。该技能已作为远程参考，不代表网页会话已安装。
- [Taste Skill（本项目内部审查规范）](taste-skill.md)：从视觉辨识度、排版节奏、空间关系、色彩纪律、组件一致性和真实内容密度进行独立审查；不是第三方开源仓库或已安装技能。

建议工作流：先用 UI UX Pro Max 建立设计方向与系统，再用 Stitch 辅助探索原型；按 Frontend Design 原则实现；使用 Impeccable critique/audit 与 Taste Skill 进行两轮审查；最后进行真实浏览器路径和响应式验收。技能输出不得覆盖产品需求、无障碍要求或用户真实任务。
