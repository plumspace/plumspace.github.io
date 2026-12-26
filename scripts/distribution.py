"""Portable tool, bilingual Atom feeds and a public sitemap."""

import base64
import re
from hashlib import sha256
from html import escape
from xml.etree import ElementTree

from layout import AS_OF, GIT, ROOT, SITE, SOURCES, STUDIES, Page, path_for, write


def inline_asset(name):
    return base64.b64encode((ROOT / "assets" / name).read_bytes()).decode("ascii")


def digest(code):
    return (
        "'sha256-"
        + base64.b64encode(sha256(code.encode()).digest()).decode("ascii")
        + "'"
    )


def portable(p, body):
    t = p.t
    css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
    css = re.sub(
        r"url\(([a-z-]+\.woff2)\)",
        lambda m: "url(data:font/woff2;base64," + inline_asset(m[1]) + ")",
        css,
    )
    css += "\nheader{display:flex;justify-content:space-between}header small{color:var(--accent);font-size:15px}"
    scripts = "\n;\n".join(
        (ROOT / "assets" / (name + ".js")).read_text(encoding="utf-8")
        for name in ["metrics", "chart", "bench"]
    )
    icon = "data:image/svg+xml;base64," + inline_asset("plum.svg")
    content = body.split('<main id="main" class="shell">')[1].split("</main>")[0]
    content = re.sub(r'<div class="download-links">.*?</div>', "", content, flags=re.DOTALL)
    licenses = "\n".join(
        (ROOT / "assets" / (name + "-license.txt")).read_text(encoding="utf-8")
        for name in ["instrument", "newsreader", "pretendard"]
    )
    if (ROOT / "LICENSE").exists():
        licenses += "\n" + (ROOT / "LICENSE").read_text(encoding="utf-8")
    return f"""<!doctype html>
<html lang="{p.code}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src {digest(css)}; font-src data:; script-src {digest(scripts)}; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Plum Bench · {t("Offline", "오프라인")}</title><link rel="icon" href="{icon}">
<style>{css}</style>
</head><body>
<header class="shell"><span class="brand"><img alt="" width="32" height="36" src="{icon}">Plum</span>
<small>{t("Offline edition", "오프라인 버전")}</small></header>
<main id="main" class="shell">{content}</main>
<footer class="shell"><span>Plum Bench · {t("All calculations run on this device.", "모든 계산은 이 기기에서 실행됩니다.")}</span>
<details><summary>{t("Licenses", "라이선스")}</summary><p>{escape(licenses).replace(chr(10), "<br>")}</p></details></footer>
<script>{scripts}</script>
</body></html>"""


def feed(lang):
    p = Page(lang, "")
    base = SITE + p.folder
    entries = []
    for k, s in STUDIES.items():
        url = base + "notes/" + s["slug"] + "/"
        headline = escape(s["name"] + " · " + s["title"][lang])
        entries.append(f"""<entry><title>{headline}</title><id>{url}</id>
<link href="{url}"/><updated>{SOURCES[k]["date"]}T00:00:00+09:00</updated>
<summary>{escape(s["intro"][lang])}</summary></entry>""")
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{p.code}">
<title>Plum · {p.t("Open-source field notes", "오픈소스 연구 노트")}</title>
<id>{base}</id><updated>{AS_OF}T00:00:00+09:00</updated>
<link href="{base}"/><link rel="self" href="{base}feed.xml"/>
<author><name>Plum</name><uri>{GIT}</uri></author>
{chr(10).join(entries)}
</feed>"""
    ElementTree.fromstring(xml)
    return xml


def site_map():
    entries = []
    for lang in [0, 1]:
        for slug in ["", "compare/"] + [
            "notes/" + item["slug"] + "/" for item in STUDIES.values()
        ]:
            entries.append(f"<url><loc>{SITE}{path_for(lang, slug)}</loc></url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>"
    )
    ElementTree.fromstring(xml)
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml")
