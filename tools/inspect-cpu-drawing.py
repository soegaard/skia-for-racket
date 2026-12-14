#!/usr/bin/env python3
"""Check CPU benchmark evidence before displaying or comparing measurements."""

import argparse
import json
import math
from pathlib import Path
import re
import statistics

CASES = ("rect circle oval point line path gradient-rect big-fill batch-lines replay-lines "
         "record-lines mixed-frame dc-bars audited-frame").split()
LINES = {"line", "batch-lines", "replay-lines", "record-lines"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON field")
    return obj


def digest(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)


def number(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def workload(name, quick):
    if name == "record-lines":
        n = 1 if quick else 32
        return "picture", n, n * 256
    if name in LINES:
        n = 256 if quick else 32768
        return "segment", n, n if name == "line" else n // 256
    if name == "dc-bars":
        n = 1 if quick else 32
        return "frame", n, 64 * n
    if name == "mixed-frame":
        n = 1 if quick else 128
        return "frame", n, 242 * n
    if name == "audited-frame":
        n = 1 if quick else 32
        return "page", n, n
    n = 256 if quick else (4096 if name == "big-fill" else 32768)
    return "draw", n, n


def summary(values):
    n = len(values)
    return dict(count=n, min=min(values), max=max(values), mean=statistics.mean(values),
                median=statistics.median(values), p95=sorted(values)[math.ceil(.95 * n) - 1])


def validate(report):
    require(type(report["schema_version"]) is int and report["schema_version"] == 1
            and report["kind"] == "cpu-drawing"
            and report["status"] == "passed" and report["mode"] in ("verify", "timed"),
            "unsupported or unsuccessful report")
    env, source, cfg = (report[k] for k in ("environment", "source", "config"))
    require(env["backend"] == "cpu" and digest(env["host"]) and digest(env["binary"])
            and all(isinstance(env[k], str) and env[k] for k in ("os", "arch", "vm", "racket", "native")),
            "missing environment identity")
    require(digest(source["implementation"]) and digest(source["harness"])
            and (source["revision"] == "unknown" or re.fullmatch("[0-9a-f]{40,64}", source["revision"]))
            and (source["dirty"] is None or type(source["dirty"]) is bool), "missing source identity")
    quick = report["mode"] == "verify"
    names = cfg["cases"]
    require(isinstance(names, list) and (names == CASES or
            (not quick and len(names) == 1 and names[0] in CASES))
            and [r["id"] for r in report["cases"]] == names, "incomplete or duplicate case list")
    n, w = cfg["samples"], cfg["warmup"]
    require(type(cfg["fixture"]) is int and cfg["fixture"] == 1
            and cfg["surface"] == "256x256-rgba8888-premul"
            and type(n) is int and type(w) is int and
            ((n, w, cfg["gc"]) == (1, 0, "normal") if quick else
             (1 <= n <= 100 and 1 <= w <= 100 and cfg["gc"] == "after-warmup")),
            "invalid sample configuration")
    results = {}
    line_pixels = set()
    for row in report["cases"]:
        name = row["id"]
        unit, units, calls = workload(name, quick)
        require(type(row["draw_calls"]) is int and type(row["units"]) is int
                and (row["unit"], row["units"], row["draw_calls"]) == (unit, units, calls),
                f"{name}: wrong unit or work count")
        check = row["verified"]
        if name == "audited-frame":
            require(type(check["callbacks"]) is int and check["embedded_image"] is True
                    and check == dict(callbacks=units, embedded_image=True, feature="raster-group"),
                    "invalid document evidence")
        else:
            require(digest(check["rgba_sha256"]), f"{name}: missing pixel evidence")
            if name in LINES:
                line_pixels.add(check["rgba_sha256"])
        raw = row["raw"]
        require(isinstance(raw, list) and len(raw) == n, f"{name}: wrong sample count")
        for sample in raw:
            require(number(sample["elapsed_ms"]) and all(type(sample[k]) is int and sample[k] >= 0
                    for k in ("bytes", "gc_ms", "cpu_ms")), f"{name}: invalid measurement")
            require(quick or sample["elapsed_ms"] > 0, f"{name}: insufficient timer resolution")
        results[name] = {}
        for key, raw_key, scale in (("ns_per_unit", "elapsed_ms", 1e6), ("bytes_per_unit", "bytes", 1)):
            stats = summary([s[raw_key] * scale / units for s in raw])
            for k, v in stats.items():
                supplied = row[key][k]
                require(number(supplied) and math.isclose(supplied, v, rel_tol=1e-10),
                        f"{name}: inconsistent {key}.{k}")
            results[name][key] = stats
    require(len(line_pixels) <= 1, "line rendering differs")
    return results


def compare(before, after):
    a, b = validate(before), validate(after)
    require(before["mode"] == after["mode"] == "timed", "verification is not timing evidence")
    for key in ("environment", "config"):
        require(before[key] == after[key], f"{key} mismatch")
    require(before["source"]["harness"] == after["source"]["harness"], "harness mismatch")
    for x, y in zip(before["cases"], after["cases"]):
        require(x["verified"] == y["verified"], f"{x['id']}: output mismatch")
    return a, b


def change(a, b):
    return f"{100 * (1 - b / a):7.1f}%" if a else "     n/a"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true")
    parser.add_argument("reports", type=Path, nargs="+")
    args = parser.parse_args()
    if len(args.reports) != (2 if args.compare else 1):
        parser.error("supply one report or --compare BEFORE AFTER")
    try:
        reports = [json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
                   for p in args.reports]
        if args.compare:
            a, b = compare(*reports)
        else:
            a = validate(reports[0])
    except (KeyError, ValueError, TypeError, OSError, OverflowError) as e:
        parser.error(f"invalid evidence: {e}")
    for r in reports:
        src = r["source"]
        print(f"{src['revision'][:10]}  dirty={src['dirty']}  source={src['implementation'][:12]}"
              f"  harness={src['harness'][:12]}")
    if reports[0]["mode"] == "verify":
        print(f"Verified {len(a)} CPU drawing cases")
        return
    if args.compare:
        print("case              unit      before ns   after ns   saved    before B    after B   saved")
    else:
        print("case              unit       median ns     p95 ns   median B   CPU ms   GC ms")
    for row in reports[0]["cases"]:
        name = row["id"]
        t, m = a[name]["ns_per_unit"]["median"], a[name]["bytes_per_unit"]["median"]
        label = f"{name:17} {row['unit']:8}"
        if args.compare:
            u, v = b[name]["ns_per_unit"]["median"], b[name]["bytes_per_unit"]["median"]
            print(f"{label} {t:10.1f} {u:10.1f} {change(t, u)} {m:11.1f} {v:10.1f} {change(m, v)}")
        else:
            cpu, gc = (sum(s[k] for s in row["raw"]) for k in ("cpu_ms", "gc_ms"))
            print(f"{label} {t:11.1f} {a[name]['ns_per_unit']['p95']:10.1f} {m:10.1f} {cpu:8} {gc:7}")
            if name in LINES and row["draw_calls"] != row["units"]:
                scale = row["units"] / row["draw_calls"]
                unit = "segment" if name == "record-lines" else "call"
                print(f"{'':17} {unit:8} {t*scale:11.1f} "
                      f"{a[name]['ns_per_unit']['p95']*scale:10.1f} {m*scale:10.1f}")


if __name__ == "__main__":
    main()
