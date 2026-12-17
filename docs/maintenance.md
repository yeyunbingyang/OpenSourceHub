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
仓库 Settings → Pages → Build and deployment → Source: Deploy from a branch → main / (root) → Save。根目录 .nojekyll 用于直接发布生成的静态 HTML，不要求 Jekyll。之后 main 更新触发 Pages 自身的发布流程。预计地址：https://yeyunbingyang.github.io/OpenSourceHub/ 。只有实际发布成功后才可视为上线。公开站点不用于存放私密资料。

## 版本记录
- 阶段 01：初始资源库，提交 2571b25371c171ee3ee7854d3808e2be2873bb3c。
- 阶段 02：Agent 维护规范、自动检查、可重复 HTML 构建、Pages 部署准备。Git 提交历史保留此前版本。

- 阶段 03：多栏目资源管理界面、独立 HTML 内嵌 Markdown 档案、版本路线和下载中心。

## 可视化管理中心
顶部导航可切换总览、项目中心、软件中心、下载中心、版本中心和管理规范。项目详情内嵌 Markdown 内容，离线可读。项目中心显示全部资源，软件中心筛选桌面软件、CLI 工具、Web 应用。版本中心显示已登记版本和建设历史，不自动查询上游。页面仅用于浏览与检索，不直接写入 GitHub；编辑仍通过 Markdown、registry.json 和 Git 提交。
