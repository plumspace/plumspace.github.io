# Plum · 오픈소스 연구 노트

[연구 노트 열기](https://plumspace.github.io/ko/) · [성능 비교](https://plumspace.github.io/ko/compare/) · [English](README.md)

오픈소스에서 발견한 반복 작업을 줄이고 결과를 기록합니다. 연구 글에서 입력 조건을 바꾸면 측정값 하나하나와 중앙값, 편차를 확인할 수 있습니다. 각 실험에는 원본 프로젝트의 PR과 측정에 쓴 코드가 연결돼 있습니다.

[![지도 실험](assets/cover-ko.png)](https://plumspace.github.io/ko/notes/ezdxf-format/)

## Plum Bench 사용법

[브라우저에서 열거나](https://plumspace.github.io/ko/compare/) [HTML 파일 하나를 내려받으세요](https://github.com/plumspace/plumspace.github.io/raw/refs/heads/main/ko/compare/plum-bench.html). 인터넷 연결을 끊어도 계산할 수 있습니다. 측정값을 서버로 보내거나 분석 도구로 수집하지 않습니다.

1. 변경 전과 변경 후에 걸린 시간을 두 열로 붙여 넣고 단위를 고릅니다. 첫 줄이 `base_ms,patch_ms`인 CSV는 자동으로 밀리초를 사용합니다.
2. 각 행을 같은 조건에서 짝지어 쟀을 때만 체크를 유지합니다. hyperfine에서 명령 두 개를 측정한 JSON도 열 수 있습니다. 이때는 초 단위로 읽고 두 집단을 독립적으로 비교합니다. 보고서에는 명령 이름이 들어가지 않습니다.
3. 분포를 살핀 뒤 Markdown 표를 복사하거나 SVG 그래프를 저장합니다. 쌍별 비교에서는 원자료도 밀리초 단위 CSV로 저장할 수 있습니다.

```csv
base_ms,patch_ms
7.81625,4.48005
8.1613,4.43355
8.66545,4.95085
```

[지도 실험](data/1584.csv)에서 앞의 세 쌍만 가져왔습니다. 내장 예제는 24쌍 전체를 씁니다. [Plum Steps](https://github.com/plumspace/plum-steps)로 만든 [8단계 사용 예제](https://plumspace.github.io/ko/guide.html)에서 실제 과정을 따라 해 볼 수 있습니다.

## 결과 읽기

변화율은 두 중앙값의 차이를 변경 전 중앙값으로 나눈 백분율입니다. 음수면 시간이 줄었다는 뜻입니다. MAD는 각 측정값과 중앙값 사이 거리의 중앙값입니다. 점 하나가 측정값 한 개이고, 값이 가까우면 세로로 쌓습니다. 표본이 100개를 넘는 계열은 시간대별로 묶어 그립니다. 계산에는 반올림 전 전체 측정값을 씁니다.

이 결과만으로 통계적으로 유의한 차이인지는 판단할 수 없습니다. 입력은 한 줄에 양수 두 개씩 쉼표, 탭, 공백으로 나눕니다. 소수점은 점을 쓰고 천 단위 구분자는 생략합니다. 버전마다 2~20,000개, 파일은 1.5MB, 각 값은 10⁻¹²~10¹⁵ms 범위입니다.

## 직접 실행하기

`ko/index.html`을 바로 열 수 있습니다. Python 3.11 이상으로 HTML을 다시 만들고 Node.js 22 이상으로 계산을 검사할 수 있습니다.

```sh
python3 scripts/build.py
node --test tests/metrics.test.mjs
```

공개 원자료부터 다시 읽으려면 빌드 전에 `python3 scripts/refresh.py`를 실행합니다. [고정된 커밋의 측정값](data/sources.json)을 읽고 도면 파일의 체크섬을 확인합니다. 벤치마크를 직접 다시 실행하는 법은 각 연구 글의 재현 링크를 참고하세요. 브라우저 검사와 가이드 생성 방법은 [영문 안내](README.md)에 있습니다.

PR 상태는 글에 적힌 확인일 기준입니다. [한국어 피드](https://plumspace.github.io/ko/feed.xml) · [English feed](https://plumspace.github.io/feed.xml)

사이트 코드와 직접 만든 예제에는 [MIT 라이선스](LICENSE)가 적용됩니다. 지도는 ezdxf의 [usa.dxf](https://github.com/mozman/ezdxf/blob/43c7cd229438c59fb7ce5516283a25af81399e87/examples/addons/drawing/data/usa.dxf)를 [MIT 조건](assets/ezdxf-license.txt)에 따라 재구성했습니다. 글꼴별 라이선스는 [Instrument Sans](assets/instrument-license.txt), [Newsreader](assets/newsreader-license.txt), [Pretendard](assets/pretendard-license.txt)에서 확인할 수 있습니다. 도구 개발과 측정값 분석, 한영 글 작성에 OpenAI Codex를 사용했습니다.
