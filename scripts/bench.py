from article import results
from layout import SETS, pointer


def compare(p):
    t = p.t
    sample = "\n".join(f"{a},{b}" for a, b in SETS[1584]["rebuild"])
    title = t("Compare your timings.", "측정 결과 비교")
    tagline = t(
        "Paste times from two versions. Export a chart or a Markdown table for your pull request. Your data stays in this tab.",
        "코드 변경 전후의 시간을 붙여 넣고 PR에 쓸 그래프와 마크다운 표를 만드세요. 측정값은 이 탭에서만 처리합니다.",
    )
    html = f"""
<section class="bench">
<div class="bench-top"><p class="eyebrow">Plum Bench</p>
<h1>{title}</h1><p class="deck">{tagline}</p>
<div class="download-links"><a href="{p.home}guide.html">{t("Walk through an example", "예제로 배우기")} {pointer()}</a>
<a download href="plum-bench.html">{t("Download for offline use", "오프라인 버전")} ↓</a></div></div>
<div class="columns">
<div class="input-box">
<div class="top-line">
<label for="timings">{t("Before, after", "변경 전, 변경 후")}</label>
<div class="unit"><label for="scale">{t("Unit", "단위")}</label>
<select id="scale"><option>ns</option><option>µs</option><option selected>ms</option><option>s</option></select></div></div>
<textarea id="timings" spellcheck="false" autocomplete="off" aria-describedby="format" placeholder="8.12, 4.27&#10;7.89, 4.62&#10;7.93, 4.45"></textarea>
<template id="sample">{sample}</template>
<div class="actions">
<button type="button" id="sample-load">{t("Try real data", "실험값 불러오기")}</button>
<button type="button" id="upload">{t("Open a file", "파일 열기")}</button>
<input id="file-chooser" type="file" hidden accept=".txt,.csv,.tsv,.json,text/plain,text/csv,application/json">
<button type="button" id="reset">{t("Clear", "지우기")}</button>
</div>
<p class="micro" id="format">{t("One pair per line, separated by a comma, tab or space. Two to 20,000 rows. Also accepts a hyperfine JSON export with two commands in seconds.", "한 줄에 한 쌍씩 쉼표, 탭, 공백으로 구분해 2~20,000행을 입력하세요. 명령 두 개를 초 단위로 측정한 hyperfine JSON도 열 수 있습니다.")}</p>
<label class="pair-check"><input type="checkbox" id="paired" checked> {t("Each row is a matched pair", "각 행은 같은 조건에서 잰 한 쌍입니다")}</label>
<button id="compare" class="solid" type="button">{t("Compare", "비교하기")} {pointer()}</button>
<p id="error" role="alert"></p>
<noscript>{t("Enable JavaScript for local analysis.", "로컬 분석을 사용하려면 자바스크립트를 켜세요.")}</noscript>
</div>
<section class="report" aria-label="{t("Comparison", "비교 결과")}" id="output" tabindex="-1">
<div id="waiting">
<svg viewBox="0 0 370 118" width="370" height="118" aria-hidden="true">
<defs><pattern id="dots" patternUnits="userSpaceOnUse" width="13" height="13"><circle cx="6.5" cy="6.5" r="1.25" fill="#b8b0c6"/></pattern></defs>
<path d="M0 0H370V118H0Z" fill="url(#dots)"/>
<path d="M240 4V48M110 69V113" stroke="#5829b1" stroke-width="2"/>
<g fill="#25212d"><circle r="4" cx="198" cy="25"/><circle r="4" cx="225" cy="25"/><circle r="4" cx="240" cy="25"/><circle r="4" cx="255" cy="25"/><circle r="4" cx="282" cy="25"/></g>
<g fill="#5829b1"><circle r="4" cx="80" cy="90"/><circle r="4" cx="98" cy="90"/><circle r="4" cx="110" cy="90"/><circle r="4" cx="126" cy="90"/><circle r="4" cx="150" cy="90"/></g>
</svg>
<h2>{t("No timings yet", "측정값을 기다리고 있어요")}</h2>
<p>{t("Try the 24 pairs from the map experiment to see where your own results will appear.", "지도 실험에서 얻은 24쌍으로 먼저 사용해 보세요.")}</p>
<button type="button" id="sample-run">{t("Compare the map data", "지도 실험 비교하기")} {pointer()}</button>
</div>
<p class="micro" id="origin" hidden></p>
{results(p)}
</section>
</div>
<section class="how">
<h2>{t("Reading the result", "결과 읽기")}</h2>
<div><p>{t("The percentage compares the two medians. A negative value means the second version took less time. A median of individual speedups can give a different answer.", "변화율은 두 중앙값을 비교한 값입니다. 음수면 변경 후에 시간이 줄었다는 뜻입니다. 각 쌍의 속도 변화를 먼저 구한 뒤 중앙값을 취하면 결과가 다를 수 있습니다.")}</p>
<p>{t("If you ran each version separately, uncheck the pairing option. Only match samples taken under comparable conditions, for example alternating the order after warm-up. The chart is descriptive and cannot establish significance.", "각 버전을 따로 쟀다면 짝짓기 옵션을 해제하세요. 예열 후 순서를 바꿔 가며 측정하는 등 조건을 맞췄을 때만 짝을 지으세요. 차트만으로 통계적으로 유의한 차이인지 판단할 수 없습니다.")}</p></div>
</section>
</section>"""
    return p.shell(
        "Plum Bench · " + title, tagline, html, ("metrics", "chart", "bench"), "compare"
    )
