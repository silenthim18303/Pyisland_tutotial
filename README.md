# Pyisland 学习站

面向初学者的 Python 基础教程站点：从安装、变量、流程控制讲到函数、模块和面向对象，每节都配可运行的代码。

站点用 **MkDocs + Material for MkDocs** 构建，主题是扁平极简风格：白底、墨色正文、单一钴蓝强调色，只用细线和留白分层。

## 技术栈

| 部分 | 说明 |
| --- | --- |
| 站点框架 | MkDocs 1.6 |
| 主题 | Material for MkDocs 9.8 |
| Python | 3.13+（见 `pyproject.toml`） |
| 依赖管理 | uv |
| Markdown 扩展 | admonition、superfences、tabbed、attr_list、md_in_html、emoji 等 |

## 本地启动

需要先安装 [uv](https://docs.astral.sh/uv/)。

```bash
uv sync
uv run mkdocs serve
```

打开 `http://127.0.0.1:8000`。修改 `docs/` 下的 Markdown 或 `mkdocs.yml` 会自动热更新，不用重启。

如果想指定端口：

```bash
uv run mkdocs serve -a 127.0.0.1:8123
```

没有 uv、但仓库里已有 `.venv` 时，可以直接用虚拟环境里的 Python：

```powershell
.\.venv\Scripts\python.exe -m mkdocs serve
```

## 构建

```bash
uv run mkdocs build --strict
```

产物输出到 `site/`。`--strict` 会把坏链接、`nav` 里不存在的文件当成错误，提交前建议跑一遍。

`site/` 是构建产物，`.venv/` 是本地环境，两者都已在 `.gitignore` 中，不要提交。

## 目录结构

```
mkdocs.yml              # 站点名、主题、导航、Markdown 扩展
pyproject.toml          # 依赖声明
docs/
  index.md              # 首页
  start/index.md        # Python 入门
  basics/index.md       # 基础语法
  advanced/index.md     # 进阶知识
  adventure/index.md    # 实战方向
  about.md              # 关于本站
  stylesheets/extra.css # 扁平极简主题样式
  assets/images/        # 图片源文件
site/                   # 构建产物，不提交
```

## 新增一篇文章

1. 在对应章节目录下新建 `.md`，例如 `docs/start/install.md`。
2. 在 `mkdocs.yml` 的 `nav` 里注册，章节写成嵌套列表：

```yaml
nav:
  - 首页: index.md
  - Python 入门:
      - start/index.md
      - 认识 Python: start/what-is-python.md
      - 安装 Python: start/install.md
```

`start/index.md` 放在第一项且不写标题，配合 `navigation.indexes` 会作为该章节的落地页。

## 插入图片

图片放在 `docs/assets/images/`，用相对当前 Markdown 文件的路径引用。大小通过 `attr_list` 控制：

```md
![安装界面](../assets/images/install.webp){ width="480" }
```

只写 `width` 会等比缩放；同时写死 `width` 和 `height` 会拉伸变形。支持百分比，例如 `{ width="60%" }`。

## 设计约定

- 颜色统一走 `docs/stylesheets/extra.css` 里的 CSS 变量（`--paper`、`--ink`、`--accent` 等），不要在页面里写死颜色。
- 不使用渐变、阴影和大圆角；卡片、按钮、提示框优先用 Material 原生组件（`admonition`、`tabbed`、表格、`.md-button`）。
- 深浅色模式共用同一套结构，`extra.css` 里通过 `[data-md-color-scheme="slate"]` 单独处理深色值。

## 部署到 GitHub Pages

推送后可以用 MkDocs 自带命令发布到 `gh-pages` 分支：

```bash
uv run mkdocs gh-deploy --force
```

然后在仓库 Settings → Pages 里把来源选为 `gh-pages` 分支即可。
