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
- 每日 UTC 01:17（UTC+8 09:17）或手动触发 Upstream release tracking 工作流。仅 main 可运行，自动提交限 updates.json 和 index.html，不强推；并发冲突时推送失败，需重新执行。
- 不同标签不等于更高版本，Windows 安装包候选按文件扩展名/名称筛选，仍需人工核实。404、限流、网络错误与未支持项目独立显示。
- 自动提交使用 GitHub Actions token，通常不会触发其他工作流或基于分支的 Pages 构建；在线 Pages 刷新可能需要手动部署。仓库与 artifact 仍提供最新快照。
- 普通 CI 保持只读；跟踪任务仅因提交检测快照而使用 contents: write。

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
