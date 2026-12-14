# CPU drawing performance

**Status** — Implemented locally. See the [benchmark guide and measured results](../docs/CPU-DRAWING-PERFORMANCE.md).
The original plan and [implementation prompt](#10-implementation-prompt) follow.
The code review and preliminary measurements used `057f19ba`.

## 1. What success looks like

A program that reuses a surface, canvas and paint and issues many small drawing
commands should spend less time and allocate fewer Racket objects per command.
It should get the improvement by upgrading the library. Existing code, including
code that draws through `skia/dc`, should keep its drawing order, pixels, errors,
resource lifetimes and output diagnostics.

Deliver two things, in this order.

1. A permanent, headless CPU benchmark and correctness suite that can measure the
   current library before any optimization. Keep it useful for future changes to
   the wrapper, Racket and the native library.
2. A private, checked fast path for common drawing operations on ordinary CPU
   raster surfaces. Specialize the bookkeeping around one draw. Keep the public
   procedures and the native drawing operations the same.

Start with `draw-rect!`, then `draw-line!`, `draw-circle!`, `draw-oval!` and
`draw-point!`. Evaluate `draw-path!` separately because it borrows a path as well
as a paint. Benchmark all six from the start, even if one stays generic.

This milestone excludes a public performance mode, unsafe drawing interface,
automatic batching, new batches, command buffers, direct FFI exports, native
library changes, GPU acceleration and a rewrite of `skia/dc`. Keep the package
split, dependencies, public contracts and documentation of drawing semantics
intact. Revisit batching only after measuring the remaining costs.

## 2. Evidence and limits

An exploratory run on an Apple Silicon Mac with Racket CS 9.3.0.2 and SkiaSharp
119.0 used a 256 × 256 CPU surface and reused paints. The table shows medians
over two processes with seven timed samples each. The experimental version
specialized the surface and paint borrow and simplified line argument handling.
The timings include the native drawing work.

| Workload | Original µs/draw | Prototype µs/draw | Less elapsed time | Racket bytes/draw, original → prototype |
| --- | ---: | ---: | ---: | ---: |
| 5 × 5 rectangle | 1.71 | 1.24 | 28% | 4,562 → 2,163 |
| Antialiased circle | 2.35 | 1.75 | 26% | 4,365 → 2,050 |
| Short line | 2.39 | 1.70 | 29% | 4,734 → 2,083 |
| Gradient rectangle | 2.05 | 1.41 | 31% | 4,709 → 2,163 |
| 256 × 256 opaque fill | 5.25 | 4.60 | 12% | 4,462 → 2,150 |

Omitting unused audit and destination scopes alone saved roughly 8–12% on
small primitives. A more general borrow experiment reduced allocation but
gave little timing benefit. Both observations argue for measuring each step.
The line result combines two changes. The path was a generic control, and the
experiment established no separate performance result for points or ovals.

The temporary prototype passed 413 focused checks and matched the sampled
pixels, including a separate mixed scene. It was removed. These figures motivate
the work and give a scale for evaluating it. Reproduce the baseline with the
permanent harness and run the complete regressions on the actual implementation.

Two useful controls already exist. For 256 independent opaque line segments of
one style, `draw-points!` with `#:mode 'lines` took about 0.54 µs/segment and
warm `draw-picture!` replay about 0.49 µs/segment. The latter excludes recording.
These results apply to that fixture. Overlap, alpha, caps, joins, mutable state
and reuse change which operations are equivalent.

## 3. Where the work happens

Trace a small `draw-rect!` before changing anything.

| Source | Current job | Opportunity or constraint |
| --- | --- | --- |
| [core.rkt](../skia-lib/private/core.rkt) and [canvas-primitives.rkt](../skia-lib/canvas-primitives.rkt) | Check geometry and handles, build a list of extra resources, call `call-on-canvas`. | Pass known arguments directly. Point lives in the separate primitives module. |
| [core.rkt](../skia-lib/private/core.rkt) | Validate owner and target borrow, obtain a canvas pointer, choose backend, enter lifetime and audit scopes. | An ordinary surface has one resolution rule. Retain owner validation, exclusivity and null checks. |
| [lifetime.rkt](../skia-lib/private/lifetime.rkt) | `call-with-owned` borrows atomically, combines GPU affinities and builds pointer associations. `call-with-owned-canvas` checks destination compatibility and parameterizes `destination`. | Known CPU-only handles and a draw with no dependent allocation can avoid lists, joins and dynamic maps. |
| [audit-trace.rkt](../skia-lib/private/audit-trace.rkt) | `audit-use` builds another association list. `audit-on-canvas` installs a context. `audit-native-call` classifies features and reads resource summaries before deciding what to emit or retain. | In a proven idle scope a simple raster draw has no consumer for that work. |
| [native.rkt](../skia-lib/private/native.rkt) | Lazy symbol lookup, audit and lifetime hooks, then the native call. | Keep these bindings, lazy loading and native scopes. Optimize the inputs to the hooks first. |

The lifetime hook updates retained recording affinity only on the recording
branch. A CPU rectangle currently pays for establishing a general destination
context. It does **not** enter a picture recorder on each call. Separately, a
recorder can accumulate features when no output collector exists. Optimizing on
`collecting` alone would conflate those cases.

## 4. Permanent benchmark

### 4.1 Files and invocation

Follow the repository's [GPU performance tooling](../docs/GPU-PERFORMANCE.md)
where its conventions fit CPU work. Keep the CPU driver independent of GPU
contexts, window systems, fonts and the examples registry.

| Proposed file | Responsibility |
| --- | --- |
| `tools/cpu-drawing-bench.rkt` | Parse bounded options, identify the loaded library, warm up, run cases, publish one versioned JSON report. |
| `tools/cpu-drawing-work.rkt` | Deterministic fixtures, public drawing loops, case identifiers, work counts and untimed verification. |
| `tools/inspect-cpu-drawing.py` | Validate reports, recompute statistics, compare compatible runs and print a concise table. Use the Python standard library. |
| `tools/test-cpu-drawing-inspector.py` and focused Racket tests | Test invalid reports, statistics, counts, timing boundaries, fixture logic and deterministic output. |
| `docs/CPU-DRAWING-PERFORMANCE.md` | Reproduction instructions, sample interpretation, limitations and a dated before/after table. Link it from the maintainer docs index. |

Proposed command interface, run from the repository root after implementation.
Use the same Racket executable for compilation and execution.

```sh
racket -l raco -- make tools/cpu-drawing-bench.rkt
racket tools/cpu-drawing-bench.rkt --verify --json output/cpu-verify.json
python3 tools/inspect-cpu-drawing.py output/cpu-verify.json
racket tools/cpu-drawing-bench.rkt --warmup 2 --samples 9 --json output/cpu-before.json
racket tools/cpu-drawing-bench.rkt --warmup 2 --samples 9 --json output/cpu-after.json
python3 tools/inspect-cpu-drawing.py --compare output/cpu-before.json output/cpu-after.json
```

Run the two timed commands on their respective builds as described in §5.
Give every repetition its own filename. Support `--case NAME` for investigation,
list cases in `--help`, and reject impossible counts, unknown cases and
incompatible modes. `--verify` does a small deterministic pass through every
case and its checks. It must not be eligible for a timing comparison. A missing
or incompatible native library is an explicit failure.

Use the public bindings from the checkout's [main module](../skia-lib/main.rkt),
as the repository tools do, or explicitly resolve `skia` and assert it points
at the intended tree. Verify the actual source and native library locations
before reporting. A globally installed copy shadowing the candidate can make
two different revisions appear identical.

### 4.2 Stable workload definitions

Create a CPU surface with `make-surface`, obtain its canvas once, and prepare
paints, shaders, paths and geometry outside the measured loops. Use scoped
cleanup even when verification fails. Default to a white 256 × 256 surface,
opaque blue paint, antialiasing off and stroke width 1 where applicable.
Keep geometry inside the clip except where clipping is part of the test.
Version the workload definitions when any drawing or counting rule changes.

| Case | Work per full sample | Unit and purpose |
| --- | --- | --- |
| `rect`, `gradient-rect` | 32,768 draws of 5 × 5 rectangles at x cycling from 0 to 127, y = 16. Repeat with a shared red-to-blue linear shader. | Per draw. Compare plain and feature-bearing paints. |
| `circle`, `oval`, `point` | 32,768 of each. Radius 3 antialiased circles, small noncircular ovals and visible one-pixel points. Vary x and keep the geometry deterministic. | Per draw. Cover each one-paint entry point. |
| `line` | 128 passes over 256 independent segments on a 16 × 16 grid. Use origin (4, 4), spacing 15 and delta (8, 5). | Per segment and per public call. Exercise scalar validation. |
| `path` | 32,768 draws of the same prebuilt small closed triangle. | Per draw. Isolate the extra path handle. Exclude path construction. |
| `big-fill` | 4,096 opaque rectangles covering the entire surface. | Per draw. Control for native pixel work. |
| `batch-lines`, `replay-lines` | The same 128 passes of the line fixture, once with a prebuilt vector and `draw-points!`, once with a pre-recorded picture. | Per segment **and** per batch or replay. State the 128 calls and 32,768 segments separately. |
| `record-lines` | Create and finish a picture containing 256 individual line commands per iteration. Close each picture deterministically. | Per picture and per recorded segment. Specify whether teardown is timed. Keep replay separate. |
| `mixed-frame` | Repeat a deterministic chart-like frame with grid lines, markers, filled bars, a reused path and gradient, clipped and translated translucent overlaps. | Per frame, with an explicit operation inventory. Check whether a client sees a benefit. |
| `audited-frame` | Exercise a bounded output-page fixture with a raster group and a known reportable feature under the existing audit API. | Per page. Count callbacks and check report semantics. Label document generation costs separately from raster draws. |

For example, define one mixed frame as a clear, a scoped clip and translation,
32 grid lines, 64 bars, 128 markers, 16 translucent ovals, a gradient rectangle
and one path. Freeze the exact inputs, draw order, clear and save/restore policy
in the fixture. Choose and record fixed repetition counts for frame, recording
and audit cases after a pilot run. Include a small representative `skia/dc`
consumer if feasible, reported separately so its setup costs stay visible.

### 4.3 Measurement boundaries

1. Compile first. Resolve lazy symbols and warm every case using the same loop
   as the measured run. Clear or restore to a known starting state before each
   sample. Keep setup, readback, verification, printing and JSON outside the
   clock. Include frame clears and state changes when specified by the case.
2. Time one whole loop. Use direct calls inside it and avoid per-operation
   timers, counters, fresh fixtures and a generic dispatch table in the loop.
   Record monotonic wall time, process CPU time, GC time and the delta of
   `(current-memory-use 'cumulative)`. Reuse the native-free
   [timing/statistics helpers](../skia-lib/private/gpu-performance-util.rkt)
   where applicable. Keep report construction outside the allocation interval.
3. If forcing GC, do so once after warmup and record that policy. Let normal
   collection occur during samples. Keep every sample, including GC pauses.
   Report Racket bytes allocated, which excludes native Skia allocation and
   differs from retained heap size. Document fixed loop and measurement costs.
4. Compute ns/unit as elapsed milliseconds × 1,000,000 divided by logical work
   units. Divide cumulative allocation deltas by the same count. Use unrounded
   data for comparisons. Report median, nearest-rank p95, min and max across
   samples, with CPU and GC totals available. A p95 of sample averages measures
   run variability. It cannot describe the latency of a single draw.
5. After timing, read canonical RGBA bytes, check visible coverage and compare
   the result against the expected fixture. Compare the three line routes only
   for the deliberately equivalent grid. For recordings render a representative
   result outside timing. For document output check events and structure instead
   of hashing metadata-sensitive files.

Repeated opaque draws can hide a skipped or duplicated operation. Also verify a
short sequence of distinct, overlapping translucent draws and compare full
buffers at intermediate checkpoints. Fail on the first difference with case,
pixel coordinates and expected/actual channels. Keep images only on explicit
request. Use same-build comparisons, avoiding universal antialiasing goldens.

## 5. Evidence that survives the milestone

### Report and inspector

Write a small JSON object with `schema_version`, `kind`, `status`, `mode`,
`environment`, `source`, `config` and `cases`. Include the following evidence.

- Record OS, architecture, a comparable host identifier or CPU description,
  Racket version and VM, CPU backend, loaded native version and binary digest.
  Follow the [installed smoke probe](../skia-lib/tools/ci-package-smoke.rkt)
  for loader identity. Avoid publishing personal filesystem paths.
- Record the implementation revision, dirty state, content fingerprints of
  relevant source files, harness fingerprint, fixture version, surface format,
  dimensions, sample and warmup counts, GC policy and deterministic input seed
  if used. Distinguish the benchmark code from the code under test.
- For each stable case ID store logical unit, units per sample, public call
  count, raw sample deltas in ms and bytes, derived summaries, and verification
  results including a pixel digest where applicable. Keep verification and
  timing failures explicit. Replace a report only with a complete result and
  never let a failed run be mistaken for an earlier successful one.

The inspector should reject malformed, failed, incomplete or duplicate cases,
invalid counts, nonfinite or negative measurements, inconsistent units, missing
checks and incorrect summaries. Recompute the summaries and ratios. Treat
zero-duration measurements as insufficient for a speed claim. Compare only
matching hosts, runtimes, native builds, harnesses, workloads and configurations
for this milestone. Allow the implementation fingerprint to change. Explain
mismatches, including different pixels, and exit unsuccessfully without a speed
ranking. Test the inspector with small synthetic reports, including failure
cases and one known ratio.

### Before and after procedure

1. Establish checkpoint A with just the harness and characterization tests.
   Record the unchanged implementation's fingerprint and save a full run before
   editing runtime code. Preserve a minimal baseline source snapshot if needed
   for reruns. Share the installed native libraries and avoid duplicating native
   package trees. Keep reports in ignored output space.
2. Measure each subsequent checkpoint against A using the same harness. Compile
   each implementation separately. Confirm the selected modules and native
   binary in each process. If fixtures change, rerun A with the final fixtures.
3. For final evidence use at least two fresh processes per build, alternating
   A/B and B/A on the same otherwise idle host. Show per-process medians and
   the median of those medians for each build. Repeat noisy or contradictory
   runs and disclose the spread. Keep raw samples available locally.
4. Report original and candidate values together. Time saved is
   `100 × (1 − candidate / original)`. Speedup is `original / candidate`.
   Report allocation reduction separately. Never combine segment, frame,
   picture and draw units into one speedup.

## 6. Design of the checked raster path

### 6.1 Positive eligibility

Keep the general route as the default. Check eligibility at each **call**.
The canvas may be reused across dynamic scopes, and a mutable paint can gain
or lose GPU dependencies between draws. Keep audit decisions inside the audit
module and handle decisions inside the lifetime module.

| Question | Required for specialization | Otherwise |
| --- | --- | --- |
| Is the operation understood? | One of the explicitly wired single-paint procedures, or the separately tested path + paint variant. | Use `call-on-canvas`. A symbol supplied as `who` is insufficient authority. |
| Is this the right owner? | A valid ordinary CPU surface canvas, with target exclusivity checked. | Use the existing owner-specific path or raise its existing validation error. |
| Is audit state idle? | No live collector, outer audit canvas, allocation tracker, pointer-use scope, raster group, raster-loss sink or GPU raster scope. | Preserve the complete audit context, including dry runs and creator-thread checks. |
| Is lifetime state idle? | No outer destination, allocation/dependency collection or nested handle-use scope. | Keep normal association, dependency and destination handling. |
| Are all handles ordinary CPU resources? | Owned cells of the expected kinds, with no GPU binding or domain resource. Verify while borrowing atomically. | Let the general path perform all affinity checks, rejection or recording. |

`gpu-surface` extends `surface`. A specialized canvas can report a raster
backend. Neither `surface?` nor the backend symbol is enough. Exclude GPU
canvases, specialized owners and their borrowed targets, picture recorders,
PDF pages and SVG documents from specialization.

There is a second distinction in [raster-buffers.rkt](../skia-lib/raster-buffers.rkt).
`make-surface-from-info` and `call-with-raster-buffer-canvas` also construct
surface records. Start with surfaces created by `make-surface`. One way to
identify them positively is a private surface subtype with no extra fields,
constructed only there. Preserve printed diagnostics, predicates, inherited
properties and accessors. Avoid new public constructors or an eligibility
cache. If choosing a shared route for other CPU surfaces instead, first prove
the same lifetime, storage, pixel-format and borrow guarantees with tests.
In particular, an escaped buffer canvas must still expire.

### 6.2 Elide only unobservable work

Add a private idle-state predicate in `audit-trace.rkt`. Consult it **before**
constructing an audit canvas context or walking resource features. On an
eligible draw, the existing `audit-native-call` should see no canvas context.
Keep the native hook in place. Fail closed if there is relevant enclosing
state. Check any other parameters read by the selected native operations as
part of the implementation review.

Preserve `audit-allocate`, dependency collection, `after-native!`, paint
setter/reset behavior and recorder summaries. A paint created outside an
audit can be drawn inside it later. A captured output group may suppress the
collector while `raster-loss-sinks` still has a consumer. Keep bounded GPU
raster authorization, audit labels, event limits and the diagnostics for using
an inherited collector on another thread.

In `lifetime.rkt`, skip creation of `canvas-use` and the two handle-to-pointer
maps only after proving the selected draw needs neither. Leave
`lifetime-native-call`, recording affinity updates, GPU native scoping, setter
tracking and all non-draw operations intact. Never globally bypass
`audit-use` or `call-with-owned` just because the current thread is drawing
to a CPU surface.

### 6.3 Dispatch and borrow sequence

1. Keep one public implementation of each primitive. Validate geometry, path
   and paint in their original order with the existing helpers from
   [check.rkt](../skia-lib/private/check.rkt) and core. Preserve the call form,
   argument names, conversion to native floats and return of `void`.
2. Introduce a private fixed-arity entry point such as `call-on-paint-canvas`.
   Pass the checked paint handle and a single native drawing procedure to it.
   Share `canvas-owner`, `check-unborrowed-target!` and general dispatch with
   `call-on-canvas`. Factor out a continuation for an already checked owner if
   useful. Keep overdraw restrictions and specialized lease checks on the
   general route. Avoid constructing `others` until that route is selected.
3. In a private lifetime helper, borrow the surface and paint inside one
   `call-as-atomic` region. Recheck mutable eligibility there. Reuse shared
   checks from `call-with-owned` to avoid diverging validation rules. First
   run `check-live-pin!` and `check-live-fault!` for each handle in order.
   Preserve affinity decisions, creator-thread checks and closed-handle
   checks in their existing relative order. Never dereference a rejected cell.
4. Call `sk_surface_get_canvas` on the checked surface pointer for this draw,
   retaining its null check. Invoke the same `sk_canvas_draw_*` binding exactly
   once with the same arguments. Keep all participating handles reachable
   through the call with `void/reference-sink`. No pointer escapes, cross-call
   pointer caches, arbitrary user callbacks or loops over multiple draws in
   the atomic section.
5. Use an unambiguous internal handled/declined result. Decline only **before**
   drawing and enter the general path once, outside the attempted borrow.
   Propagate every exception. Never retry a failed native draw or use its
   return value to decide whether to draw again. Both routes share the native
   invocation and return the same public result.

Keep the borrow helper private to the implementation. Allow
`canvas-primitives.rkt` to reach only the necessary drawing helper through the
existing `canvas-primitive-internals` submodule. Keep raw ownership cells and
pointer accessors out of public exports.

### 6.4 Measure in small steps

| Checkpoint | Change | Evidence to collect |
| --- | --- | --- |
| A | Permanent harness and characterization tests. | Baseline, fixture outputs and variability before any optimization. |
| B | Simplify `draw-line!` alone. Replace the coordinate list, `for/list`, `append` and `apply` with four explicit `scalar` checks in x0, y0, x1, y1 order and a direct binding call. | Line deltas, unchanged errors and a rectangle control. |
| C | Pilot idle audit and destination scope elision on `draw-rect!`, initially retaining the general checked borrow. | Plain and gradient rectangles, full fill, recording and audit controls. |
| D | Add the fixed-arity checked borrow to the pilot. | Incremental benefit over C. Prove successful dispatch and each fallback before widening. |
| E | Reuse the helper for line, circle, oval and point. | Per-operation gains, transparent overlaps, mixed frame and consumer tests. |
| F | Try a separate surface, path, paint borrow, in that order. | Keep it only if path timings or allocation improve materially with no semantic or timing regression. Otherwise retain the generic path and record why. |

These are measurement boundaries. Fold intermediate experiments into the
simplest final implementation. Avoid permanent alternate modes, instrumentation
in the hot loop and duplicate generic implementations. If a new guard costs
more than it saves, narrow the optimization while keeping the safety check.

## 7. Correctness tests that stay in the repository

Add focused `cpu-drawing-pure-test.rkt` and `cpu-drawing-native-test.rkt`
suites under [skia-lib/tests](../skia-lib/tests). Register them in
[run-tests.rkt](../skia-lib/run-tests.rkt), following its existing split between
native-free imports and dynamically loaded native tests. Extend related suites
where they already own the fixtures. Keep repository-only tool tests outside
the installed collection.

### Prove which route ran

Exercise the actual private dispatcher with test-only probes that can tell an
accepted borrow from a decline and count calls. One option is to inject the
draw and fallback procedures into the same dispatch helper in a test submodule.
Verify that an eligible call succeeds once, an ineligible call falls back once,
and an exception in the selected draw never invokes the other route. Cover each
guard independently. Do not ship a user flag, a per-draw logging parameter or
global counters.

Render the same command sequence through both routes with identical CPU
settings. For example, use the generic `make-surface-from-info` route with
matching premultiplied RGBA8888, properties, color space and initial pixels if
it remains excluded. Otherwise use a private test harness that explicitly
selects the general implementation. Also compare the public benchmark against
the unmodified build. Two invocations of the same optimized code cannot serve
as independent reference and candidate.

### Regression matrix

| Area | Required behavior |
| --- | --- |
| Validation | Exact and inexact inputs, NaN, infinity, float overflow, overflow in rectangle edges, negative sizes or radius, zero dimensions, wrong types and several invalid arguments at once. Preserve exception class, procedure, argument label and precedence. Failed draws leave pixels unchanged. |
| Lifetime | Closed surface through an old canvas, closed paint or path, wrong-thread use of each handle, busy or faulted native leases, repeated close, GC pressure between calls and exception unwinding. Check successful reuse after recovering from an error. |
| Raster pixels | All six primitives, integer and fractional coordinates, antialiasing on/off, fills and strokes, gradients, transparency, blend, translated clips, save/restore, protected floors and layers. Compare bytes and canvas state after the sequence. |
| Aliases and special canvases | Two canvas wrappers for a surface, an exclusively borrowed target, expired specialized leases, overdraw restrictions and a raster-buffer canvas inside and after its dynamic extent. Exercise alternate formats through their supported readbacks. |
| Paint mutation | Draw, attach a CPU shader or effect, replace/reset it, close the original child and draw again as supported. Verify later recorded and audited use still reflects the current paint. |
| GPU affinity | A GPU surface or a CPU target with a GPU-affine paint must reach the general path. Check rejection on CPU, wrong-domain and expired-lease behavior, recording retention and subsequent eligibility after reset. Use existing mock domains for pure checks and existing hardware lanes for native evidence. |
| Recording and documents | Record outside an audit, finish and replay on raster, PDF and SVG. Check retained features, expected replay output, once-only callbacks, preflight suppression, event order, labels, event limits and strict policy rejection. |
| Nested audit | Exercise `draw-rasterized!` inside a recording with no collector, nested `draw-output-group!`, unknown/discarded features, and a collector inherited by another thread. Check losses survive capture and that the ordinary path is eligible again after unwinding. |
| Consumers | Run existing `skia/dc` drawing, replay and consumer regressions. Confirm composing through pict and plot preserves behavior without teaching them about the fast path. |

Use the existing [lifetime tests](../skia-lib/tests/lifetime-test.rkt),
[audit fixtures](../skia-lib/tests/output-audit-native-test.rkt) and
[output group tests](../skia-lib/tests/output-group-native-test.rkt) as starting
points. In particular, check the distinct `point-sprites` feature for
`draw-point!` as well as geometry events for the other primitives.

## 8. CI and validation

Add the Python inspector tests to `PYTHON_CHECKS` in [tools/ci.py](../tools/ci.py).
Run a short headless `--verify` and inspect its report in an existing CPU lane
with native libraries available. Ensure it measures the intended source or
installed package in that lane. Keep the pre-native pure suite working with
no Skia library installed. Respect the repository's existing package layout
and [house style](../house-style.md).

Use CI for correctness, valid measurements, coverage and reproducibility.
Keep timed comparisons on a quiet machine. Shared-runner timing and allocation
values vary with VM, host load and native version. Preserve existing GPU jobs
and their acceptance checks. No new required hardware job is needed.

Run these checks from the repository root in addition to the commands in §4.
Use the same configured Racket installation as the project. Compile new
dynamically required tests explicitly.

```sh
racket -l raco -- make skia-lib/run-tests.rkt skia-lib/tests/cpu-drawing-pure-test.rkt skia-lib/tests/cpu-drawing-native-test.rkt
racket skia-lib/run-tests.rkt --pure
racket skia-lib/run-tests.rkt
python3 tools/test-cpu-drawing-inspector.py
python3 tools/static-check.py
python3 tools/check-package-layout.py
python3 tools/test-public-api.py
python3 tools/test-api-inventory.py
python3 tools/test-release-scope.py
git diff --check
```

Check test discovery and any count-sensitive tooling after adding suites.
Investigate changes in API or release-scope checks before adjusting fixtures.
Preserve the public export baseline. Report available local GPU checks and
pending platform coverage separately from CPU results.

## 9. Decision and handoff

**Required for acceptance**

- Both execution routes have positive test coverage. All new parity, lifetime,
  audit and recording checks and the applicable existing suites pass.
- The permanent benchmark, verification mode, inspector and reproduction guide
  work from a clean checkout with the usual native prerequisites. Errors and
  mismatched evidence cannot produce a successful comparison.
- Comparable measurements show a repeatable reduction in time and allocation
  on common small draws. There is no unexplained repeatable slowdown in the
  mixed frame, full fill or fallback controls. No public API change is needed.

**Suggested review targets** on the same host as the baseline are at least
15% lower median time and 30% fewer Racket bytes per draw on at least three
of rectangle, line, circle and gradient rectangle. Investigate any repeated
slowdown above 5% against run-to-run variability. These are engineering goals
for review, never timing assertions in CI. A large fill may see a smaller
benefit because pixel processing dominates. If the generality of a change
does not pay for itself, keep the harness and the smaller proven improvement.

Record a compact before/after table for every case, the commands, build
identities, host, variability, test results, exclusions and limitations in the
maintainer guide. Explain when the existing line batch or reusable picture
is appropriate and show recording cost separately. Keep generated reports,
images, compiled artifacts and native binaries out of the change. Remove only
temporary copies created for this work.

## 10. Implementation prompt

Copy this into the implementation thread.

```text
Implement the CPU drawing performance milestone in
plans/skia-cpu-drawing-performance.md in skia-for-racket. Read the plan and
house-style.md, check the current branch and working tree, and preserve
unrelated work. The exploratory measurements at 057f19ba are motivation.
Verify the current code and establish a fresh baseline.

Build the permanent headless CPU benchmark, JSON inspector, verification
fixtures and tests first. Run them against the unchanged implementation and
save compact local evidence before modifying the drawing wrappers. Measure
elapsed time, CPU, GC and Racket allocation per unit. Cover individual
primitives, large fills, equivalent line batches, recording and replay,
a mixed frame and audited output. Verify the loaded sources and native
library, check pixels and audit semantics outside timed loops, and reject
incomparable results. Keep full timing runs out of required CI thresholds.

Then implement the private checked raster fast path in measured stages.
Isolate the draw-line! scalar cleanup, pilot draw-rect!, then cover
draw-line!, draw-circle!, draw-oval! and draw-point!. Evaluate the separate
draw-path! borrow and keep it only if justified. Skip unused audit,
destination and handle-map work only when eligibility is proven for that
call. Retain the general route for every other case, including recording,
PDF/SVG, GPU-affine inputs, active audit or loss tracking, specialized and
ambiguous targets. Preserve validation order, thread and lease checks,
atomic lifetime protection, pointer reachability and existing native hooks.
Never cache a canvas pointer or retry a draw after an exception.

Add permanent route, parity, error, mutation, lifetime, recording and audit
regressions. Register pure and native suites and a short CI verification.
Run the plan's checks and repeat the baseline/candidate measurements in
fresh processes on the same host. Document how to reproduce the results in
docs/CPU-DRAWING-PERFORMANCE.md. Report per-case time and allocation changes,
controls, test results, any regressions, deferred cases and unrun checks.

Keep the public API, package layout and native binaries unchanged. No new
batch API or unsafe mode. Minimize disk use and clean up temporary copies.
Leave the implementation for local review. Do not commit, push or publish.
```
