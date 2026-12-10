"""
给文章正文里的图片自动补 loading="lazy"，首屏图片（logo、首页主视觉）跳过。

注册方式：在 mkdocs.yml 顶层加上
    hooks:
      - hooks/lazy_images.py

可选：把白名单写进 mkdocs.yml 的 extra，不写就用下面的默认值
    extra:
      lazy_images:
        enabled: true
        skip_classes: [home__logo, md-logo]   # 这些 class 的图不加 lazy
        skip_alts: [logo]                     # alt 是 logo 的不加
        skip_srcs: [PyislandLogo.webp]        # 这些文件名不加
        skip_first: 0                         # 正文前 N 张图不加（首图常在首屏）

思路：只在 <article>（正文区）里动手，页头页脚的 logo 天生不会被碰到。
已经手写了 loading 的图片一律尊重，不覆盖。
"""

from __future__ import annotations

import re

DEFAULT_SKIP_CLASSES = ("home__logo", "md-logo")
DEFAULT_SKIP_ALTS = ("logo",)
DEFAULT_SKIP_SRCS = ()
DEFAULT_SKIP_FIRST = 0

ARTICLE_RE = re.compile(r"<article\b.*?</article>", re.S)
IMG_RE = re.compile(r"<img\b[^>]*>", re.S)


def _attr(tag: str, name: str) -> str | None:
    """取标签里某个属性的值，取不到返回 None。"""
    pattern = r'\b%s\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s"\'>]+))' % re.escape(name)
    match = re.search(pattern, tag, re.I)
    if not match:
        return None
    return next((group for group in match.groups() if group is not None), "")


def _is_skipped(tag: str, skip_classes, skip_alts, skip_srcs) -> bool:
    """这张图要不要跳过。"""
    if _attr(tag, "loading") is not None:
        return True  # 作者手写过了，别覆盖

    classes = (_attr(tag, "class") or "").split()
    if any(name in classes for name in skip_classes):
        return True

    alt = (_attr(tag, "alt") or "").strip().lower()
    if alt and alt in {name.lower() for name in skip_alts}:
        return True

    src = _attr(tag, "src") or ""
    filename = src.rsplit("/", 1)[-1]
    if any(filename == name or src.endswith(name) for name in skip_srcs):
        return True

    return False


def _with_lazy(tag: str) -> str:
    """在标签收尾前塞进 loading="lazy"。"""
    if tag.endswith("/>"):
        return tag[:-2].rstrip() + ' loading="lazy" />'
    return tag[:-1].rstrip() + ' loading="lazy">'


def _patch_article(article: str, skip_classes, skip_alts, skip_srcs, skip_first: int) -> str:
    seen = 0

    def replace(match: re.Match) -> str:
        nonlocal seen
        tag = match.group(0)
        seen += 1
        if seen <= skip_first:
            return tag
        if _is_skipped(tag, skip_classes, skip_alts, skip_srcs):
            return tag
        return _with_lazy(tag)

    return IMG_RE.sub(replace, article)


def on_post_page(output: str, page, config) -> str:
    options = (config.get("extra") or {}).get("lazy_images") or {}
    if options.get("enabled", True) is False:
        return output

    skip_classes = tuple(options.get("skip_classes", DEFAULT_SKIP_CLASSES))
    skip_alts = tuple(options.get("skip_alts", DEFAULT_SKIP_ALTS))
    skip_srcs = tuple(options.get("skip_srcs", DEFAULT_SKIP_SRCS))
    skip_first = int(options.get("skip_first", DEFAULT_SKIP_FIRST))

    def fix(match: re.Match) -> str:
        return _patch_article(
            match.group(0), skip_classes, skip_alts, skip_srcs, skip_first
        )

    return ARTICLE_RE.sub(fix, output)
