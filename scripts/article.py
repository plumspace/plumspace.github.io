from html import escape

from labels import label
from layout import AS_OF, DATA, SETS, SOURCES, STUDIES, pointer, summary


def results(p):
    t = p.t
    rows = ""
    for k, title in [
        ("base", t("Before", "변경 전")),
        ("patch", t("After", "변경 후")),
    ]:
        cells = "".join(
            f'<td id="{k}-{v}"></td>' for v in ["n", "med", "mad", "min", "max"]
        )
        rows += f'<tr><th scope="row">{title}</th>{cells}</tr>'
    return f"""
<div id="results" hidden>
<div class="metrics" aria-live="polite" aria-atomic="true">
<p id="headline"></p><strong id="delta"></strong><span id="medians"></span></div>
<figure><div id="plot"></div><figcaption id="plot-info"></figcaption></figure>
<p id="pair-note"></p>
<div class="scroll-table" tabindex="0" aria-label="{t("Timing summary", "측정 요약")}" role="region">
<table>
<caption>{t("Durations in ", "시간 단위 ")}<span id="unit"></span></caption>
<thead><tr><th scope="col">{t("Version", "버전")}</th><th scope="col">n</th><th scope="col">{t("Median", "중앙값")}</th><th scope="col">MAD</th>
<th scope="col">{t("Min", "최소")}</th><th scope="col">{t("Max", "최대")}</th></tr></thead>
<tbody>{rows}</tbody></table>
</div>
<p class="micro">{t("MAD measures the median distance from the median. A small difference can fall within normal timing noise.", "MAD는 각 값이 중앙값에서 얼마나 떨어졌는지 나타내는 거리의 중앙값입니다. 작은 차이는 측정 오차일 수 있습니다.")}</p>
<div class="exports no-print">
<button id="copy-md" type="button">{t("Copy Markdown", "마크다운 복사")}</button>
<button id="save-svg" type="button">{t("Save chart", "그래프 저장")} ↓</button>
<button id="save-csv" type="button">{t("Save CSV", "CSV 저장")} ↓</button></div>
<p id="notice" role="status"></p>
<textarea id="manual-copy" readonly hidden aria-label="{t("Copy Markdown", "마크다운 복사")}"></textarea>
</div>"""


def article(p, n):
    lang, t = p.lang, p.t
    detail = STUDIES[n]
    source = SOURCES[n]
    title = detail["title"][lang]
    a, b, unit = summary(n)
    cases = SETS[n]
    options = ""
    default = detail["case"]
    for key in [default] + [k for k in cases if k != default]:
        options += f'<option value="{key}">{escape(label(n, key, lang))}</option>'
    related = detail["related"]
    idx = list(STUDIES).index(n)
    other = list(STUDIES)[(idx + 1) % len(STUDIES)]
    raw = p.root + "data/" + str(n) + ".csv"
    description = detail["intro"][lang]
    text = t("Source & reproduction", "원자료와 재현 방법")
    data = (DATA / f"{n}.csv").read_text(encoding="utf-8")
    html = f"""
<article class="study">
<div class="crumbs"><a href="{p.home}index.html#notes">← {t("Research notes", "연구 기록")}</a><time datetime="{source["date"]}">{source["date"]}</time></div>
<div class="paper-head">
<p class="eyebrow"><a href="{source["pr"]}">{detail["name"]} #{n}</a><span>/</span>{p.state(n)} <small>({AS_OF})</small></p>
<h1>{title}</h1><p class="deck">{description}</p>
</div>
<div class="columns">
<section class="prose" aria-label="{t("Experiment", "실험 내용")}">
<h2>{t("The change", "바꾼 부분")}</h2><p>{detail["story"][lang]}</p>
<h2>{t("Where it stops helping", "효과가 작아지는 조건")}</h2><p>{detail["limit"][lang]}</p>
<h2>{t("How I measured", "측정 방법")}</h2><p>{detail["method"][lang]}</p>
<p class="micro">Windows x64 · {detail["runtime"]}</p>
<ul class="references">
<li><a href="{source["pr"]}">{t("Pull request", "코드 변경")} #{n} ↗</a></li>
<li><a href="{source["evidence"]}">{text} ↗</a></li>
<li><a href="{related[0]}">{related[1 + lang]} ↗</a></li>
<li><a download href="{raw}">{t("All workloads", "전체 측정값")} · CSV ↓</a></li>
</ul>
</section>
<section class="report" aria-label="{t("Measurements", "측정 결과")}">
<label for="case">{t("Workload", "입력 조건")} <span>({len(cases)})</span></label>
<select id="case">{options}</select>
<noscript><p>{a} → {b} {unit}. <a href="{raw}">CSV ↓</a></p></noscript>
{results(p)}
<template id="raw">{escape(data)}</template>
</section>
</div>
<div class="read-next"><p>{t("Next note", "다음 연구")} · {STUDIES[other]["name"]}</p>
<a href="{p.note(other)}">{STUDIES[other]["title"][lang]} {pointer()}</a></div></article>"""
    return p.shell(
        describe(detail["name"], title),
        description,
        html,
        ("metrics", "chart", "study"),
    )


def describe(name, title):
    return name + " · " + title + " · Plum"
