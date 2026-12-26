"""Short bilingual accounts of each experiment, reviewed against the pinned reports."""

from __future__ import annotations

# The launch feature stays fixed when new studies are added.
STUDIES = {
    10788: {
        "slug": "leaflet-clipping",
        "name": "Leaflet",
        "state": "open",
        "case": "chromium-svg_fit",
        "runtime": "Leaflet 2.0.0-beta.6 · Chromium 161 / Firefox 162 / WebKit 27.2",
        "title": (
            "Why clip a line that already fits?",
            "화면 안에 있는 선도 잘라야 할까?",
        ),
        "intro": (
            "I moved the map 16 pixels. All 52,778 points on Leaflet’s example route stayed inside the drawing area. The renderer still checked every segment for clipping.",
            "지도를 16픽셀 옮겨도 예제 경로의 점 52,778개가 모두 그리기 영역 안에 남았습니다. 그런데도 Leaflet은 선분을 하나씩 보며 경계에 걸치는지 확인했습니다.",
        ),
        "story": (
            "Leaflet already knows the smallest rectangle that contains the projected route. When that rectangle fits, so does every segment. I reused the points and put the lines with at least two points in a separate list. Simplifying that list leaves the original vertices available for the next move. Over 20 pans, the number of segment checks fell from 1,055,540 to zero.",
            "Leaflet은 경로 전체를 감싸는 가장 작은 사각형을 이미 계산해 둡니다. 사각형이 통째로 들어오면 선분도 모두 들어옵니다. 이때는 점이 두 개 이상인 선만 별도 목록에 담았습니다. 목록에서 선을 단순화해도 다음 이동에 쓸 원본 좌표는 그대로입니다. 지도를 20번 옮기는 동안 선분 검사 횟수가 1,055,540회에서 0회로 줄었습니다.",
        ),
        "limit": (
            "Zoom in one level and the route crosses the edge. Both versions then made all 1,055,540 checks. Short lines showed little benefit. With 512 separate two-point layers in WebKit, the median rose by 0.036 ms, less than the 0.125 ms median absolute deviation.",
            "한 단계 확대해 경로가 경계에 걸리면 두 버전 모두 1,055,540회를 검사했습니다. 짧은 선에서는 효과가 작았습니다. WebKit에서 두 점짜리 선 512개를 따로 그리면 중앙값이 0.036ms 늘었습니다. 양쪽 모두 중앙 절대 편차가 0.125ms라 이 차이보다 컸습니다.",
        ),
        "method": (
            "I measured synchronous pan calls on a 960 × 640 map without tile requests or animation. On the fully visible route, all 216 pairs across three browsers and two renderers took less time. I compared 4,500 geometry cases per browser and 48 screen captures. The timings exclude the browser’s later painting work.",
            "지도 타일 요청과 애니메이션을 끄고 960 × 640 지도에서 이동 함수가 끝날 때까지 쟀습니다. 경로 전체가 보이는 조건에서는 브라우저 세 종류와 SVG·Canvas를 조합한 216쌍 모두 시간이 줄었습니다. 브라우저마다 좌표 비교 4,500건과 총 48장의 화면도 대조했습니다. 함수가 끝난 뒤 브라우저가 그리는 시간은 제외했습니다.",
        ),
        "related": (
            "https://github.com/Leaflet/Leaflet/blob/462326d476a68b498a706c3567e362d3d96766d0/debug/vector/vector.html",
            "Leaflet’s route example · data © OpenStreetMap contributors",
            "Leaflet 경로 예제 · 지도 자료 © OpenStreetMap 기여자",
        ),
    },
    819: {
        "slug": "pyparsing-strings",
        "name": "pyparsing",
        "state": "open",
        "case": "py311-list",
        "runtime": "CPython 3.11.9 / 3.14.6 · pyparsing 3.3.5a1",
        "title": (
            "Does plain text need a second pass?",
            "따옴표 안을 꼭 두 번 읽어야 할까?",
        ),
        "intro": (
            "Parsing a list of 64 quoted lines ten times took 47,320 trips through the character decoder. Most of those characters came out exactly as they went in.",
            "따옴표로 감싼 문장 64개를 열 번 읽는 동안 문자 변환 코드가 47,320번 실행됐습니다. 대부분은 들어온 글자를 그대로 돌려줬습니다.",
        ),
        "story": (
            "The first pass already finds both ends of the string. I return the text between them if it contains no escape markers. Even when a caller chooses a custom escape character, a backslash can still start a number. The check also accounts for doubled quotes and custom whitespace mappings.",
            "첫 번째 검사에서 이미 따옴표의 시작과 끝을 알아냅니다. 그 사이에 변환할 표시가 없으면 잘라낸 문자열을 바로 돌려주도록 했습니다. 사용자가 이스케이프 문자를 바꿔도 역슬래시로 시작하는 숫자 표기는 여전히 유효합니다. 따옴표를 두 번 쓴 경우와 별도로 지정한 공백 표기도 확인합니다.",
        ),
        "limit": (
            "A long plain literal cut parsing time for a complete SELECT statement by 31.9% on Python 3.11 and 39.2% on 3.14. A short query showed no consistent gain. With backslashes in a multiline field, the decoder still ran and the median rose by 3.6% and 3.4% respectively.",
            "긴 일반 문자열을 넣은 SELECT 문 전체를 읽는 시간은 Python 3.11에서 31.9%, 3.14에서 39.2% 줄었습니다. 짧은 쿼리는 결과가 일정하지 않았습니다. 여러 줄에 걸친 본문에 역슬래시가 있으면 기존 변환도 거쳐야 해서 중앙값이 각각 3.6%, 3.4% 늘었습니다.",
        ),
        "method": (
            "I used 64 lines from the project’s change log and its example SQL parser. Each workload has 80 paired measurements per interpreter, collected in four runs with alternating order. For 58,368 inputs per interpreter, values, positions and errors matched the original.",
            "프로젝트 변경 기록에서 뽑은 문장 64개와 저장소의 SQL 예제 파서를 썼습니다. 각 조건에서 실행 순서를 바꿔 가며 네 차례에 걸쳐 버전별로 80쌍씩 측정했습니다. 버전마다 입력 58,368건의 반환값과 위치, 오류를 비교해 원본과 같음을 확인했습니다.",
        ),
        "related": (
            "https://github.com/pyparsing/pyparsing/blob/0c614e2d8a1d0d15e7b88b577dc71d0280210b0e/examples/select_parser.py",
            "The example SELECT parser",
            "실험에 쓴 SELECT 파서",
        ),
    },
    11074: {
        "slug": "pillow-palette",
        "name": "Pillow",
        "state": "open",
        "case": "chi_gif",
        "runtime": "CPython 3.11.9 · Pillow 13.1.0.dev0",
        "title": (
            "Why turn a GIF gray to change its palette?",
            "색 번호를 바꾸는데 왜 흑백 변환을 할까?",
        ),
        "intro": (
            "The first frame of chi.gif uses 30 colors. To shrink its palette, Pillow copied all 76,800 pixels and converted the copy to grayscale.",
            "chi.gif의 첫 장에 쓰인 색은 30개입니다. Pillow는 색상표를 줄이는 과정에서 픽셀 76,800개를 복사하고 복사본을 회색조로 바꿨습니다.",
        ),
        "story": (
            "Every pixel stores an index into the palette. Pillow had already computed the new number for every possible index. I passed that table directly to its pixel lookup operation. A first attempt went through a wrapper that rounded 256 integers. It slowed down a one-pixel image, so I used the existing core operation.",
            "픽셀에는 색상표에서 몇 번째 색을 쓸지가 들어 있습니다. Pillow가 새 번호 256개를 이미 계산해 둔 덕분에 이 표로 각 픽셀의 번호를 바로 바꿀 수 있었습니다. 처음 쓴 함수는 정수 256개를 다시 반올림해 한 픽셀짜리 그림에서 더 느렸습니다. 그래서 내부의 표 조회 함수를 직접 호출했습니다.",
        ),
        "limit": (
            "Remapping the indices alone took 72.7% less time. Saving the first frame with optimization enabled saved 21.7%. Reading and rewriting all 31 frames ranged from 6.7% faster to 2.8% slower. Disabling palette optimization bypasses the change.",
            "색 번호를 바꾸는 작업만 재면 시간이 72.7% 줄었고, 첫 장을 최적화해 저장하는 전체 과정은 21.7% 줄었습니다. 31장을 전부 읽고 다시 쓰면 실행에 따라 6.7% 줄거나 2.8% 늘었습니다. 색상표 최적화를 끄면 이 코드를 거치지 않습니다.",
        ),
        "method": (
            "I alternated two native builds across 66 pairs per workload. All 66 first-frame saves were faster. I compared 5,376 combinations of image mode, size, palette, transparency and index order, plus four GIF round trips. A Windows metafile test failed with the same difference on both builds.",
            "두 버전을 각각 빌드하고 실행 순서를 번갈아 조건별로 66쌍씩 쟀습니다. 첫 장을 저장하는 시간은 66쌍 모두 줄었습니다. 이미지 모드·크기·색상표·투명도·번호 순서의 조합 5,376건과 GIF 저장 후 다시 읽기 4건을 비교했습니다. 윈도우 메타파일 테스트 하나는 두 버전에서 같은 차이로 실패했습니다.",
        ),
        "related": (
            "https://github.com/python-pillow/Pillow/blob/bdb90fd209a0e2cbbb82f55c7d2edcd22a68ccdc/src/PIL/GifImagePlugin.py#L525-L582",
            "Where the GIF writer prepares the palette",
            "GIF 저장 전에 색상표를 준비하는 코드",
        ),
    },
    1584: {
        "slug": "ezdxf-format",
        "name": "ezdxf",
        "state": "merged",
        "case": "rebuild",
        "runtime": "CPython 3.11.9 · NumPy 2.4.6",
        "title": (
            "Why read the same format 5,650 times?",
            "같은 형식을 5,650번 읽어야 할까?",
        ),
        "intro": (
            "I rebuilt a map from 59 polylines. Every vertex needed coordinates, but only each line needed a format check.",
            "지도에 그려진 선 59개를 다시 만들었습니다. 좌표는 점마다 달랐지만, 좌표를 읽는 규칙은 한 선 안에서 같았습니다.",
        ),
        "story": (
            "A maintainer spotted another repeat after I batched the vertices in #1552. Every point still went through the same format parser to locate coordinates, widths and bulges. I moved that work to the first point of each nonempty call. Nothing is cached between calls. An iterator can still inspect the growing line between yields.",
            "꼭짓점을 한꺼번에 추가하도록 바꾼 #1552에서 관리자가 또 하나의 반복을 짚었습니다. 좌표와 선폭, 휨 정도가 어디에 들어 있는지 점마다 다시 찾고 있었습니다. 이제 한 번에 전달된 점 중 첫 점에서만 위치를 찾습니다. 다음 호출에는 이 정보를 남기지 않습니다. 반복자가 다음 점을 내놓기 전에 현재 선을 읽는 동작도 유지했습니다.",
        ),
        "limit": (
            "Rebuilding the lines took less time in all 24 pairs. Creating a drawing and writing it to memory saved 11.5%. Empty input took 2.0% longer. These runs already include the batching change. The percentages from the two studies cannot be added.",
            "선을 다시 만드는 시간은 24쌍 모두에서 줄었습니다. 도면을 만들어 메모리에 쓰는 과정까지 포함하면 11.5% 줄었고 빈 입력은 2.0% 더 걸렸습니다. 기준 버전에 이미 앞선 일괄 추가 변경이 들어 있어 두 실험의 단축률은 더할 수 없습니다.",
        ),
        "method": (
            "Two runs of 12 alternating pairs, with opposite starting orders. I compared the exported tags, read results and full DXF text. Both versions used the Python implementation without C extensions.",
            "시작 순서를 바꿔 두 번 실행했습니다. 매번 순서를 번갈아 12쌍을 쟀고 출력 태그와 읽어 온 값, DXF 전문을 비교했습니다. 두 버전 모두 C 확장 없이 실행했습니다.",
        ),
        "related": (
            "https://github.com/mozman/ezdxf/pull/1552#pullrequestreview-6492750219",
            "The review that led here",
            "이번 실험의 계기가 된 리뷰",
        ),
    },
    1552: {
        "slug": "ezdxf-batches",
        "name": "ezdxf",
        "state": "merged",
        "case": "geo",
        "runtime": "CPython 3.11.9 · NumPy 2.4.6",
        "title": ("How often should an array grow?", "배열을 몇 번 늘려야 할까?"),
        "intro": (
            "Converting a water boundary to DXF grew an array 5,667 times. Collecting each ring first reduced that to 193.",
            "수역 경계선을 DXF로 바꾸면서 배열을 5,667번 늘렸습니다. 고리 하나를 모아서 넣으니 193번이면 충분했습니다.",
        ),
        "story": (
            "An antenna design tool exports polygons through GeoProxy. I used the same API with ezdxf’s own water fixture. The longest ring contains 4,603 vertices. Each extension copied the rows already present. I collected the five numbers per vertex in a temporary buffer and extended the array once per ring. Iterators kept the original behavior, including the ability to inspect a partly built line.",
            "안테나 설계 도구에서 다각형을 내보낼 때 쓰는 GeoProxy를 ezdxf의 수역 자료로 시험했습니다. 가장 긴 고리에만 꼭짓점이 4,603개입니다. 점을 넣을 때마다 기존 행을 다시 복사하던 곳에서 점당 숫자 다섯 개를 임시 버퍼에 쌓고 고리마다 한 번만 배열에 추가했습니다. 반복자로 처리할 때는 작성 중인 선을 읽을 수 있게 기존 동작을 유지했습니다.",
        ),
        "limit": (
            "The buffer costs space. Peak traced allocation during conversion rose by 5,041 bytes. A single point took 3.5% longer. Including drawing creation and output reduced the saving to 34.6%. No third-party app was timed.",
            "버퍼에는 공간이 듭니다. 변환 중 추적된 최대 할당량은 5,041바이트 늘었고 점 하나에는 3.5% 더 걸렸습니다. 도면 생성과 출력까지 포함한 단축률은 34.6%였습니다. 외부 설계 앱의 실행 시간은 측정하지 않았습니다.",
        ),
        "method": (
            "I timed the Python implementation in two resident processes. Each of two runs alternated the execution order for 12 pairs after warm-up. Memory tracking ran separately.",
            "두 프로세스에서 파이썬 구현을 예열한 뒤 순서를 번갈아 12쌍씩 두 번 측정했습니다. 메모리 사용량은 따로 쟀습니다.",
        ),
        "related": (
            "https://github.com/mozman/ezdxf/blob/fa28efeb36133aadf3026b1ad9dade1741269eb9/integration_tests/mapbox-test-data/water-huge.json",
            "Water fixture",
            "수역 입력 자료",
        ),
    },
    3242: {
        "slug": "turf-neighbors",
        "name": "Turf",
        "state": "open",
        "case": "routes-normal-route1km",
        "runtime": "Node 24.24.0",
        "title": (
            "How many times can a stop join the queue?",
            "같은 정류장을 몇 번이나 대기열에 넣을까?",
        ),
        "intro": (
            "On a bus route, nearby points share many of the same neighbors. I tested what happens when each point joins the DBSCAN queue only once.",
            "버스 노선에서는 가까이 있는 점끼리 이웃이 많이 겹칩니다. DBSCAN 대기열에 각 점을 한 번씩만 넣어 봤습니다.",
        ),
        "story": (
            "The original loop appended every neighborhood, even if its members were already waiting. The patch tracks queued points and avoids some distance checks once a cluster has enough neighbors. It still inspects unassigned candidates. I kept the spatial index, distance formula and traversal order. The 1 km test uses 1,142 vertices from a bus route fixture.",
            "기존 코드는 이미 기다리는 점도 이웃 목록에 있으면 다시 넣었습니다. 대기 중인 점을 표시하고 군집을 만들 만큼 이웃이 모이면 이미 배정된 일부 점의 거리 계산을 건너뛰도록 했습니다. 아직 배정되지 않은 후보는 계속 확인합니다. 공간 색인과 거리 공식, 탐색 순서는 유지했습니다. 반경 1km 실험에는 버스 노선 좌표 1,142개를 썼습니다.",
        ),
        "limit": (
            "With the case order reversed, the 1 km route took 13.35 ms before and 6.31 ms after. For 1,200 isolated points, the two runs took 0.7% and 7.1% longer. A fully connected input can still require quadratic work.",
            "실험 순서를 뒤집어도 1km 노선은 13.35ms에서 6.31ms로 줄었습니다. 서로 떨어진 점 1,200개는 두 번의 실행에서 각각 0.7%와 7.1% 더 걸렸습니다. 모든 점이 연결된 경우 계산량은 여전히 점 개수의 제곱에 비례할 수 있습니다.",
        ),
        "method": (
            "Sixteen fresh process pairs per case order. I kept the two orders separate so changes in V8 warm-up stay visible. Queue measurements and equivalence checks ran outside the timer.",
            "각 실행 순서마다 새 프로세스 16쌍으로 측정했습니다. V8의 예열에 따른 차이가 보이도록 순서를 뒤집은 결과도 구분했습니다. 대기열 길이와 결과 일치 여부는 시간을 재는 구간 밖에서 확인했습니다.",
        ),
        "related": (
            "https://github.com/Turfjs/turf/issues/2492",
            "Clustering report",
            "군집화 성능 제보",
        ),
    },
    2780: {
        "slug": "trimesh-sections",
        "name": "Trimesh",
        "state": "open",
        "case": "cycloidal_seven_layers",
        "runtime": "CPython 3.11.9 · SciPy 1.17.1",
        "title": (
            "Why convert one graph 292 times?",
            "그래프 하나를 왜 292번 변환할까?",
        ),
        "intro": (
            "Seven cuts through a mechanical assembly produced 292 separate contours. They needed seven graph conversions.",
            "기계 조립 모델을 일곱 번 잘라 윤곽선 292개를 얻었습니다. 그래프는 일곱 번만 변환해도 됐습니다.",
        ),
        "story": (
            "Each slice produced a graph in coordinate format. Each search asked SciPy to convert it into compressed rows. I prepared the float64 matrix once per slice. The 292 searches still run in the same order, but share the prepared matrix within their slice.",
            "단면마다 좌표 목록 형태의 그래프가 만들어졌습니다. SciPy는 연결된 부분을 하나씩 찾을 때마다 행 단위로 압축한 형식으로 그래프를 바꿨습니다. 이 행렬을 단면마다 한 번 준비해 같은 단면에 있는 윤곽선이 함께 쓰도록 했습니다. 탐색 횟수 292번과 순서는 그대로입니다.",
        ),
        "limit": (
            "Including closed polygon extraction reduced the saving to 19.9%. A single cut through a simple block took 0.9% longer, with the patch ahead in just nine of 18 pairs. SciPy can still build a transpose on each search.",
            "닫힌 다각형 추출까지 포함하면 단축률은 19.9%였습니다. 단순한 블록을 한 번 자를 때는 0.9% 더 걸렸고 18쌍 중 9쌍만 빨랐습니다. SciPy가 탐색할 때마다 전치 행렬을 만들 가능성도 남아 있습니다.",
        ),
        "method": (
            "Three pairs of fresh Python processes ran six alternating rounds each. Model loading and tracing were outside the timer. Each call includes graph construction. Numeric libraries used one thread.",
            "새 파이썬 프로세스 세 쌍에서 순서를 바꿔 가며 여섯 번씩 측정했습니다. 모델을 읽는 시간과 메모리 추적은 제외하고 그래프를 만드는 시간은 포함했습니다. 수치 계산은 스레드 하나로 제한했습니다.",
        ),
        "related": (
            "https://github.com/mikedh/trimesh/issues/1481",
            "Slicing report",
            "단면 처리 성능 제보",
        ),
    },
    4482: {
        "slug": "marked-tables",
        "name": "Marked",
        "state": "merged",
        "case": "emoji",
        "runtime": "Node 24.24.0 · GFM",
        "title": (
            "When is a pipe just a separator?",
            "세로줄을 언제 바로 나눠도 될까?",
        ),
        "intro": (
            "An emoji reference contains 100 Markdown tables. Most rows need no special handling for escaped pipes.",
            "이모지 안내 문서 한 개에 마크다운 표가 100개 들어 있었습니다. 대부분의 행은 이스케이프 처리를 건너뛸 수 있었습니다.",
        ),
        "story": (
            "The parser used a callback on every pipe and tried to unescape every nonempty cell. If a row contains no backslash immediately followed by a pipe, every pipe separates cells. I split that row directly. Other rows keep the original odd and even backslash handling. Padding and whitespace logic are shared.",
            "기존 파서는 세로줄마다 함수를 호출하고 빈칸을 제외한 모든 셀의 이스케이프 처리를 되돌렸습니다. 세로줄 바로 앞에 역슬래시가 붙은 곳이 하나도 없으면 세로줄에서 바로 나눕니다. 다른 행은 기존처럼 역슬래시가 홀수 개인지 확인합니다. 열 개수를 맞추고 공백을 다루는 코드는 함께 씁니다.",
        ),
        "limit": (
            "The plain 1,000-row table took 29.5% less time. Escaping a pipe in every row gave a much less consistent result. Prose without tables took about 3% longer. These measurements cover warm parsing.",
            "일반 표 1,000행의 처리 시간은 29.5% 줄었습니다. 모든 행에 이스케이프한 세로줄이 들어가면 결과가 훨씬 들쭉날쭉했습니다. 표 없는 본문은 약 3% 더 걸렸습니다. 모두 예열 뒤에 잰 값입니다.",
        ),
        "method": (
            "Four fresh Node processes ran six alternating pairs each. Each sample measures a full parse, including rendering. Cold-start and correctness checks are in the linked report.",
            "새 Node 프로세스 네 개가 각각 여섯 쌍을 번갈아 실행했습니다. 한 번의 측정에는 렌더링을 포함한 문서 전체 파싱이 들어갑니다. 첫 실행과 출력 일치 여부는 연결한 실험 기록에 따로 남겼습니다.",
        ),
        "related": (
            "https://github.com/ikatyang/emoji-cheat-sheet/blob/d4ccec71e64d090a936d83cea31af45c7e851d8f/README.md",
            "Emoji reference",
            "이모지 안내 문서",
        ),
    },
    4574: {
        "slug": "fonttools-varc",
        "name": "FontTools",
        "state": "merged",
        "case": "314-0-widths",
        "runtime": "CPython 3.14.6 / 3.11.9",
        "title": ("What does the second glyph cost?", "두 번째 글자를 읽는 비용은?"),
        "intro": (
            "Looking up every width in four Noto CJK test fonts got 10.8–11.1× faster on CPython 3.14. Reading just two glyphs got slower.",
            "CPython 3.14에서 Noto CJK 테스트 글꼴 네 종의 전체 글자 폭을 읽는 속도가 10.8~11.1배 빨라졌습니다. 두 글자만 읽으면 더 오래 걸렸습니다.",
        ),
        "story": (
            "A linear search was cheap once and expensive thousands of times. My first prototype indexed every covered glyph up front. It made one lookup much slower. The submitted version remembers the first position and builds the index on the next request. Drawing also copies only the transform data it needs to change.",
            "목록을 한 번 훑는 일은 저렴하지만 수천 번 반복하면 비용이 커집니다. 처음에는 모든 글리프의 위치를 미리 색인했더니 한 번 조회할 때도 훨씬 느려졌습니다. 제출한 버전은 처음 찾은 위치를 기억하고 다음 요청에서 색인을 만듭니다. 글리프를 그릴 때도 실제로 바꿀 변환 정보만 따로 복사합니다.",
        ),
        "limit": (
            "For Sans SC TTF, reading two widths went from 36.8 to 113.2 microseconds. Drawing the whole font sped up by 1.36×. The index keeps an integer per covered glyph. A glyph set must be recreated if its VARC coverage changes in place.",
            "Sans SC TTF에서 두 글자의 폭만 읽는 시간은 36.8µs에서 113.2µs로 늘었습니다. 전체 글꼴을 그리는 속도는 1.36배 빨라졌습니다. 색인은 대상 글리프마다 정수 하나를 보관하므로 VARC 적용 범위를 직접 바꾸면 글리프 집합도 다시 만들어야 합니다.",
        ),
        "method": (
            "Six rounds on each Python version, with the index-only prototype omitted from the plot. Each drawing pass sends glyphs to a recording pen. Layout, rasterization and display are outside the timer.",
            "파이썬 버전마다 여섯 번씩 측정했습니다. 차트에서는 색인만 적용한 초기 버전을 뺐습니다. 그리기 실험에서는 글리프를 기록용 펜에 전달합니다. 조판과 래스터화, 화면 표시는 제외했습니다.",
        ),
        "related": (
            "https://github.com/notofonts/noto-cjk-varco/releases/tag/v0.005",
            "Noto CJK test fonts",
            "Noto CJK 테스트 글꼴",
        ),
    },
}
