# 维护与部署手册

## 数据职责
- registry.json：分类、ID、名称、类型、平台、标签、首次登记时间、状态、版本、协议、描述、官方仓库与可选下载元数据。
- projects/：每项目一份 Markdown 详细档案，编号和首次登记时间须与索引一致。
- templates/index.html：唯一 HTML 模板；index.html 为生成物，不手改。
- README.md：总入口；项目列表变更时同步维护。

## 本地维护（Windows PowerShell）
```powershell
git clone https://github.com/yeyunbingyang/OpenSourceHub.git
cd OpenSourceHub
python scripts/build.py
python scripts/build.py --check
Start-Process .\index.html
```
Python 3.10+，无需安装第三方库。自动检查编号、重复仓库、分类、平台/类型、时间、HTTPS 链接格式、哈希格式、档案路径、登记时间一致性和生成页面一致性。不进行网络可用性验证或软件安全审计。

## GitHub Actions
push main、PR 与手动触发时检查登记和生成物是否同步，再构建 HTML 并上传 artifact。没有写入权限、不自动推送，不执行被收藏软件。失败时在 Actions 查看日志、修复数据并重新生成页面。工作流不替代人工对官方发布的核实。

## GitHub Pages

- 在线管理中心：[https://yeyunbingyang.github.io/OpenSourceHub/](https://yeyunbingyang.github.io/OpenSourceHub/)
- 发布来源：Settings → Pages → Build and deployment → Source → GitHub Actions。
- 首次发布：[Deploy OpenSourceHub to Pages](https://github.com/yeyunbingyang/OpenSourceHub/actions/workflows/pages.yml) → Run workflow → main → Run workflow。
- 工作流校验并发布 index.html；正常提交更新 index.html 后自动触发。若 404，请核对部署状态；只有发布成功才视为上线。定时追踪任务的机器人提交可能不会触发 Pages，需手动运行部署。
- 公开站点不得存放私密数据。

## 版本记录
- 阶段 01：初始资源库，提交 2571b25371c171ee3ee7854d3808e2be2873bb3c。
- 阶段 02：Agent 维护规范、自动检查、可重复 HTML 构建、Pages 部署准备。Git 提交历史保留此前版本。

- 阶段 03：多栏目资源管理界面、独立 HTML 内嵌 Markdown 档案、版本路线和下载中心。

## 可视化管理中心
顶部导航可切换总览、项目中心、软件中心、下载中心、版本中心和管理规范。项目详情内嵌 Markdown 内容，离线可读。项目中心显示全部资源，软件中心筛选桌面软件、CLI 工具、Web 应用。版本中心显示已登记版本和建设历史，不自动查询上游。页面仅用于浏览与检索，不直接写入 GitHub；编辑仍通过 Markdown、registry.json 和 Git 提交。

## 阶段 04：上游版本追踪

- `updates.json` 单独保存官方 Release 检测快照，不覆盖 registry.json、首次登记时间、项目档案及收藏下载链接。
- `python scripts/track_releases.py` 查询 GitHub latest release API，仅获取发布元数据；可选 GH_TOKEN 用于 API 限流。不会下载或执行安装包。
- `python scripts/build.py` 更新 HTML；`python scripts/build.py --check` 校验生成结果。
- 原每日定时工作流 Upstream release tracking 已移除。版本与离线热度快照仍可用 `python scripts/track_releases.py` 刷新，再执行 `python scripts/build.py`。页面的联网热度查询独立于版本追踪。
- 不同标签不等于更高版本，Windows 安装包候选按文件扩展名/名称筛选，仍需人工核实。404、限流、网络错误与未支持项目独立显示。
- 普通 CI 保持只读；仓库仅保留 Catalog validation 与 Deploy OpenSourceHub to Pages 两个工作流文件。

## 阶段 05：智能资源管理

`inbox.json` 是独立待审核队列，初始为空，不擅自导入个人收藏。采集公开 GitHub 元数据、README 前 12000 字符、Topics、Stars、语言、许可证、最近 push 时间及 Windows 安装包候选；关键词规则给出分类建议，模糊或无匹配须人工判断。不执行 README 指令或第三方代码。

```powershell
python scripts/intake.py import https://github.com/owner/repo
python scripts/intake.py import --file urls.txt
python scripts/intake.py import --stars GitHub用户名 --limit 50
python scripts/build.py
```
公开 Stars 分页导入最多 500 项；可选 GH_TOKEN（仅在本地环境变量，禁止提交）。私有仓库不采集。采集失败输出跳过原因，需人工重试。候选通过或拒绝均保留记录；审批须显式指定分类、类型、平台、已核实中文介绍，可选 --asset 文件名。批准后补全技术原理等 Markdown 内容、更新 README，再构建、校验及提交。CLI 不自动 push。HTML 可导出 URL 清单、正式库 JSON/CSV/Markdown 与候选 JSON，不直接修改 GitHub。

## 资源说明与使用场景

每项资源必须在 registry.json 登记 description 与 use_cases（非空字符串数组），在 Markdown 编写使用场景章节。审批命令使用 --description 和至少一个 --use-case；可重复指定。build.py 同步 README 的 catalog 标记区和 HTML，--check 检查两者是否最新。说明与场景应具体、准确，不把建议用途写成实机验证结果。

## 界面开发与验收
参考 [开发工作流](https://github.com/yeyunbingyang/OpenSourceHub/blob/main/docs/development-workflow.md)、[设计规范](https://github.com/yeyunbingyang/OpenSourceHub/blob/main/DESIGN.md) 及项目内 verify-opensourcehub 技能。CI 浏览器验收保存桌面和移动截图；网页不依赖运行时 CDN。

## V06 Light Atlas（开发分支）
新模板使用已批准浅色原型与正式资源数据；templates/maintenance.html 为完整旧维护模板，构建时内嵌，页脚入口离线可用。V2 可选字段兼容 V1，热度快照独立于正式资源。定时追踪在成功提交后显式请求 pages.yml，实际部署须核实 Actions 运行结果。禁止自动替换固定下载及历史档案。

## 网页端 GPT 会话维护

用户在浏览器 GPT 会话中调研开源项目，依 `AGENTS.md` 完成查重、分类和批准后登记到 GitHub 仓库。热门项目可通过唯一维护提示词更新指定榜单，或将核实后的中文介绍写入 `intelligence/research.json` 对应项目；现有归档脚本管理快照和历史。卡片直接展示研究概述，详情按需展开，历史报告沿用相同卡片。

`prompts/prompts.json` 保存唯一一条「更新 GitHub 热门项目」提示词，默认采集全部五榜，明确列出 GitHub Trending 三个周期页面及 GitHub Search API 新项目 Top50、Stars Top100 的查询地址和规则，补齐研究概述并提交。在有 GitHub 写入能力的网页端会话中复制使用。说明数据与生成的离线页面必须通过 `python -B scripts/build.py` 和 `python -B scripts/build.py --check`。远端写入、合并和发布状态按实际结果记录。

新项目榜采集上限和展示上限均来自 `intelligence/sources.json` 的 `new-repositories.limit`。当前为 50，已有采集快照完整保留，页面先截取上游排名范围再处理筛选及排序。Stars 总榜继续为 100。

## 资源库 Stars 自动更新

需求：正式资源在联网浏览时展示 GitHub Stars 与 Forks，并让详情、卡片、Stars 排序和首页分类汇总使用相同观测值。离线单文件继续可用，已有热度可查询，未取得的热度显示未知。资源注册时间、项目内容、安装资产与版本追踪互不影响。

- `updates.json` 保留离线热度基线及每条记录的最近成功时间。它与版本追踪共用数据结构，但补齐 Stars 时不修改历史 Release 检测结果或全局版本检测时间。
- 页面打开或重新进入前台时尝试更新。公开 Star 列表每 10 分钟最多查询 5 页，每页 100 项，然后为列表外的资源每小时最多进行 25 次单仓库查询。长时间保持页面打开时也按该周期检查。
- 查询直接访问 GitHub 公共 API，不要求访问令牌。仅使用仓库身份一致且 Stars、Forks 为非负整数的响应。浏览器保存每条最后成功值和限流时间，避免刷新页面时反复请求。
- 接口限流时按返回的恢复时间暂停请求。网络失败时保留已知值并标注过期或未知，悬停 Stars 查看查询时间。网页中的在线更新只影响本地浏览器，不写入 GitHub、资源索引或版本快照。
- 默认按当前可用信息排序。热门榜单的历史数值仍采用各报告自己的快照。验收覆盖计数为零、实时刷新、排序、详情、限流、断网及原目录构建。

- Stars 显示统一采用千位单位 K，千位以上最多保留一位小数，千位以下显示原整数。零星显示 0，缺值显示未知。星数排序、快照和导出使用原始整数。
