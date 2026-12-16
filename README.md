# 具身智能研究笔记

一个基于 Quarto 的个人学术博客，记录具身智能、机器人学习与人工智能的研究思考和论文笔记。正文使用 QMD，站点由 GitHub Actions 构建并部署至 GitHub Pages。

- 仓库 [Lyan-X/embodied-intelligence-notes](https://github.com/Lyan-X/embodied-intelligence-notes)
- 网站 [具身智能研究笔记](https://lyan-x.github.io/embodied-intelligence-notes/)

## 本地预览

安装 [Quarto](https://quarto.org/docs/get-started/) 1.11.9 和 Python 3.9 及以上版本，在项目根目录运行

```text
quarto render
python scripts/check-site.py
quarto preview
```

构建结果位于 `_site/`。RSS 使用网站地址作为基础地址。需要测试其他地址时，可在本地修改 `_quarto.yml` 的 `site-url`。

## 内容组织

- `posts/<slug>/index.qmd` 保存独立文章。
- `thoughts.qmd` 与 `paper-notes.qmd` 自动按分类列出文章。
- `theme.scss` 保存站点样式。
- `docs/` 与 `templates/` 保存维护规范和写作模板。
- `scripts/` 保存构建检查和站点地址配置脚本。

## 发布

当前工作流以 `main` 为部署分支，并从 GitHub Pages 元数据读取站点地址。将 Pages 的构建来源设为 GitHub Actions 后，推送到 `main` 会触发构建与部署。修改部署流程时保留已有 URL。

部署结果以 Actions 中的部署状态和实际访问页面为准。工作流不会自动创建仓库或启用 Pages。

## 写作与维护

先阅读 [AGENTS.md](AGENTS.md)，再参考 [写作指南](docs/WRITING_GUIDE.md)和 [发布指南](docs/PUBLISHING_GUIDE.md)。未公开的研究材料应始终保存在站点仓库之外。
