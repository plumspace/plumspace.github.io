from __future__ import annotations

import json

from layout import (
    DATA,
    GIT,
    SITE,
    SOURCES,
    STUDIES,
    pointer,
    summary,
)


def make_map(p):
    shapes = json.loads((DATA / "lines.json").read_text(encoding="utf-8"))
    t = p.t
    paths, starts = [], []
    for shape in shapes:
        points = shape["points"]
        d = (
            "M"
            + " ".join(f"{x},{y}" for x, y in points)
            + ("Z" if shape["closed"] else "")
        )
        paths.append(f'<path d="{d}"/>')
        x, y = points[0]
        starts.append(f'<circle cx="{x}" cy="{y}" r="5.2"/>')
    return f"""
<figure class="drawing" data-kind="points">
<svg class="map" viewBox="-36 -35 1072 741" role="img" aria-labelledby="map-name map-desc" width="1000" height="692">
<title id="map-name">{t("The 59 polylines in usa.dxf", "usa.dxf 파일의 폴리선 59개")}</title>
<desc id="map-desc">{t("Before the change, the same format was parsed at every vertex. After the change it was parsed once at the start of each line. Some starts overlap.", "변경 전에는 점마다 좌표 형식을 읽었습니다. 변경 후에는 선이 시작할 때만 읽습니다. 일부 시작점은 겹칩니다.")}</desc>
<defs>
<pattern id="grid" width="52" height="52" patternUnits="userSpaceOnUse">
<path d="M0 52V0H52" fill="none" stroke="#dfdbeb" stroke-width="1.3"/></pattern>
<pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(32)">
<path d="M0 0V9" fill="none" stroke="#d8cdf6" stroke-width="2"/></pattern>
<marker id="point" viewBox="0 0 8 8" refX="4" refY="4" markerUnits="userSpaceOnUse" markerWidth="7" markerHeight="7">
<circle r="3.1" cx="4" cy="4" fill="#5526a9"/></marker></defs>
<rect x="-36" y="-35" width="1072" height="741" fill="url(#grid)"/>
<g stroke="#756e8d" stroke-width="1.5"><path d="M-33 -19h26m-13-13v26M1007 -19h26m-13-13v26M-33 689h26m-13-13v26M1007 689h26m-13-13v26"/></g>
<g class="outlines" fill="url(#hatch)" stroke="#6532bc" stroke-width="1.9" stroke-linejoin="round">{"".join(paths)}</g>
<g class="starts" fill="#5227aa" stroke="#faf9f5" stroke-width="1.2">{"".join(starts)}</g>
</svg>
<figcaption>
<div class="map-controls" role="group" aria-label="{t("Where the format is read", "형식을 읽는 위치")}">
<button type="button" data-kind="points" aria-pressed="true">{t("Before", "변경 전")}</button>
<button type="button" data-kind="lines" aria-pressed="false">{t("After", "변경 후")}</button>
</div>
<span aria-live="polite" class="map-caption">{t("5,650 format reads", "형식 해석 5,650회")}</span>
<a class="file" href="https://github.com/mozman/ezdxf/blob/43c7cd229438c59fb7ce5516283a25af81399e87/examples/addons/drawing/data/usa.dxf">usa.dxf {pointer()}</a>
</figcaption></figure>"""


def home(p):
    t, lang = p.t, p.lang
    note = STUDIES[1584]
    title = note["title"][lang].replace("5,650", "<em>5,650</em>")
    rows = ""
    for n, item in STUDIES.items():
        source = SOURCES[n]
        a, b, unit = summary(n)
        rows += f"""<li data-state="{item["state"]}" data-runtime="{"python" if "Python" in item["runtime"] else "javascript"}">
<a href="{p.note(n)}"><span class="index-project">{item["name"]}</span>
<span class="index-title">{item["title"][lang]}</span>
<span class="index-timing">{a} → {b} {unit}</span><span class="index-state {item["state"]}">{p.state(n)}</span>
<time datetime="{source["date"]}">{source["date"][5:].replace("-", ".")}</time>{pointer()}</a></li>"""
    filters = "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{text}</button>'
        for key, text in [
            ("all", t("All", "전체")),
            ("merged", t("Merged", "병합")),
            ("python", "Python"),
            ("javascript", "JavaScript"),
        ]
    )
    sample = "guide-ko.html" if lang else "guide.html"
    content = f"""
<section class="feature">
<div class="lead"><p class="eyebrow">{t("Plum’s field notes", "Plum의 연구 노트")}<span> / </span> ezdxf #1584</p>
<h1>{title}</h1>
<p class="deck">{note["intro"][lang]}</p>
<a class="primary" href="{p.note(1584)}">{t("Read the experiment", "실험 결과 보기")} {pointer()}</a></div>
{make_map(p)}
</section>
<section id="notes" aria-labelledby="notes-title">
<div class="section-head"><h2 id="notes-title">{t("Research notes", "연구 기록")} <sup id="shown" aria-live="polite">{len(STUDIES):02}</sup></h2>
<div role="group" class="filters" aria-label="{t("Filter notes", "연구 필터")}">{filters}</div></div>
<div class="index-hdr"><span>{t("Project", "프로젝트")}</span><span>{t("Question", "연구 질문")}</span><span>{t("Median time", "시간 중앙값")}</span>
<span>{t("Pull request", "기여 상태")}</span><span>2026</span></div>
<ul class="index">{rows}</ul>
<p class="note-meta">{t("Each row shows one workload. Open a note for controls and raw samples. PR status checked on 26 Dec 2026.", "각 행은 대표 입력 한 건입니다. 제목을 누르면 대조 조건과 원자료를 볼 수 있습니다. PR 상태는 2026년 12월 26일 기준입니다.")}</p>
</section>
<section id="tools" aria-labelledby="tools-title">
<div class="section-head"><h2 id="tools-title">{t("Tools", "도구")}</h2></div>
<div class="tool-entry">
<h3><a href="{p.home}compare/index.html">Plum Bench {pointer()}</a></h3>
<p>{t("Paste two columns of timings. Check the spread, then export the plot and a Markdown table for your pull request.", "전후 측정값 두 열을 붙여 넣고 분포를 살펴보세요. 그래프와 PR용 마크다운 표를 내보낼 수 있습니다.")}</p>
<div><a href="{p.home}compare/index.html">{t("Compare timings", "성능 비교")}</a>
<a href="{p.home}guide.html">{t("Try the walkthrough", "사용 예제")}</a></div></div>
<div class="tool-entry">
<h3><a class="external" href="{SITE}plum-steps/">Plum Steps {pointer()}</a></h3>
<p>{t("Turn a screen recording into a clickable guide. Share one HTML file that readers can open offline and edit again.", "화면 녹화를 클릭하며 따라 할 수 있는 가이드로 만듭니다. 공유한 HTML 파일 하나로 오프라인에서 보고 다시 편집할 수 있습니다.")}</p>
<div><a href="{SITE}plum-steps/{sample}">{t("Take the tour", "사용법")}</a><a href="{GIT}/plum-steps">GitHub</a></div></div>
<div class="tool-entry">
<h3><a class="external" href="{GIT}/zipstage-check">zipstage-check {pointer()}</a></h3>
<p>{t("Compare a release ZIP with a staging folder before shipping. Run the check locally or in GitHub Actions.", "배포용 ZIP에 파일이 빠지거나 잘못 들어갔는지 원본 폴더와 대조합니다. 로컬과 GitHub Actions에서 실행할 수 있습니다.")}</p>
<div><a href="{GIT}/zipstage-check/blob/main/{t("README.md", "README.ko.md")}">{t("Usage", "사용법")}</a><a href="{GIT}/zipstage-check/tree/main/benchmarks">{t("Benchmarks", "실험")}</a></div></div>
</section>"""
    return p.shell(
        t("Plum · Open-source field notes", "Plum · 오픈소스 연구 노트"),
        t(
            "Experiments in open-source software. Follow the change from a measured bottleneck to a pull request, including the cases that got slower.",
            "오픈소스에서 찾은 병목과 수정한 코드, 전후 측정값을 공개합니다. 더 느려진 조건도 함께 볼 수 있습니다.",
        ),
        content,
        ["home"],
    )
