from __future__ import annotations

import csv
import json
from html import escape
from pathlib import Path
from statistics import median

from studies import STUDIES

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SITE = "https://plumspace.github.io/"
GIT = "https://github.com/plumspace"
SOURCES = {
    int(row["pr"].split("/")[-1]): row
    for row in json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
}
AS_OF = "2026-12-26"


def samples(n):
    sets = {}
    with (DATA / f"{n}.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            block = sets.setdefault(row["workload"], [])
            assert int(row["pair"]) == len(block) + 1
            block.append((float(row["base_ms"]), float(row["patch_ms"])))
    return sets


SETS = {n: samples(n) for n in STUDIES}


def write(name, content):
    dest = ROOT / name
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def path_for(lang, page):
    return ("ko/" if lang else "") + page


def num_fmt(v):
    return f"{v:.2f}" if v >= 1 else f"{v:.3f}"


def summary(n, key=None):
    before, after = (median(a) for a in zip(*SETS[n][key or STUDIES[n]["case"]]))
    factor = 1000 if max(before, after) < 0.1 else 1
    return (
        num_fmt(before * factor),
        num_fmt(after * factor),
        "µs" if factor == 1000 else "ms",
    )


def pointer():
    return (
        '<svg class="arrow" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" '
        'fill="none" stroke="currentColor" stroke-width="1.7">'
        '<path d="M3 12H21M13 4l8 8-8 8"/></svg>'
    )


class Page:
    def __init__(self, lang, current):
        self.lang = lang
        self.code = ("en", "ko")[lang]
        self.current = current
        self.folder = path_for(lang, current)
        self.root = "../" * self.folder.count("/")
        self.home = self.root + path_for(lang, "")

    def t(self, en, ko):
        return (en, ko)[self.lang]

    def shell(self, title, description, content, scripts=(), section="notes"):
        t = self.t
        page = self.current
        eng, kor = (path_for(i, page) for i in (0, 1))
        other = self.root + (eng if self.lang else kor)
        transl = (
            f'<a class="lang" lang="{t("ko", "en")}" href="{other}index.html" '
            f'hreflang="{t("ko", "en")}">{t("한국어", "English")}</a>'
        )
        nav = ""
        for href, key, name in [
            ("index.html#notes", "notes", t("Research", "연구 기록")),
            ("index.html#tools", "tools", t("Tools", "도구")),
            ("compare/index.html", "compare", t("Compare", "성능 비교")),
        ]:
            active = ' aria-current="page"' if key == section and page else ""
            nav += f'<a{active} href="{self.home}{href}">{name}</a>'
        js = "".join(
            f'<script defer src="{self.root}assets/{file}.js"></script>'
            for file in scripts
        )
        title, description = escape(title), escape(description)
        logo = (
            f'<img src="{self.root}assets/plum.svg" alt="" width="32" height="36">Plum'
        )
        git = f'<a class="external" href="{GIT}">GitHub {pointer()}</a>'
        foot = t("Open-source research by Plum", "Plum의 오픈소스 연구 기록")
        return f"""<!doctype html>
<html lang="{self.code}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' data: blob:; style-src 'self'; font-src 'self'; script-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#faf9f5">
<meta name="referrer" content="no-referrer">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{SITE}{self.folder}">
<link rel="alternate" hreflang="en" href="{SITE}{eng}">
<link rel="alternate" hreflang="ko" href="{SITE}{kor}">
<link rel="alternate" hreflang="x-default" href="{SITE}{eng}">
<link rel="alternate" type="application/atom+xml" title="Plum" href="{self.home}feed.xml">
<meta property="og:type" content="{"article" if page.startswith("notes/") else "website"}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{SITE}{self.folder}">
<meta property="og:image" content="{SITE}assets/cover-{self.code}.png">
<meta property="og:image:alt" content="{t("A drawing of 59 polylines from the ezdxf experiment", "ezdxf 실험에 쓰인 폴리선 59개의 지도")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{self.root}assets/plum.svg">
<link rel="stylesheet" href="{self.root}assets/site.css">
{js}
</head>
<body>
<a class="skip" href="#main">{t("Skip to content", "본문 바로가기")}</a>
<header class="shell"><a class="brand" href="{self.home}index.html">{logo}</a>
<nav aria-label="{t("Main", "주 메뉴")}">{nav}</nav>
<div class="switch">{transl}{git}</div></header>
<main id="main" class="shell">{content}</main>
<footer class="shell"><div><strong>Plum</strong> {foot}</div>
<div><a href="{self.home}feed.xml">Atom</a><a href="{GIT}/plumspace.github.io">{t("Source", "소스 코드")}</a>{git}</div></footer>
</body>
</html>"""

    def state(self, n):
        status = STUDIES[n]["state"]
        return (
            self.t("Merged", "병합")
            if status == "merged"
            else self.t("Open", "검토 중")
            if status == "open"
            else self.t("Closed", "종료")
        )

    def note(self, n):
        return f"{self.home}notes/{STUDIES[n]['slug']}/index.html"
