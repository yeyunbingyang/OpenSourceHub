# V07 阶段 04 · GitScout 公共情报引擎

来源：[GitScout 固定提交 8c5291b](https://github.com/yeyunbingyang/GitScout/tree/8c5291b80ecbc979f55c685e1643c501724f0541)。Trending 解析器迁移自 backend/app/services/trending_collector.py，修复缺失计数 null、保留原始排名、严格仓库路径校验；推荐公式来自 recommendation_engine.py，保留 30/15/30/25 与 10/4/3 最低样本。由于三个滚动榜每日采集，评分窗口每自然日/周/月仅保留最新一次成功样本；不重复计算周期增量。Top100 Search 是有边界的公开榜单，不是全站完整排名；Stars 榜超过 7 日失效，冷启动仅暂定评分。阶段04仅对单次探测批次计算，跨批次持久归档在阶段05。

## 验证

```sh
python -m pip install -r scripts/intelligence/requirements.txt
python -m unittest discover -s scripts/intelligence/tests -p 'test_*.py' -v
python -m scripts.intelligence.collect --output verification/intelligence --strict
```

探测由独立 PR Actions 工作流执行，权限 contents:read；不提交快照、不发布网站、不读取本机 SQLite、私人收藏或研究笔记。Token 仅传给 GitHub API，禁止写日志。实时结果采用独立 JSON 证据批次：snapshot_id、source_id、source_url、collected_at、period、status、items、expected_count、invalid_count、error，记录身份补全数量。10 个启用来源是三个周期榜、Stars Top100、新项目搜索、GitHub Blog、Changelog、CNCF、Lobsters、Show HN；中文候选源未启用，不计入分母。来源成功率=完整且有效来源数/实际启用来源数；可用率=完整成功+部分有效/启用数。部分失败明确记录，核心三个周期及 Stars 总榜任何一个非成功则 strict 非零。RSS 仅存标题、发布时间和原文 URL，Show HN 只存公开帖标题及链接；不抓正文、不假造中文摘要。抓取端点尚需真实验证，单次成功率不是长期 SLA。仓库身份优先公开 GitHub ID，未知才规范化 slug；元数据补全统计单列。

## 下一阶段

阶段05实现每日 09:37 UTC+8 持久采集、自然周/月报告、历史索引和 D 方案 HTML 集成，统一自动写入并发锁；未接入之前不启动定时发布。原 Light Atlas、registry.json、updates.json、inbox.json、历史档案与现有 Pages 发布流程不改动。媒体白名单是否正式启用以真实探测及许可确认结果为准。

## 首轮真实采集验收与修复

[Actions 50114172228](https://github.com/yeyunbingyang/OpenSourceHub/actions/runs/50114172228) 实网成功 7/10（70%）：三个 Trending 榜单、两个 Search API 来源、Lobsters、Show HN；GitHub Blog 与 Changelog 返回 301、CNCF 返回 403。修复仅允许媒体白名单内 HTTPS 同站跳转（最多 3 次），GitHub API 不跟随重定向；新增边界测试。CNCF 仍参与原分母，403 明确记录，不绕过站点限制。第二轮以新 Actions 日志为准。

## 阶段05：报告与 HTML
每日 09:37 UTC+8（cron 37 1）采集，与 V06 共用写入锁；main 才可提交及触发 Pages。PR 实网探测构建真实 HTML 预览并浏览器验证，不写入 main。首批产生日报及周/月进行中观察；周期结束生成正式归档，缺失日期及来源明确记录。JSON/Markdown、批次和历史索引保留，单 HTML 嵌入最近 30/12/12 个周期的最新修订。GitHub 官方媒体源新增同品牌域名 HTTPS 跳转及候选 Atom 地址，CNCF 403 不绕过。非正式项目仅导出候选 URL；未知分类、中文摘要和安装包保持未知。历史评分使用实际成功快照。未发布前以 CI 产物为依据。
