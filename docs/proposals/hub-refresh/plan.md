# OpenSourceHub 三处改进实施计划

当前阶段为 B 方案和实施计划已获用户明确确认，正式代码已实施，本地验收完成。用户最新要求取消饼图及图例，方案范围据此收敛。方案使用虚构样例。选定方向后，按所选方案完成受影响区域的双语设计规范、四入口设计预览和正式高保真原型，再确认设计及工程计划。正式页面和提示词数据已更新，按用户后续发布指示提交与推送，在线状态以部署记录为准。

## 任务切片

| 切片与依赖 | 修改边界 | 验证命令 | 先写失败测试点 | 证据验收标准 |
| --- | --- | --- | --- | --- |
| 1．热门卡片直接展示中文说明。依赖设计和计划获批 | 榜单卡片、报告数据映射及相关检查。优先复用 `intelligence/research.json` 现有字段，兼容旧报告，保留展开研究、搜索与原始排名。 | `python -B -m unittest discover -s scripts/intelligence/tests -p 'test_*.py'`，`node scripts/verify_ui.cjs`，`python -B scripts/build.py --check` | 未登记但已有中文研究的条目在初始折叠状态看不到简述；缺少研究的旧条目需保持可读回退。 | Chrome 直接打开榜单即见简述，展开区独立可操作；已登记、未登记、缺研究和历史报告四类通过。 |
| 2．保留原首页介绍与图谱，取消分类占比环形图。依赖设计和计划获批 | 首页图谱容器、比例及已取消的环形图区域；保留标题、说明、搜索、筛选、图谱指针交互和分类导航。 | `node scripts/verify_ui.cjs`，`python -B scripts/build.py --check` | 断言不渲染环形图及图例；断言原首屏标题、说明和搜索入口可见，窄窗口无文档横向溢出。 | 两档桌面截图及 390px 回归；图谱拖动、复位、分类跳转通过，分类数量仍可查看。 |
| 3．提示词页直接展示唯一可复制文本。依赖设计和计划获批，与前两切片可独立验证 | `prompts/prompts.json` 的唯一条目、提示词页和对应验收脚本；文本使用本目录已写好的维护提示词。 | `node scripts/verify_ui.cjs`，`python -B scripts/build.py --check` | 页面打开出现多个条目及搜索区域；点击复制后剪贴板未与唯一源文案逐字相等。 | 桌面与窄屏首屏可找到文本和复制；验证完整文本一致、键盘操作、离线复制及复制受限时的反馈。 |
| 4．全量离线构建与验收。依赖前 3 项及构建产物 | 由模板和数据重新生成 `index.html`，同步现行说明。发布按独立授权执行。 | `python -B scripts/build.py`，`python -B scripts/build.py --check`，`python -B -m unittest discover -s scripts -p 'test_*.py'`，`node scripts/verify_ui.cjs`，`node scripts/verify_reports.cjs`，`git diff --check` | 新旧离线入口覆盖同一组正常路径，验证导航、筛选、报告历史及链接；如现有脚本缺断言，先补当前失败证据。 | 生成物与源一致，测试和真实浏览器通过，依次给出 Impeccable animate、critique、audit 与 Chrome 走查证据。 |

正式阶段先复跑基线，再跑行为红灯和最小实现后的绿灯。网页端 GPT 的 GitHub 写入权限取决于用户届时使用的会话及分支规则，本轮以文本交付，未用真实仓库写入验证。
