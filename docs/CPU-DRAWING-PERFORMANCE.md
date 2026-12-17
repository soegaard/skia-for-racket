# CPU drawing performance

Small, repeated draws are sensitive to the cost of checking and borrowing
resources. On CPU surfaces created by `make-surface`, the library specializes
`draw-rect!`, `draw-line!`, `draw-circle!`, `draw-oval!`, `draw-point!` and
`draw-path!`. Existing clients use this automatically. The measurements
below include both the Racket wrapper and Skia's CPU work.

## How to run it

Use the repository's usual Racket CS and compatible native libraries. The
driver checks that `skia` resolves to the adjacent `skia-core-lib` and uses
the drawing adapter from `skia-lib`.
Run from the repository root with a fresh report filename each time.

```sh
racket -l raco -- make tools/cpu-drawing-bench.rkt
racket -l raco -- test tools/cpu-drawing-bench.rkt
python3 tools/test-cpu-drawing-inspector.py
racket tools/cpu-drawing-bench.rkt --verify --json output/cpu-verify.json
python3 tools/inspect-cpu-drawing.py output/cpu-verify.json
racket tools/cpu-drawing-bench.rkt --warmup 2 --samples 9 --json output/cpu-before.json
python3 tools/inspect-cpu-drawing.py output/cpu-before.json
```

Compile and run the same driver against the other implementation, then compare.

```sh
racket -l raco -- make tools/cpu-drawing-bench.rkt
racket tools/cpu-drawing-bench.rkt --warmup 2 --samples 9 --json output/cpu-after.json
python3 tools/inspect-cpu-drawing.py --compare output/cpu-before.json output/cpu-after.json
```

Use `--case line` to investigate one workload. See `--help` for names.
The CPU CI lane runs the short verification after native installation.
Verification runs every fixture once at reduced counts, checks the report and
has no timing threshold. The inspector refuses to rank verification results.

For a change review, first run the driver on unchanged source. For an older
revision without tools, place identical copies of both `tools/cpu-drawing-*.rkt`
files beside that revision's `skia-lib` and use the same native binary. Always
compile each tree separately. Alternate fresh processes in A/B then B/A order,
on a quiet host, recording the revision and the reported source fingerprints.
Use the median of the process medians. Investigate conflicting results and
repeat changes over 5% on control workloads before drawing conclusions.

Reports identify the OS, architecture, VM, Racket and native versions, hashed
machine description, binary, driver and source. The implementation hash covers
the top-level and private Racket modules of both `skia-core-lib` and `skia-lib`. For extracted trees
without Git metadata, revision is `unknown` and dirty state is null. The
inspector permits the implementation to differ, checks configuration and
environment equality, recomputes summaries and rejects different output.
Keep generated JSON local. If workload definitions change, update the fixture
version, inspector and tests, then measure both versions again.

## What the timer includes

[The fixtures](../tools/cpu-drawing-work.rkt) prepare surfaces, paints, shaders,
paths, segment coordinates and reusable pictures outside the timed loop.
The default surface is 256 × 256 premultiplied RGBA8888. Each case warms up,
collects garbage once and then runs with normal GC. A sample is a complete loop.
Monotonic wall time includes pauses. The driver also records process CPU and
GC milliseconds and the change in cumulative Racket allocation. The latter
includes loop and measurement overhead and excludes native memory. Readback,
comparison and formatting happen after timing.

The report gives medians, extrema, means and nearest-rank p95 for sample
averages. Each timing is in nanoseconds per logical unit. A p95 here describes
variation among loops. Individual draws are too short for this measurement
to characterize their latency.

- Small primitives use 32,768 draws per sample. The 5 × 5 rectangle has a
  gradient variant. Circles and ovals use antialiasing. The triangle path is
  reused. The full-surface fill uses 4,096 draws.
- The line grid has 256 independent opaque strokes. A sample repeats it 128
  times using separate lines, one `draw-points!` call per grid with
  `#:mode 'lines`, or one `draw-picture!` replay per grid. Each version must
  agree with the individually drawn reference. Single-report inspection shows
  both cost per segment and cost per call.
- Recording builds 32 pictures of 256 lines. The first 31 are closed in the
  loop. Replay and cleanup of the last picture happen during verification.
- The mixed frame clears, clips, translates, draws 32 grid lines, 64 bars,
  128 markers, 16 translucent ovals, a gradient and a path. Run 128 frames.
  The separate DC case uses a persistent unsmoothed `skia-dc%` with a clear
  and 64 filled bars for 32 frames. Its reference uses direct Skia rectangles.
- The audit case exports 32 SVG pages, including rasterization, report creation
  and encoding. Verification counts callbacks and checks the final embedded
  image and raster-group event. This case measures end-to-end output work.

The raster oracle compares all RGBA bytes with the general image-info surface
route. The [native tests](../skia-lib/tests/cpu-drawing-native-test.rkt) also
compare intermediate translucent overlaps, since opaque repetition can conceal
a missing draw. The same-host comparisons avoid portable antialiasing goldens.

## Local measurements on 2026-12-14

Apple Silicon macOS, Racket CS 9.3.0.8, SkiaSharp 119.0, native SHA-256 prefix
`47afd8ebe1f9`. The baseline was a source-only copy of `057f19ba`
(`21f368cdffb5`). The local candidate on `8034dc2c` was `8c6ad5972352`.
Both used harness `3d49a2e9558a`. Four fresh processes per build ran two
warmups and nine measured samples each in two A/B/B/A blocks. All four
comparisons passed output verification.

| Case | Unit | Before ns | After ns | Time saved | Racket bytes per unit |
| --- | --- | ---: | ---: | ---: | ---: |
| `rect` | draw | 1,928 | 1,335 | 30.7% | 4,637 → 2,388 |
| `circle` | draw | 2,430 | 1,903 | 21.7% | 4,506 → 2,259 |
| `oval` | draw | 2,472 | 1,926 | 22.1% | 4,637 → 2,386 |
| `point` | draw | 1,789 | 1,279 | 28.5% | 4,457 → 2,209 |
| `line` | segment | 2,456 | 1,751 | 28.7% | 4,759 → 2,139 |
| `path` | draw | 1,956 | 1,361 | 30.4% | 4,751 → 2,129 |
| `gradient-rect` | draw | 2,270 | 1,556 | 31.4% | 4,783 → 2,386 |
| `big-fill` | draw | 5,585 | 5,052 | 9.5% | 4,641 → 2,390 |
| `batch-lines` | segment | 515 | 516 | -0.2% | 653 → 652 |
| `replay-lines` | segment | 470 | 480 | -2.0% | 53 → 52 |
| `record-lines` | picture | 507,406 | 488,344 | 3.8% | 1,298,298 → 1,202,896 |
| `mixed-frame` | frame | 612,172 | 443,945 | 27.5% | 1,132,256 → 550,287 |
| `dc-bars` | frame | 2,708,156 | 2,648,094 | 2.2% | 5,937,296 → 5,764,933 |
| `audited-frame` | page | 177,500 | 182,234 | -2.7% | 145,921 → 145,352 |

The six primitive workloads used 48–56% fewer Racket bytes. The reused path
benefited enough to keep its three-resource borrow. The mixed frame took
22–30% less time across pairs. The DC workload improved much less. Batching,
replay and audited output all showed small median slowdowns, with individual
comparisons moving in both directions. The largest audited slowdown was 7.2%
in one pair. No control slowed by over 5% repeatedly. Results can vary by machine and runtime.

For many independent lines of one style, the existing batch API still has a
substantial advantage. Replay is useful when the same drawing is reused.
Include recording cost when deciding whether reuse pays off. Verify overlap,
alpha, joins and caps before replacing individual operations.

<details>
<summary>Process medians in ns per unit, in pair order</summary>

| Case | Baseline | Candidate |
| --- | ---: | ---: |
| `rect` | 1981 / 1965 / 1855 / 1890 | 1362 / 1407 / 1305 / 1309 |
| `circle` | 2546 / 2404 / 2341 / 2455 | 1868 / 1906 / 1917 / 1900 |
| `oval` | 2651 / 2461 / 2482 / 2392 | 1911 / 1979 / 1942 / 1836 |
| `point` | 1875 / 1785 / 1794 / 1779 | 1303 / 1278 / 1278 / 1279 |
| `line` | 2575 / 2581 / 2327 / 2337 | 1742 / 1784 / 1760 / 1706 |
| `path` | 2001 / 1980 / 1932 / 1896 | 1375 / 1383 / 1347 / 1303 |
| `gradient-rect` | 2326 / 2243 / 2297 / 2110 | 1561 / 1655 / 1541 / 1551 |
| `big-fill` | 5974 / 5649 / 5482 / 5521 | 5206 / 5365 / 4883 / 4899 |
| `batch-lines` | 523 / 533 / 504 / 506 | 542 / 523 / 508 / 506 |
| `replay-lines` | 476 / 471 / 459 / 470 | 487 / 482 / 478 / 452 |
| `record-lines` | 562312 / 498094 / 499656 / 515156 | 488687 / 520875 / 488000 / 477844 |
| `mixed-frame` | 614305 / 610039 / 615070 / 604883 | 456641 / 474563 / 429922 / 431250 |
| `dc-bars` | 2792687 / 2938125 / 2617719 / 2623625 | 2766469 / 2760813 / 2535375 / 2529500 |
| `audited-frame` | 185313 / 179563 / 175437 / 173219 | 177125 / 187344 / 188063 / 174937 |

</details>

## Maintaining the fast path

[Core](../skia-lib/private/core.rkt) validates arguments, owner, lease and
exclusive borrowing. Only the private subtype created by `make-surface` opts
in. GPU, buffer, specialized, recording, SVG and PDF targets retain general
dispatch. The fixed-arity borrow in [lifetime.rkt](../skia-lib/private/lifetime.rkt)
checks the current paint affinity, pins, faults, thread and closure inside
one atomic operation. It obtains a fresh canvas pointer, calls the existing
native binding once, and keeps each handle reachable. Exceptions propagate.

[Audit tracing](../skia-lib/private/audit-trace.rkt) marks allocation, collector,
GPU raster and raster-loss scopes with `with-tracking`. A nested capture may
mask the collector while losses still matter to a recorder. Preserve that
marker when adding such scopes. The audit guard also excludes outer canvas
and pointer associations. The lifetime guard checks the destination. If the
nesting of `new-owned` or `call-with-owned` changes, recheck both guards.
Keep any operation requiring pointer lookup, setters, recording affinity or
feature propagation on the general route. See the [milestone plan](../plans/skia-cpu-drawing-performance.md)
for the regression matrix.
