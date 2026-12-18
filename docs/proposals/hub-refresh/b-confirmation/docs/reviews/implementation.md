# B 方案正式实施验收

用户已确认 B 设计和四张切片实施计划。正式源模板、唯一提示词数据、生成 HTML 及维护文档已更新；此报告记录提交前的本地验收，在线发布状态以对应提交的 Pages 部署记录为准。

## 红灯、绿灯及回归

| 检查 | 结果 |
| --- | --- |
| 基线 `python -B scripts/build.py --check` | 36 资源、12 分类通过 |
| 基线 Python 测试 | 13 + 17 项通过 |
| 新增行为断言红灯 | 现有提示词页未显示新标题；热门卡片未直接展示研究概述。两项浏览器脚本退出 1。 |
| `python -B scripts/build.py` 与 `--check` | 36 资源、12 分类，生成物一致 |
| `python -B -m unittest discover -s scripts -p 'test_*.py'` | 13 通过 |
| `python -B -m unittest discover -s scripts/intelligence/tests -p 'test_*.py'` | 17 通过 |
| `node scripts/verify_ui.cjs`（Chrome 离线副本） | PASS，搜索、图谱控件、排序、详情、旧维护入口、导出、手机、唯一提示词复制及失败恢复 |
| `node scripts/verify_reports.cjs`（Chrome 离线副本） | PASS，五榜、中文研究概述、登记及上游回退、历史报告、搜索焦点和导出 |
| 额外 Chrome 验收 | 1440/1024/768/390/375px 均通过真实拖动、复位、悬停、气泡分类跳转、说明、键盘全文复制及无横向溢出 |
| `git diff --check` | 0，仅已有换行警告 |

使用 Playwright 1.51.1 与本地 Chrome，在非 C 盘隔离工作目录复制正式生成页与数据，拦截外部网络。`ToolOrbit/.runtime/opensourcehub-verify/formal-b/` 保存 red-ui.log、red-reports.log、green-ui.log、green-reports.log、widths.log 和实际截图。复制检查以浏览器注入的剪贴板写入捕获校验全文，另模拟权限拒绝，验证选全文及手动复制提示。真实网页端 GPT 向仓库写入尚未测试。

## Impeccable 审查顺序

1. animate：图谱默认静止，只有用户拖动、悬停、复位或尺寸变化时通过单次 `requestAnimationFrame` 重绘；路由释放 ResizeObserver 和待绘制帧。保留原动效，减少动态效果条件下实际执行图谱和其他操作。
2. critique：对照确认稿检查首页文案、搜索、图谱、说明在标题下直接可读、研究详情默认收起及唯一提示词完整可见。两个只读独立审查均未发现严重问题；提出的 1024、390px 及实际图谱拖动、点击覆盖缺口已补证据。
3. audit：运行 `impeccable detect templates/index.html`，检测器报告原有浅蓝首屏渐变 halo（其分类为暗色背景，与实际浅色页面不符）和原有辅助文字低对比度建议。用户确认保留原首屏视觉，因此保留渐变。新正文、说明、复制按钮、反馈及缺失说明颜色计算分别为 11.38、5.84、5.68、7.51、6.02:1。验证键盘操作、ARIA status，五档页面无文档横向溢出。正式页面其他既有辅助文字的完整 WCAG 审核不在本次局部验收范围。
4. browser：上述全量及五档脚本通过；人工看过正式首页、热门卡片和手机提示词截图。确认资源索引、候选、榜单快照和研究 JSON 与远端基线逐字内容一致，唯一提示词源码与生成页数据一致。
