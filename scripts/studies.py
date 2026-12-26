"""Short bilingual accounts of each experiment, reviewed against the pinned reports."""

from __future__ import annotations

# The launch feature stays fixed when new studies are added.
STUDIES = {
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
