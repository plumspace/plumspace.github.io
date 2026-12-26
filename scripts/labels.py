"""Names for measured workloads. A new case must have an explicit label."""

PLAIN = {
    "rebuild": ("USA map · 59 lines", "미국 지도 · 선 59개"),
    "geo": ("Water boundary · 193 rings", "수역 경계 · 고리 193개"),
    "read": ("Read existing vertices", "기존 꼭짓점 읽기"),
    "empty": ("Empty list", "빈 목록"),
    "one": ("One point", "점 1개"),
    "four": ("Four points", "점 4개"),
    "array": ("Array · 2,048 points", "배열 · 점 2,048개"),
    "long": ("Tuple · 16,384 points", "튜플 · 점 16,384개"),
    "generator": ("Iterator · 1,024 points", "반복자 · 점 1,024개"),
    "append": ("Four separate calls", "4회 개별 호출"),
    "vb": ("Vector and bulge · 2,048 points", "벡터와 휨 · 점 2,048개"),
    "cycloidal_seven_layers": ("Assembly · 7 sections", "조립 모델 · 단면 7개"),
    "cycloidal_closed_polygons": ("Sections and polygons", "단면과 다각형"),
    "cycloidal_load_path": ("Build paths from segments", "선분으로 경로 만들기"),
    "plate_one_layer": ("Perforated plate · 1 section", "구멍이 있는 판 · 단면 1개"),
    "block_one_layer": ("Simple block · 1 section", "단순 블록 · 단면 1개"),
    "dfs_128_loops": ("DFS · 128 rings", "깊이 우선 · 고리 128개"),
    "bfs_128_loops": ("BFS · 128 rings", "너비 우선 · 고리 128개"),
    "dfs_one_loop": ("DFS · 1 ring", "깊이 우선 · 고리 1개"),
    "dfs_one_edge": ("DFS · 1 edge", "깊이 우선 · 간선 1개"),
    "intersection_only": ("Plane intersections only", "평면 교차만"),
    "plain-1000x8": ("Plain table · 1,000 × 8", "일반 표 · 1,000 × 8"),
    "plain-2x3": ("Small table · 2 × 3", "작은 표 · 2 × 3"),
    "emoji": ("Emoji reference · 100 tables", "이모지 문서 · 표 100개"),
    "mixed-1000x8": ("Escaped pipe every 10 rows", "10행마다 이스케이프"),
    "escaped-1000x8": ("Escaped pipe in every row", "모든 행에 이스케이프"),
    "prose": ("Prose without tables", "표 없는 본문"),
    "route1km": ("Bus route · 1 km", "버스 노선 · 1km"),
    "route100m": ("Bus route · 100 m", "버스 노선 · 100m"),
    "highThreshold": ("500 points · threshold 501", "점 500개 · 기준 501개"),
    "tiny": ("12 points at 3 stops", "정류장 3곳 · 점 12개"),
    "sparse": ("1,200 isolated points", "서로 떨어진 점 1,200개"),
    "fixture": ("Turf sample · 500 points", "Turf 예제 · 점 500개"),
    "stops": ("12 stops · 200 points each", "정류장 12곳 · 점 200개씩"),
    "dense": ("One stop · 1,600 points", "정류장 1곳 · 점 1,600개"),
    "widths": ("All widths", "전체 폭"),
    "draw": ("Draw all", "전체 그리기"),
    "first": ("First glyph", "첫 글리프"),
    "last": ("Last glyph", "마지막 글리프"),
    "pair": ("Two glyphs", "두 글리프"),
}


def label(num, key, lang):
    if num == 3242:
        suite, order, task = key.split("-")
        if task == "firstTiny":
            name = (
                ("Route suite · first call", "노선 · 첫 실행")
                if suite == "routes"
                else ("Stops suite · first call", "정류장 · 첫 실행")
            )[lang]
        else:
            name = PLAIN[task][lang]
        if order == "reverse":
            name += (" · reversed", " · 역순")[lang]
        return name
    if num == 4574:
        ver, font, task = key.split("-")
        family = ["Sans SC TTF", "Sans SC CFF2", "Serif JP TTF", "Serif JP CFF2"][
            int(font)
        ]
        return f"{PLAIN[task][lang]} · {family} · {ver[0]}.{ver[1:]}"
    if key == "write":
        return (
            ("Map · drawing through output", "지도 · 도면 생성부터 출력까지")
            if num == 1584
            else ("Water · drawing through output", "수역 · 도면 생성부터 출력까지")
        )[lang]
    return PLAIN[key][lang]
