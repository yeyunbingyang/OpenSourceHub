---
name: verify-opensourcehub
description: Verify the real OpenSourceHub browser UI, search, navigation, download metadata and mobile layout.
---

# Verify OpenSourceHub
从仓库根目录运行 python scripts/build.py --check。安装验证依赖 npm install --no-save --package-lock=false playwright@1.51.1，再运行 npx playwright install chromium。执行 node scripts/verify_ui.cjs。脚本直接打开本地 index.html，不需要服务器或用户账号，不下载安装包。证据输出 verification/（桌面、移动端截图）。脚本检查真实导航、搜索、筛选、详情、下载、版本与导入页面，并检查控制台错误和横向溢出。运行结束关闭浏览器。失败不视为完成。
