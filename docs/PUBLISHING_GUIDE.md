# 发布指南

## 构建前

检查工作区与暂存区，确认没有私有材料、凭据和大型数据。核对文章路径、日期与链接。

## 本地检查

运行 `quarto render` 和 `python scripts/check-site.py`，再用预览查看公式、图示和导航。工作流使用 `actions/configure-pages` 提供的地址设置 RSS 与站点 URL。

## 部署

先核对目标仓库已有的默认分支、Pages 来源及自定义域名。当前工作流在 `main` 上部署，Pages 来源需要配置为 GitHub Actions。推送后检查 Actions 的构建和部署任务，并访问实际页面。保留原有工作流和历史地址所需的适配。
