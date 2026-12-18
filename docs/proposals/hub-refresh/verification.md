# 独立方案验证记录

状态：方向待选。四份样张使用虚构项目和分类数量，不连接真实 GitHub 数据。三个并行 Agent 触发额度限制，已在本地接续独立副本、统一样例、补齐交互并融合 D。

- `python -B <frontend-workflow 技能目录>/scripts/validate_proposal.py docs/proposals/hub-refresh` 返回 `{"ok": true, "issues": []}`。
- 使用本机 Chrome、Playwright 从仓库根执行验证脚本，证据目录为 ToolOrbit `.runtime/opensourcehub-verify/proposal-evidence/`（本机验证脚本与 36 张页面截图及对比页截图）。断网拦截外部请求，访问独立 `file://` 样张。
- 四案分别在 1440、1024 和 390px 通过首页分类气泡选中、桌面图表位于图谱右侧、榜单中文说明默认可见、详细研究开关、唯一提示词逐字复制和三个页面无横向文档溢出。复制使用浏览器注入的 clipboard 写入捕获验证全文一致，实际会话的系统剪贴板权限尚待正式验收。
- 对比页同步切换三个视图、单案展示及 390px 嵌入模式通过，无 JavaScript 页面错误。
- 人工检查 D 首页桌面与窄屏、榜单和提示词页及 B 首页截图。当前为局部方向样张，正式页面其他区域、完整真实数据、历史档案、实际仓库写入及正式构建回归将在后续批准阶段验收。
