# 0.78b — Review rationale and maintenance

## December 19 — Review release decisions separately from routine edits

The current ledger keeps each capability decision, its fingerprint and the
release policy. It no longer records every file in the source packages. The
earlier entries below describe the review process at the time of each change.

The Direct3D merge at `19b4d363` added two layouts, two constructors and two
lazy foreign procedures to `skia/unsafe/gpu`. Racket CS 9.4.0.10 on macOS
reported these six additions and no other native signature changes. The
native snapshot and binding index now include them. Reflection did not call
the Direct3D procedures.

## December 19 — Linux AArch64 native update

Only the Linux AArch64 package moves to 1.1 and SkiaSharp 3.119.4.
The new library matches the official NuGet member and retains the m119
bootstrap interface. Both Linux natipkg architectures now load managed
Fontconfig. The five other Skia libraries and all HarfBuzz libraries are
unchanged. This update changes no public bindings or qualification matrix.

## December 18 — Linux natipkg on released Racket

The Linux x86-64 package now requires draw generation 3 on natipkg to
match Racket CS 8.18 and 9.3 and avoid a duplicate `libcairo.so.2` at
installation. Both release installers and their matching catalogs return
to the CI matrix, bringing the gate to 77 jobs and 84 artifacts.
All six native manifests record the new shared lock digest. Only Linux
x86-64 changes its dependencies. The libraries, notices, redistribution
approvals and public API are unchanged.

## December 17 — 0.80 CI review

The 17 feature workflows now link both contributors to the `skia` collection.
The GPU source check covers both directories. Installed-package checks locate
the adapters by package name and verify native loading from the core package.
The catalog rebuild checks use the same signed macOS inputs twice. They
exclude the root `.gitignore` that Racket omits and check removal of both
native files from the shared library directory.

The two Linux natipkg jobs for draw generation 3 are replaced by one
generation 4 job using the dated Racket 9.4.0.10 installer and catalog.
The eight other catalog jobs retain CS 8.18 and 9.3. The resulting gate
requires 76 jobs and 83 artifacts. Native Git pins, component approvals,
API capabilities and release status are unchanged.

## December 17 — 0.80 source review

Starting from `2e71d072`, the source review now covers all four package
directories, including the core loader and binding declarations, plus
the macOS thinning script, direct native snapshot and reference checks.
Both Unix installers now read the repository checksum file before
extracting native libraries into the core package.
The six native package pins include the maintainer's Linux AArch64 and
Windows ARM64 redistribution decisions. Those decisions do not qualify
either platform at runtime. The Fontconfig notice remains a follow-up.

Of the 140 capability records, only `images.raw-storage` changed. The new
`sk_image_new_raster` binding is available in `skia/unsafe/native` for
callers that manage storage and callbacks. The unrestricted safe API
remains excluded. All 140 resolutions and the comparison pins are unchanged.

The four experimental modules extend the 0.78c contract. The original 61
modules retain their export shapes. The API workflow links both parts of
the collection and installs both native libraries before reflection. The
ordinary headless and GUI probes still require missing library overrides.
The historical stage identities below refer to their respective baselines.

## December 15 documentation font distribution

Only Noto Sans, Noto Sans Arabic and Noto Sans Hebrew ship with `skia-doc`.
The original four input records remain frozen in the generation-1 native lock.
The reviewed split in `tools/catalog_fonts.py` excludes the Japanese font from
source archives and all rebuilt package forms. CI stages it separately before
network denial. Its pinned digest, positive glyphs and advances are required
alongside the three installed fonts in each catalog lane. The native package
trees, platform selectors, public API and release matrix are unchanged.

## December 14 native package branches

The three source packages remain on `skia-for-racket/main`. Each platform
package now has its own branch root in `skia-libs`. The pinned trees match all
115 original files, including licenses and notices. The source archive checks
reject the former native roots. The four approved fonts remain in `skia-doc`.

The catalog assets job adds one required anonymous public branch check.
The reviewed workflow hash and step positions change for this job only.
The matrix still has 77 jobs and 84 artifacts. Every staging run reconstructs
the native Git trees from bounded ZIP entries offline. The final gate checks
the trees and all ten lanes' pins alongside existing SHA-256 receipts.
The install rehearsal checks the source commit separately from the selected
native commit. No platform, API, runtime dependency or release approval changes.

## December 14 CPU raster drawing

Six existing geometry procedures can borrow ordinary CPU surfaces and paints
directly. The path variant also borrows its path. Review covered the scoped
audit guards, thread and lease checks, GPU attachment transitions, unchanged
native calls, general dispatch and regression tests. The CPU CI job verifies
fixtures and reports without imposing timing limits. The benchmark and
[measurement guide](CPU-DRAWING-PERFORMANCE.md) are maintenance inputs.
No export, capability classification or backend requirement changes.

The source review also accounts for two earlier changes since the previous
ledger update. Commit `057f19ba` renders the existing license conjunctions as
binary Racket forms and tests that rendering. Commit `8034dc2c` disambiguates
reference tags and removes duplicate module and export declarations. These
changes preserve native payloads and the public API.

## December 11 single repository for catalog packages

The maintainer chose one Git repository for the three source packages and the
three native packages. Copy the 115 prepared package files unchanged and use
Git attributes that preserve the native binaries and notices. All six catalog
sources now use a subdirectory of `skia-for-racket` and the same commit.

Keep the three explicitly named native roots out of the source archives.
Catalog staging and the final release verifier compare the tracked native
directories with the package archive member lists and bytes. Catalog metadata
is evaluated in fresh directories so it cannot load checkout bytecode from a
different Racket version. The Git install check verifies the installed commit
for the three source packages and the selected native package. Refresh the
reviewed tooling and documentation hashes for this layout. A fresh release
workflow must qualify the resulting commit.

## December 11 GPU validation path repair

CI at `399b2622` and `bea4e7f5` exposed maintenance-tool paths left over from
the package split. Resolve both the EGL compile inventory and CPU doctor
launches through the shared repository-layout helper, and deduplicate the
resolved compile paths. Read benchmark fingerprints from `skia-lib` for
examples/private sources and from the maintenance workspace for tools,
preserving the logical names in existing performance receipts.

The headless orchestration regression now covers both EGL surfaces with the
split layout and checks that every module compiled or launched exists. A
native-free Racket test checks all eight fingerprints from an unrelated working
directory. The installed-package CI sequence runs it before native installation.
Review the changed tool/test fingerprints together. Native pins, API contracts,
GPU requirements, stress sizes, capability decisions, and publication policy
are unchanged. Local checks do not replace the four required GPU CI lanes.

## December 10 drawing-name revision

The maintainer requested a consistent trailing `!` for procedures that mutate
a drawing destination. Rename all 40 public drawing procedures, including
`draw-shaped-text!` and `draw-output-group!`, with the bang after variant
suffixes. This intentionally breaks the previous spellings; there are no
compatibility aliases. The 61 affected export entries retain exactly the same
arity masks, required keywords, and accepted keywords.

Review the matching implementation, call sites, examples, documentation,
capability anchors, API snapshot, Reference inventory pin, and checker fixtures
together. Error names and output-audit operation names follow the new public
spellings. Racket Draw methods, local non-procedure values, and image asset
filenames keep their existing names. File I/O, parameters, and callback scopes
also retain their conventions. Refresh the affected source fingerprints and
capability hashes without changing capability decisions, native pins, historical
capture metadata, or release evidence requirements. This source review is not
publication approval or new cross-platform execution evidence.

The manual rebuild also exposed one companion-manual invocation still using
the old `skia/scribblings` collection path. Correct that invocation to
`skia-doc/scribblings` and check the package owner in its existing regression
test so the full documentation gate can validate the renamed bindings.

## November 24 cold Pango and installed-workspace repair

At `98ce0078`, all ten catalog lanes, Acceptance and API inventory passed.
The remaining main-CI failures exposed two independent prerequisites. Bare
loading of the font-description bridge on Windows did not preload GLib as
Racket's own Pango module does. The bridge now requires that declared draw-lib
module before loading Pango; it still performs description parsing only and
stays behind the existing lazy font-name parser. No font map, layout, GUI,
Skia/HarfBuzz initialization or additional native distribution is introduced.

The first existing native font-parser case now also starts a fresh Racket
process, verifies the parsed fields before racket/draw or racket/gui/base is
declared, and checks the child version. This preserves all 22 native suite cases
while exercising the cold-load path instead of relying on earlier draw setup.

CI's maintenance workspace now includes `.gitattributes` and `.gitignore` beside
the installed packages. A real subprocess regression executes the failing VCS
contract from that workspace after deleting its source fixture, and proves
either missing metadata file still fails. The common CI path uses this helper;
no package tests or GPU gates are omitted. Deliberately review the affected
source/test/documentation fingerprints, including both historical and concrete
font-bridge paths. Add the installed-workspace regression in `tools/test-ci.py`
to the frozen input set (1,656 reviewed paths). Historical API captures, all
capability decisions, native pins/payloads, workflow sources and full release
evidence policy remain intact.

## November 23 dependency-staging repair

Review of `b11a6ef9`'s CI failure found a test selecting an arbitrary ZIP after
the source split. It now targets each named native archive explicitly and
separately checks all three source archives. Neither receipt error matching nor
archive/checksum rejection is weakened.

Dependency staging freezes the selected release catalog in Racket's directory
format before archiving. Three bounded attempts per phase, with a 15-minute
per-attempt limit, preserve the same catalog checksum set. Racket's `--state`
reuses verified completed packages and rejects corrupt downloads. Staging uses
an explicit private download-cache parameter and an isolated addon/user home.
Windows exports Python's default verified certificate roots to an owned PEM
file and uses Racket's documented TLS-source parameter for the staging process.
Certificate and hostname verification remain enabled. Persistent failures stay
failures; attempt records and bounded log tails survive preparation
failure. Actual local HTTP/TLS probes cover both released Racket versions.

This deliberately reviews the staging helper, orchestrators, tests, status
documentation and their source fingerprints, adding `tools/catalog-raco.rkt`
to the reviewed input set. Native libraries/locks, source packages, public API
captures, all 140 capability decisions, workflow sources, the full release graph
and evidence requirements are unchanged. Local probes do not certify execution
on Windows or natipkg, and do not replace their CI lanes or the manual gate.

## November 23 managed Windows amendment

The maintainer requested a Windows native package after `c8cf88a0`. The existing
`skia-native-win32-x86_64-1` identity becomes the third managed native package;
`skia-lib` adds its x86-64-only Windows selector. Source/docs/meta roles, fonts,
public API, both upstream pins and all 140 capability decisions remain intact.
The reviewed lock extends the approved SkiaSharp redistribution basis to the
same locked Windows DLLs. macOS/Linux native bytes are unchanged; their manifest
lock hashes and project review text reflect the new distribution set.

The optional direct NuGet installer stays available for development. Managed
Windows data takes precedence, and a broken or missing installed generation
cannot use that cache to hide an incomplete package installation. Discovery,
package lookup, hashing and native loading remain lazy; explicit overrides win.

Six candidate sources replace five. Catalog Windows lanes now use ordinary
setup and the shared managed lifecycle, including native metadata/payload
retention in source/built/binary-library forms. The old route-specific installer
checks are replaced by those managed requirements and exact Windows DLL
archive/member hash checks; old direct-route receipts are rejected. Loose DLLs
and raw NuGets remain excluded from retained evidence, while the reviewed
Windows native ZIP joins the exact candidate archive allowlist. Source-archive
native exclusions and receipt-only push/PR uploads remain strict.

All 77 required jobs and 84 artifacts remain. No workflow runner, version,
permission, resource bound, public API capture or capability decision changes.
The new Windows documentation and affected source/checker fingerprints are
reviewed deliberately. Local metadata/PE/foreign-target tests do not establish
Windows execution; fresh Windows CS 8.18/9.3 and the full manual gate remain
required. No publication is authorized by this amendment.


## November 23 Git package-boundary review

The revised plan explicitly accepts three source packages and two native Git
package directories. Public module paths stay `skia/...`; their physical source
root is now `skia-lib`. `skia-doc` owns fonts, manuals, tutorial copying and
Scribble/font-dependent tests. The standalone font package is eliminated.
The runtime has no documentation build dependency. Installed doctor/acquisition
helpers are retained and compared with their canonical maintenance sources.

Review preserves all 140 capability decisions, the historical 0.78b/0.78c
inventory stages, the existing public API captures, Racket 8.18/draw-lib 1.22
minimums and SkiaSharp 3.119.1/HarfBuzzSharp 8.3.1.2 pins. All three current
source-package version assertions are 0.79. No API capture or capability decision
is regenerated. Concrete package files, font data/notices, new ownership guards,
Git-source preparation, and the revised runbook join the frozen input set.

The workflow comparison preserves the same 77 executing jobs and 84 artifact
identities; only reviewed workflow source hashes change. Commands use concrete
package paths and explicitly test `skia-lib` and `skia-doc`. Installed CI copies
maintenance tools beside the installed package directories so their feature
probes execute those installed libraries. Source verification covers all three
source packages. Pages uses `skia-doc/doc` and the existing deployment policy. The sixteen
Windows developer-installer calls explicitly target the `skia-lib` directory.
The GPU source guard scans the concrete library tree and still requires its
integration modules. Raster DC/canvas source fingerprints resolve the same
concrete ownership; the CPU rehearsal exposed and corrected their remaining
old-root lookup. Required source-set and pixel checks remain intact.

Catalog receipts now bind three source archives plus two native archives. The
archive-generated source identity is removed from installable packages; exact
source-set identity lives in an external receipt. Copied-directory checks and
fresh source/built/binary-library round trips retain network denial, managed
provenance, ABI/loader negatives, updates, rollback, scopes and removal. Added
checks enforce independent library installation, later documentation addition,
independent removal, procedural AV/default-font coverage, mandatory Noto tests,
and registered manual navigation. Racket deliberately omits manuals and their
registrations in binary-library form; that format must instead preserve fonts,
notices, all 43 editable assets and the copier. Source/built forms must build and
link all 25 manuals. This tested distinction is recorded, with no metadata trick
to bypass Racket's stripper.

The prior successful `7693d907`/`45096827302` attempt-2 evidence is baseline only.
The strict full manual gate must execute the changed committed layout. Ordinary
Git `?path=` sources and resolved repository commits need an additional public
fetch check after separately authorized repository publication. No new release
framework, external publication or renewed licensing investigation is implied.

## Baseline and scope

This integration starts at GitHub commit
`4a6082274e06456aa385fa9337c31528f2f44a4a` (Update release-scope).
It preserves the 0.77c GPU diagnostics and retained GL interfaces, the owned-EGL
CI probe correction, and the deliberate review-ledger update. No GPU driver,
callback provider, ownership guard, or native dependency is replaced.

The historical numeric library package version was **0.78** and the inventory/review stage
is **0.78b**. The pinned comparison stays SkiaSharp 3.119.1 / m119; the minimums
stay Racket 8.18 and draw-lib 1.22. The capability-family denominator and public
module set are unchanged. Only `colors.xyz-ops` and `surfaces.null` receive new
capability decisions. See [the generated counts and decision map](RELEASE-SCOPE.md)
rather than treating binding counts as a feature-parity percentage.

## 0.79 packaging integration review

The current source package is 0.79. All 140 capability decisions and the frozen
0.78c public API snapshots remain unchanged. Packaging adds private lazy pair
discovery, isolated data packages, complete pinned component/font notices,
catalog staging, ordinary full-doc setup and bounded installed tests. A small
existing picture/pict rounding bug was exposed by the required catalog bridge
test and fixed without an API or graphics-feature addition.

Current-package version assertions/fixtures were deliberately advanced to
0.79; the historical API-policy version, Racket 8.18 / draw-lib 1.22 minimums,
native pair and all existing release evidence checks are retained. The release
graph adds eleven Catalog packaging jobs/artifacts and preserves the existing
sixty-six jobs. Its fourth gate compares exact source/native/font archives and
rejects pending redistribution review. The new packaging implementation,
notices, tests and runbook are added to the frozen source input set; this is a
source review, not substitute execution evidence. See
[CATALOG-VALIDATION.md](CATALOG-VALIDATION.md) for local results and unresolved
external qualification. No old capability or API capture is regenerated.

## Windows acquisition amendment on November 22

The maintainer authorized an explicit pinned NuGet installer exception for
Windows, retaining macOS/Linux dependency-driven native installation. The
source metadata removes the Windows native dependency, the generator explicitly
limits distributable natives to macOS/Linux, and the asset verifier requires
that exact three-package native/font set. All six upstream inputs and both
native version pins remain unchanged. The reviewed lock binds this distribution
policy and the amended redistribution record without approving redistribution.

Windows installation stages source with `--no-setup`, explicitly acquires both
NuGets, then runs full docs-enabled setup. The installer validates bounded ZIPs,
metadata, PE identity and exact archive/member hashes before replacing an owned
pair outside package contents. Its private directory, acquisition provenance,
scope shadowing, repair, rollback and explicit removal are tested. The existing
legacy `--root` route remains available to developer/ABI/GPU validation.

The 16 Windows feature workflow installer calls now explicitly pass their
original checkout destination. Review the changed installer commands and workflow
fingerprints while retaining every job, runner, version, required step and
artifact. The graph remains 77 leaf jobs and 84 required artifacts. No actions,
permissions, caller gates, artifact limits or historical API snapshots change.
The release verifier additionally rejects retained Win32 library DLLs, their
native package ZIP and raw NuGets. Catalog Windows receipts must prove direct
acquisition of the exact pins and binary exclusion from all three rebuilt
package forms, alongside the existing full setup/DrDr/rendering checks.

The source-review ledger includes the direct installer, launcher, pure tests,
policy checks and installation documentation. Updating their deliberately
reviewed fingerprints does not certify Windows execution. New Windows CS
8.18/9.3 execution and the full single-attempt release gate remain required.
The earlier green automatic matrix at `a37d0f8b` is evidence for the original
managed Windows route, preserved separately. Publication remains unauthorized.

## Maintainer licensing decision on November 22

The maintainer approved redistributing unmodified binaries from the
[SkiaSharp project](https://github.com/mono/SkiaSharp), with original licenses
and third-party notices included. The bound review and native lock record that
decision. Transitive qualification is supported by the ten verified catalog
lanes at `cc9bb585`; the resulting reviewed candidate still needs the full
manual release gate. Changes here update attribution, review metadata and their
explicitly reviewed source fingerprints. Native inputs, notices, public API,
workflow policy and the 77-job/84-artifact evidence requirements are unchanged.

## The two resolved capability decisions

`colors.xyz-ops` is now **supported-with-limits**. The two formerly unbound C
functions are implemented as `xyz-d50-concat` and `xyz-d50-invert` in the existing
color-space module. They use immutable, detached row-major vectors, checked
binary32 inputs, separate input/output buffers, explicit multiplication order,
finite-result handling, and native inversion failure as `#f`. No encoded-pixel
color conversion follows merely from matrix arithmetic. The new suites specify argument and native acceptance checks; only an actual
successful run establishes Racket/native execution evidence.

`surfaces.null` is now **intentionally excluded**, not supported or equivalent.
The pinned native null surface has no image snapshot and unknown image info;
its canvas is a no-draw canvas. The public alternative remains the existing
`call-with-nodraw-canvas` for callback-scoped diagnostic authoring. That borrowed
canvas is not an image surface, produces no output, and expires on return/error.
A persistent storage-less surface needs a concrete consumer and separate
ownership, snapshot, format, and output-audit decisions before being added.
The factory remains unbound. [Detailed contracts, rationale, tests, and pinned
sources](SMALL-GAPS.md) explain this boundary.

The checked ledger therefore has no **pending in-scope** family. This is policy
closure, not a claim that an excluded factory was implemented. Deferred work
and supported-with-limits restrictions remain visible.

## Earlier reconciliations retained

The `colors.float` family remains **racket-equivalent**: `color->color4f` accepts
packed ARGB through the existing color API, while `color4f->rgba` and
`color->argb` supply the explicit quantizing reverse direction. Extended RGB
requires an explicit clipping policy. The two native packed-color convenience
functions remain unbound. Their pure tests do not claim Skia binary32 parity,
color-space conversion, or tone mapping.

The GPU memory-dump and retained-interface families remain supported-with-limits.
Context-local reports are not process memory or total VRAM. Owned EGL is desktop
OpenGL; GLES/WebGL selection still requires a matching host and an exercised
native build. Existing GPU tests and required acceptance steps are retained.

Native file/buffered typeface and codec entry points are not silently promoted
to long-lived live-Racket-port-backed consumers. Scaled/subset codec support
remains negotiation queries, not unrestricted scaled/subset pixel decoding.
Existing incremental, scanline, and full-image contracts remain distinct.

## Deferrals and exclusions

Vulkan remains G1/G2; native-version migration remains U1; variable axes and
color palettes remain U2; Graphite remains U3; numeric HDR and physical HDR
presentation remain separate H1 questions; XPS remains X1, not a PDF equivalent.
The earlier exclusions for unrestricted annotations, raw aliases/pointers,
arbitrary texture/storage ownership, unsafe data memory, and managed .NET glue
are unchanged. The null-surface exclusion is additional and explicit.

No new capability family, native-ABI upgrade, public pointer API, graphics
backend, or source-to-runtime evidence promotion is hidden in this review.

## Machine-checked maintenance

`api/release-scope.json` records one decision and capability fingerprint per
family. The scope policy has its own fingerprint. The `source_hashes` field
uses the explicit `REVIEW_FILES` list in [release_scope.py](../tools/release_scope.py).
It covers the upstream and binding baselines, public API policy and snapshots,
release candidate policy, native versions, archive checksums, runtime pins
and redistribution review. Each path is relative to the repository root.

Ordinary code, test, tool and manual edits require no ledger update. The
verifier still discovers production modules, checks binding registries,
public declarations and test references, and compares generated reports.
It compares inventory fingerprints before and after the pure suite within
each run. These fingerprints stay out of the committed ledger.

When a protected input changes, review the diff and update only its matching
digest. For example, use `shasum -a 256 api/public-api-native.json` after
checking the reflected API changes. For changes to capability scope, review
the affected decisions and policy as well. Run the checks below. Public API
reflection, native tests and release qualification remain separate checks.

The 0.78b installer accepts only the exact, clean starting commit above. It
validates the old inventory and review, applies narrowly scoped changes in a
temporary local source checkout, regenerates the two reviewed decisions and
hashes, and runs source regression checks before applying a standard Git patch.
It is a one-time stage integration, not an ongoing auto-approval command.
Unrelated capability decisions and historical evidence remain unchanged.

```bash
python3 tools/validate-release-scope.py --check --require-no-open-gaps
python3 tools/validate-release-scope.py --racket /path/to/racket --require-no-open-gaps
python3 tools/validate-small-gaps.py --racket /path/to/racket
```

The no-open-gaps gate should now pass its source-policy checks. It does not say
that the native or rendering tests ran. The focused validator independently
requires the new Racket/native suites unless explicitly asked for `--source-only`.
The `--write` switch on the release-scope verifier still writes only Markdown
after the frozen review passes; it cannot approve input drift.

## Remaining release gates

**0.78c** must stabilize public exports/signatures and documentation.
**0.78d** must establish current isolated installation, supported-platform and
minimum-version execution, CPU/GPU/document and real-consumer acceptance, and
one authoritative mandatory-lane release decision. No 1.0 tag, branch-protection
change, physical HDR verification, or complete Skia/Cairo parity is claimed.

## 0.78c integration — public API stability

The separate 0.78c public API baseline starts from `cc6e63c3e14a9059b326f515ee01fd2b582c123f`. The maintainer supplied an all-green-CI assumption for that implementation baseline. No production drawing/binding module or capability-family decision is changed. The source/capability catalogue keeps its 0.78b identity; the public API policy and real reflected snapshots carry their own 0.78c identity. The snapshots, checker, fixtures, examples and contract documents are added to this frozen review input set deliberately. A current `tools/validate-public-api.py --racket ...` full pass is required, not inferred by this source-only ledger. Release readiness remains the independent 0.78d decision.

## 0.78d integration — one current execution gate

The candidate coordinator starts from `705a090d287a8a2887eb2cb4f33b43961626c6e4`, accepted under the maintainer’s all-green assumption. It changes no Racket implementation, public signature snapshot or capability-family decision. Its explicit exhaustive workflow policy, checker, tests and documentation are new frozen review inputs. The 0.78b and 0.78c audit identities remain intact. Only a fresh complete **Release candidate** run can validate this candidate; the source ledger continues to report `release_ready: false`. No publication permission is implied.

## Unreleased API revisions and regression repairs

The source fingerprints are refreshed for the unreleased API revisions through
`8131210` and the following regression repairs. Public names and calling forms
remain unchanged by these repairs. The native dependency pins, minimum versions,
capability dispositions, release policy, and resource limits also remain unchanged.

Two capability descriptions already changed during the API revisions:
`paths.remaining-convenience` no longer exposes the internal PathOps bounds query,
and `text.blob-runs` records the originating shaper and its lifetime requirement.
Their fingerprints and explanatory reasons now match those existing contracts;
neither receives a different support status or release disposition.

The implementation repairs correct the direct-raster surface argument order,
the Metal backend identifier, and fallback-font snapshot sharing for connected
text shaping. The review also includes the existing pixmap color-space binding
in the FFI inventory and updates stale test fixtures and validation metadata to
the current API. Package compilation now excludes ignored downloads and generated
output, so local archived source fragments are not compiled as library modules.
No source test, input-drift check, or execution requirement is disabled.

Fresh runtime reflection corrects 17 headless snapshot entries from value exports
to syntax-backed procedure exports, matching Racket's representation of the
keyword procedures introduced by earlier API revisions. Every name, phase,
procedure kind, arity, and keyword set matches the prior snapshot. The GUI
snapshot and generated call-boundary report are unchanged. The Reference pins
are updated to the corrected headless snapshot; the historical initial-capture
record is preserved.

The Pages packaging step also copies the code stylesheet and the embedded-font
stylesheet required by the rendered manuals. Its workflow fingerprint is
refreshed without changing the release graph, jobs, or acceptance requirements.

The macOS acceptance follow-up corrects the live-stream probe to pass encoding
options only to their supported formats and uses the render-canvas suite's
current case count in frame-reuse validation. The reviewed probe and regression
test fingerprints are refreshed for these acceptance-only repairs. The existing
image, capture, reuse, and resource-limit checks remain unchanged; no public API
or production drawing code changes are included.

This refresh records source review, not release certification. Current test and
documentation-validation results must still be established independently, and
macOS execution does not establish Windows or Linux acceptance. The historical
audit identities and `release_ready: false` are preserved.

## Opt-in Metal presenter timing

The Metal layer and presenter source fingerprints now include optional CPU-side
timing spans. `SKIA_METAL_PRESENTER_TIMING=1` plus an interested debug receiver
enables compatible GUI log events for context entry, layer setters and transaction
commit, `nextDrawable`, target wrapping, submission, and retirement. Disabled
timing reads no clocks and emits no events. The existing native operations,
ordering, ownership, waits, acquisition policy, scheduling, public API, and
resource limits remain unchanged; no application or game simulation is modified.

The presenter tests cover timing gates and result/error/escape preservation, and
the live normal-frame case now exercises timing both off and on while retaining
its exact submission, no-readback/no-added-wait, and cleanup checks. This review
does not identify the cause of any game's stutter or claim GPU execution timing.
Capability decisions and historical release certification remain unchanged.

The same opt-in now supports a separate `skia-metal-presenter-state` topic for
copied layer geometry, scale, drawable size, window occlusion, and local drawable
lease counts. Observations bracket the existing layer updates and acquisition;
they also follow lease release. All setters still run in their original order,
and no observation controls visibility, acquisition, or presentation. Disabled
or unsubscribed observations perform no native reads. Pure and native tests
cover these gates, the record fields, failed diagnostic reads, stable geometry,
and zero local leases after release. These are diagnostic capabilities, not a
rendering-policy change or evidence of compositor completion.

An independent, default-off `SKIA_METAL_SKIP_UNCHANGED_LAYER_SETTERS=1`
experiment compares current native geometry immediately before each frame,
contents-scale, and drawable-size setter, omitting only equal values. The
default path performs no new comparison reads and still calls every setter.
Without the second experiment below, the transaction remains in both modes.
Acquisition, submission, resource
ownership, scheduling, public API, and limits are unchanged. Pure tests check
the gate and fresh comparisons; native tests exercise both modes for stable
frames and real resize, with the same submission and cleanup assertions.
This records the experiment's scope, not a proven performance improvement.

The additional, default-off `SKIA_METAL_SKIP_EMPTY_LAYER_TRANSACTIONS=1`
experiment takes effect only with the unchanged-setter switch. It adds a
current-native-value preflight; when all three values match, it omits the
presenter's update transaction entirely. Actual changes still take the existing
transaction path, including disabled actions and ordered setters. Neither
default nor setter-only mode performs the preflight. Creation, teardown,
drawable ownership, scheduling, GPU work, public API, and limits remain
unchanged. Pure tests cover all switch combinations and preflight errors;
native tests cover stable frames and actual resizing, including the required
setter/commit events, submission order, and clean retirement in each mode.

The independent, default-off `SKIA_METAL_COCOA_TRACE=1` diagnostic reads live
Racket flush-suspension/event-pump flags and observes main Core Foundation
run-loop phases around drawable acquisition. It requires a receiver at presenter
creation and uses a separate copied-state topic. It does not modify installed
Racket modules, replace callbacks, add wakeups, pump events, flush transactions,
or alter frame/GPU policy. Private-state failures are explicit diagnostic errors.
Pure tests cover gating, live snapshots, cleanup, and failed installation/reads;
the live suite adds an off/on case checking actual run-loop progress, paired
snapshots, unchanged submission, and clean resource ownership. Test counts and
the presentation inspector are updated; public API, limits, and release
certification remain unchanged.

The independent developer helper `tools/gc-trace.rkt` adds default-off
`SKIA_GC_TRACE=1` collection of individual Racket GC records. It is not imported
by rendering modules, requests no collections, and leaves application/simulation
code untouched. It preserves payload wall/CPU times and memory fields, excludes
duplicate major-topic records, and makes unsupported payloads explicit.
Five source cases cover the gate, payload conversion, duplicate filtering,
forward-compatible fields/error reporting, and an actual runtime GC event.
No public API, limits, native ownership, or release certification changes.

The previously stale `run-tests.rkt` fingerprint is also reconciled with the
already-committed Bad Apple test registration from `7f537a9`. That runner is
not edited by this timing change; its additional suites remain enabled.

The [timing investigation](METAL-PRESENTER-TIMING-FINDINGS.md) records the
observed compositor delays and the quiet-desktop comparison separately from
test and release certification. The long drawable waits did not recur in the
verified quiet capture. No individual application was isolated, and window
count alone was not established as the cause. Both layer-update experiments
remain default-off; no rendering policy, pacing, thread, ownership, resource
limit, or game-simulation change is adopted from these measurements.
