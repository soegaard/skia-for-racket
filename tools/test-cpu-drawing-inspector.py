#!/usr/bin/env python3
"""Synthetic evidence for the CPU benchmark inspector."""

import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("cpu", Path(__file__).with_name("inspect-cpu-drawing.py"))
cpu = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cpu)


def fixture(elapsed=1, mode="timed"):
    quick = mode == "verify"
    names = cpu.CASES if quick else ["rect"]
    report = dict(schema_version=1, kind="cpu-drawing", status="passed", mode=mode,
                  environment=dict(os="unix", arch="x86_64", vm="cs", backend="cpu",
                                   host="a"*64, native="119", binary="b"*64, racket="9"),
                  source=dict(harness="1"*64, implementation="2"*64, revision="a"*40, dirty=False),
                  config=dict(cases=names, fixture=1, surface="256x256-rgba8888-premul",
                              samples=1, warmup=int(not quick), gc="normal" if quick else "after-warmup"),
                  cases=[])
    for name in names:
        unit, n, calls = cpu.workload(name, quick)
        check = (dict(callbacks=n, embedded_image=True, feature="raster-group")
                 if name == "audited-frame" else dict(rgba_sha256="c"*64))
        report["cases"].append(dict(id=name, unit=unit, units=n, draw_calls=calls,
                                    raw=[dict(elapsed_ms=elapsed, bytes=n, cpu_ms=1, gc_ms=0)],
                                    verified=check, ns_per_unit=cpu.summary([elapsed * 1e6 / n]),
                                    bytes_per_unit=cpu.summary([1])))
    return report


class InspectorTests(unittest.TestCase):
    def test_comparison(self):
        before, after = fixture(2), fixture()
        after["source"]["implementation"] = "9"*64
        a, b = cpu.compare(before, after)
        self.assertEqual(cpu.change(a["rect"]["ns_per_unit"]["median"],
                                    b["rect"]["ns_per_unit"]["median"]).strip(), "50.0%")
        self.assertEqual(cpu.summary(list(range(1, 21)))["p95"], 19)

    def test_verification(self):
        r = fixture(mode="verify")
        self.assertEqual(len(cpu.validate(r)), 14)
        with self.assertRaises(ValueError):
            cpu.compare(r, r)
        r["cases"][-1]["verified"]["callbacks"] = 2
        with self.assertRaises(ValueError):
            cpu.validate(r)

    def test_mismatch(self):
        a = fixture()
        for key, field, value in [("environment", "host", "3"*64), ("config", "warmup", 3),
                                  ("source", "harness", "4"*64)]:
            b = copy.deepcopy(a)
            b[key][field] = value
            with self.assertRaises(ValueError):
                cpu.compare(a, b)
        b = fixture()
        b["cases"][0]["verified"]["rgba_sha256"] = "f"*64
        with self.assertRaises(ValueError):
            cpu.compare(a, b)

    def test_bad_evidence(self):
        with self.assertRaises(ValueError):
            cpu.unique_fields([("status", "failed"), ("status", "passed")])
        for edit in [lambda r: r.update(status="failed"), lambda r: r["cases"].clear(),
                     lambda r: r["cases"].append(r["cases"][0]),
                     lambda r: r["cases"][0].update(units=0),
                     lambda r: r["cases"][0].update(raw=[]),
                     lambda r: r["cases"][0]["ns_per_unit"].update(median=17),
                     lambda r: r["cases"][0]["raw"][0].update(bytes=-1),
                     lambda r: r["cases"][0]["raw"][0].update(elapsed_ms=float("nan"))]:
            r = fixture()
            edit(r)
            with self.assertRaises(ValueError):
                cpu.validate(r)
        with self.assertRaises(ValueError):
            cpu.validate(fixture(0))


if __name__ == "__main__":
    unittest.main()
