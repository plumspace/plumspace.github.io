# Plum · Open-source field notes

[Open the research notebook](https://plumspace.github.io/) · [Compare timings](https://plumspace.github.io/compare/) · [한국어](README.ko.md)

I keep small, reproducible experiments here. Pick a workload to see individual timings, the median, the spread and the trade-offs. Every article links to a pull request and the pinned report used for the measurements.

[![The map experiment](assets/cover-en.png)](https://plumspace.github.io/notes/ezdxf-format/)

## Plum Bench

[Open the tool](https://plumspace.github.io/compare/) or [download the self-contained HTML file](https://github.com/plumspace/plumspace.github.io/raw/refs/heads/main/compare/plum-bench.html). No account, server or analytics. You can disconnect from the network before opening the downloaded file.

1. Paste two columns of elapsed times, before and after. Choose the unit. A CSV with `base_ms,patch_ms` uses milliseconds automatically.
2. Leave pairing enabled only if each row is a matched observation. A two-command hyperfine JSON export uses seconds and compares the two series independently. Command names are omitted from the report.
3. Inspect the timings and copy a Markdown table or save the chart as SVG. A paired comparison also exports CSV in milliseconds.

```csv
base_ms,patch_ms
7.81625,4.48005
8.1613,4.43355
8.66545,4.95085
```

These are the first three pairs in [the map workload](data/1584.csv). The built-in example uses all 24. [Follow the eight-step walkthrough](https://plumspace.github.io/guide.html), made with [Plum Steps](https://github.com/plumspace/plum-steps).

### Interpretation

The percentage is 100 × (median after − median before) / median before. Negative means less elapsed time. MAD is the median absolute deviation from the series median. A dot represents one timing, with vertical stacking for nearby values. Series with over 100 observations are binned for display. Calculations use the full, unrounded samples.

Results describe the supplied workloads. No significance test or causal inference is implied. An unpaired comparison can have different sample sizes with hyperfine. For text, use one positive pair per line, without thousands separators. The tool accepts 2–20,000 observations per version, files up to 1.5 MB and durations from 10⁻¹² to 10¹⁵ ms. Arbitrary CSV dialects and decimal commas are unsupported.

## Reproduce the site

Open `index.html` or `ko/index.html` directly. Runtime scripts and fonts are local. Python 3.11+ can rebuild the site from the committed CSV files and normalized map geometry. Node.js 22+ can run the arithmetic tests with no dependencies.

```sh
python3 scripts/build.py
node --test tests/metrics.test.mjs
```

To re-extract the published samples, run `python3 scripts/refresh.py` before the build. It reads [pinned GitHub sources](data/sources.json) and verifies the drawing digest. It does not run upstream code. Follow each linked report for instructions to rerun its benchmark.

Browser tests, social previews and the walkthrough require Playwright. The guide generator takes a local copy of [plum-steps.mjs from v1.1.0](https://github.com/plumspace/plum-steps/releases/download/v1.1.0/plum-steps.mjs).

```sh
npm ci --ignore-scripts
npx playwright install chromium firefox webkit
npm run covers
npm run guide -- ./plum-steps.mjs
npm run test:browser
```

Pull request status is a dated snapshot. Article texts and case labels live in `scripts/studies.py` and `scripts/labels.py`. Generated files are committed for a static GitHub Pages deployment. [English feed](https://plumspace.github.io/feed.xml) · [한국어 피드](https://plumspace.github.io/ko/feed.xml).

## Credits

Site code and original examples are [MIT licensed](LICENSE). The map is adapted from [usa.dxf in ezdxf](https://github.com/mozman/ezdxf/blob/43c7cd229438c59fb7ce5516283a25af81399e87/examples/addons/drawing/data/usa.dxf) under [its MIT license](assets/ezdxf-license.txt). [Instrument Sans](assets/instrument-license.txt), [Newsreader](assets/newsreader-license.txt) and [Pretendard](assets/pretendard-license.txt) are distributed under the SIL Open Font License. Upstream projects retain their own licenses.

I used OpenAI Codex to help develop the tools, analyze the measurements and prepare the bilingual notes.
