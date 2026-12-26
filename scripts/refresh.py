"""Rebuild the sample tables and the map from immutable public sources.

Run python scripts/refresh.py. Only data is downloaded. No dependency installs,
checkout, GitHub credentials, external program or local account data are needed.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SOURCES = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
DRAWING = "mozman/ezdxf/43c7cd229438c59fb7ce5516283a25af81399e87/examples/addons/drawing/data/usa.dxf"
FONT = [
    "ttf-varc/notosanscjksc-varc.ttf",
    "otf-varc/notosanscjksc-varc.otf",
    "ttf-varc/notoserifcjkjp-varc.ttf",
    "otf-varc/notoserifcjkjp-varc.otf",
]


def download(path):
    if len(sys.argv) == 3 and sys.argv[1] == "--cache":
        # Include the subdirectory. Different Python releases use the same filenames.
        name = path.rsplit("/", 1)[-1]
        dest = Path(sys.argv[2]) / f"{hashlib.sha256(path.encode()).hexdigest()}-{name}"
        if dest.exists():
            return dest.read_bytes()
    else:
        dest = None
    with urlopen("https://raw.githubusercontent.com/" + path, timeout=45) as response:
        data = response.read(2_000_000)
    if dest:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    return data


def series(item):
    path = urlsplit(item["evidence"]).path[1:].replace("/tree/", "/")

    def get(name):
        return json.loads(download(path + "/" + name + ".json"))

    number = int(item["pr"].split("/")[-1])

    def paired(runs, prefix=""):
        for run in runs[1:]:
            assert run["environment"] == runs[0]["environment"]
            assert run["ms"].keys() == runs[0]["ms"].keys()
        for key in runs[0]["ms"]:
            samples = []
            for run in runs:
                values = run["ms"][key]
                samples.extend(zip(values["base"], values["patch"], strict=True))
            yield prefix + key, samples

    if number == 10788:
        extra = get("extras")
        for engine in ["chromium", "firefox", "webkit"]:
            runs = [get(f"{engine}-{order}") for order in ("forward", "reverse")]
            assert runs[0]["workloads"] == runs[1]["workloads"]
            assert runs[0]["environment"]["engine"] == engine
            assert runs[0]["environment"]["version"] == extra[engine]["version"]
            yield from paired(runs, f"{engine}-")
            yield from paired([extra[engine]], f"{engine}-")
    elif number in {11074, 819}:
        orders = ["forward", "reverse", "repeat-reverse", "repeat-forward"]
        for version in (["py311", "py314"] if number == 819 else [""]):
            folder = version + "/" if version else ""
            runs = [get(folder + order) for order in orders]
            if version:
                assert runs[0]["environment"]["python"].startswith(
                    "3." + version[3:] + "."
                )
            yield from paired(runs, version + "-" if version else "")
    elif number == 4574:
        for version in ["314", "311"]:
            rows = get("results-" + version)["samples_ns_per_pass"]
            for i, font in enumerate(FONT):
                for key in ["widths", "draw", "first", "last", "pair"]:
                    yield (
                        f"{version}-{i}-{key}",
                        [
                            (row["base"][font][key] / 1e6, row["both"][font][key] / 1e6)
                            for row in rows
                        ],
                    )
    elif number == 4482:
        report = get("results")
        for key in report["results"]:
            yield (
                key,
                [(r["base"], r["patch"]) for r in report["raw"] if r["name"] == key],
            )
    elif number == 2780:
        for key, rows in get("results")["samples_ms"].items():
            yield key, [(r["base"], r["patch"]) for r in rows]
    elif number == 3242:
        for suite in ["routes", "standard"]:
            for order in ["normal", "reverse"]:
                rows = get(suite + "-" + order)["rows"]
                for key in rows[0]["base"]:
                    if key not in {"maxRssMiB", "check"}:
                        yield (
                            f"{suite}-{order}-{key}",
                            [(row["base"][key], row["candidate"][key]) for row in rows],
                        )
    elif number in {1552, 1584}:
        runs = [get("forward"), get("reverse")]
        assert runs[0]["first"] != runs[1]["first"]
        yield from paired(runs)
    else:
        raise ValueError(item["pr"])


def extract_map():
    raw = download(DRAWING)
    assert (
        hashlib.sha256(raw).hexdigest()
        == "30230c4a07f91ed9e27b057567ae62f3341a9c8fcb0955baeadad614dae64de5"
    )
    lines = iter(raw.decode("latin-1").splitlines())
    active = False
    shapes = []
    for code, val in zip(lines, lines):
        code = int(code)
        if code == 0:
            active = val == "LWPOLYLINE"
            if active:
                shapes.append({"xy": [], "closed": False})
        if active and code == 10:
            x = float(val)
        if active and code == 20:
            shapes[-1]["xy"].append((x, float(val)))
        if active and code == 70:
            shapes[-1]["closed"] = bool(int(val) & 1)
    assert len(shapes) == 59 and sum(len(s["xy"]) for s in shapes) == 5650
    xs, ys = zip(*(p for shape in shapes for p in shape["xy"]))
    scale = 1000 / (max(xs) - min(xs))
    left, top = min(xs), max(ys)
    output = [
        {
            "points": [
                [round((x - left) * scale, 2), round((top - y) * scale, 2)]
                for x, y in shape["xy"]
            ],
            "closed": shape["closed"],
        }
        for shape in shapes
    ]
    (DATA / "lines.json").write_text(
        json.dumps(output, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n"
    )


def main():
    for source in SOURCES:
        number = source["pr"].split("/")[-1]
        report = dict(series(source))
        with (DATA / f"{number}.csv").open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["workload", "pair", "base_ms", "patch_ms"])
            for case, samples in report.items():
                assert samples
                for i, (base, patch) in enumerate(samples, start=1):
                    assert min(base, patch) > 0 and math.isfinite(base + patch)
                    writer.writerow([case, i, base, patch])
        print(
            source["project"],
            number,
            len(report),
            "workloads",
            sum(len(v) for v in report.values()),
            "pairs",
        )
    extract_map()


if __name__ == "__main__":
    main()
