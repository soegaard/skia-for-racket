# Git catalog publication runbook — 0.80

The 0.80 candidate has ten entries. Four source packages share a commit on
`skia-for-racket/main`. Each native package occupies a separate branch root in
`skia-libs`, so the source snapshot carries no platform libraries and the
selected native snapshot contains just one platform.

| Package | Version | Catalog source |
| --- | --- | --- |
| `skia` | 0.80 | `https://github.com/soegaard/skia-for-racket.git?path=skia#main` |
| `skia-core-lib` | 0.80 | `https://github.com/soegaard/skia-for-racket.git?path=skia-core-lib#main` |
| `skia-lib` | 0.80 | `https://github.com/soegaard/skia-for-racket.git?path=skia-lib#main` |
| `skia-doc` | 0.80 | `https://github.com/soegaard/skia-for-racket.git?path=skia-doc#main` |
| `skia-native-aarch64-macosx-1` | 1.0 | `https://github.com/soegaard/skia-libs.git#macos-aarch64-1` |
| `skia-native-x86_64-macosx-1` | 1.0 | `https://github.com/soegaard/skia-libs.git#macos-x86_64-1` |
| `skia-native-x86_64-linux-1` | 1.0 | `https://github.com/soegaard/skia-libs.git#linux-x86_64-1` |
| `skia-native-aarch64-linux-1` | 1.1 | `https://github.com/soegaard/skia-libs.git#linux-aarch64-1` |
| `skia-native-win32-x86_64-1` | 1.0 | `https://github.com/soegaard/skia-libs.git#windows-x86_64-1` |
| `skia-native-win32-arm64-1` | 1.0 | `https://github.com/soegaard/skia-libs.git#windows-aarch64-1` |

Each Git checksum is the resolved commit of the named branch. Omit the
repository path for the native entries. Keep the explicit package names in the
catalog because the repository name differs. ZIP checksums and SHA-256 receipts
identify the separately built release artifacts.

## Package ownership

`skia` depends on `skia-core-lib`, `skia-lib` and `skia-doc`. The two library
packages share the `skia` collection. `skia-core-lib` owns the core binding,
native loaders, version pins and platform dependencies. `skia-lib` adds
`skia/dc`, `skia/pict`, `skia/racket-draw`, other adapters and diagnostic tools.

`skia-doc` depends on the library. It owns the 25 registered manuals, navigation,
tutorial copier, all 43 advertised editable assets, three unchanged Noto files,
OFL/copyright notices, and multilingual/Scribble integration tests. There is no
`skia-fonts-1` package or dependency. The library has no dependency on `skia-doc`.
The command remains `raco skia-examples`; the direct module invocation is now
`racket -l skia-doc/tools/copy-tutorial-examples -- ...`.

The native packages redistribute binaries from the
[SkiaSharp project](https://github.com/mono/SkiaSharp), with original licenses
and third-party notices retained. The macOS libraries are thinned and re-signed.
Linux AArch64 requires native package 1.1 with SkiaSharp 3.119.4.
All other native packages remain at 1.0 with SkiaSharp 3.119.1.
All six use HarfBuzzSharp 8.3.1.2. Existing generation `skia-native-1`, platform
selectors, Linux HarfBuzz isolation, explicit overrides and ABI checks remain.
The qualification matrix covers macOS ARM64/x86-64, Windows x86-64 and
Linux x86-64 (ordinary glibc and natipkg) on released Racket CS 8.18 and 9.3.
On Linux natipkg, Skia uses the Fontconfig library shipped by the Racket
distribution and declares the corresponding `draw-ttf` package for fonts.
The Racket 8.18 and 9.3 runtimes supply draw generation 3. Newer runtimes
supply generation 4, which installs overlapping libraries such as `libcairo.so.2`.

Racket 9.3 supplies the matching ARM64 Fontconfig and TTF dependencies.
The 8.18 release catalog lacks both ARM64 natipkg packages. Ordinary Linux
AArch64 uses system Fontconfig. The x86-64 CI jobs do not exercise ARM64.

When changing Racket releases, check the draw dependencies in each release
catalog, update the installer URLs and SHA-256 values in
[`racket-runtimes.json`](../packaging/racket-runtimes.json) and use the matching
release catalogs. Review the workflow matrix and both release ledgers together.

## Documentation fonts and CI

The [documentation manifest](../skia-doc/fonts/manifest.json) lists only the
three distributed fonts for Latin, Arabic and Hebrew. The original generation-1
lock still records all four upstream inputs. Each published native manifest
contains the hash of that entire lock. Keep the lock and its historical
redistribution review unchanged when adjusting documentation packaging.
[The font policy](../tools/catalog_fonts.py) separates those inputs by use.

Only catalog qualification with `--snapshot` stages `NotoSansCJKjp-Regular.otf`
in `ci-fixtures/`, outside the candidate packages and dependency snapshot.
Without a cache, preparation downloads the pinned upstream revision over HTTPS.
With `--cache`, supply that exact file alongside the cached NuGets. Ordinary
package assembly, installation, manual builds and package tests use no Japanese
font file. The three documentation fonts are already in the source checkout.

Before network denial, preparation checks the size, SHA-256, Git blob ID and
font metadata. Each catalog lane exercises Han and kana against the installed
library using [the CI probe](../tools/catalog-cjk-smoke.rkt), including each
rebuilt form. The release gate requires separate shaping evidence for the
three installed fonts and the external fixture. CI retains the fixture hash and
shaping results without uploading the font.

## Local preparation and validation

Run `python3 tools/prepare-git-catalog.py` to print the URLs and native pins
offline. Add `--check-native` to fetch the six public branches anonymously
into a temporary bare repository and check each commit and root tree against
[the reviewed pins](../tools/native_git.py). The catalog assets job performs
this network check once. No sibling checkout is required.

Use a new output directory for every staging/validation run:

```sh
python3 tools/stage-native-catalog.py \
  --racket /absolute/released-racket/bin/racket \
  --output output/catalog/candidate-stage \
  --snapshot
```

Use a clean committed checkout for candidate evidence. For local checks only,
`--allow-dirty` labels an uncommitted source tree. Staging rebuilds the native
archives from locked inputs and reconstructs each Git tree from its member
paths and exact bytes with ordinary file mode `100644`. This includes the
licenses, notices, manifests and package metadata. The final gate repeats the
tree comparison and checks the pins in all ten platform receipts.
`--base-catalog /absolute/staged/catalog` can reuse an already staged dependency
closure. Assembly is offline with a cache; dependency acquisition is a separate
phase. All ten candidate ZIPs are restored byte-for-byte after catalog staging.

Run the existing `tools/run-catalog-ci.py` platform entry point, or the underlying
validator in an OS network-denied sandbox/container after staging:

```sh
python3 tools/validate-catalog-package.py \
  --runtime /absolute/relocatable-racket \
  --catalog output/catalog/candidate-stage/snapshot/catalog \
  --owned-stage output/catalog/candidate-stage \
  --work output/catalog/candidate-execution \
  --wrong-abi /absolute/locally-compiled-wrong-ABI-fixture
```

The validator uses disposable runtime/home copies and a ten-entry directory
catalog whose files are compared with the candidate archives. It proves library
installation without documentation/Noto, adding documentation, independent docs
removal, a separate full dependency installation, ordinary setup and dependency
checks, registered manual builds, both packages' DrDr tests, both text load orders,
core pixels/AV/default-font checks and documentation multilingual coverage.
It also retains loader negatives, ABI rejection, scope/update/rollback/removal,
foreign-target preservation and fresh source/built/binary-library round trips.
Original candidate archives/directories are removed before rebuilt installs.
No source identity is injected into the installable Git package directories.

The full manual Release candidate workflow remains the release evidence gate.
It verifies the exact committed source package set, all existing feature/API/docs
jobs, ten platform/version catalog lanes, and same-run-attempt artifact evidence.
A local pass, historical run or source-only policy check does not replace it.

## Windows managed native package

Windows x86-64 uses the same ordinary dependency-driven installation:

```sh
raco pkg install --auto skia
```

`skia-core-lib` selects the native package for Windows x86-64 or ARM64.
Racket installs `libSkiaSharp.dll` and `libHarfBuzzSharp.dll` in the selected
scope’s `lib` directory. The native package retains the manifest, upstream
licenses and component notices. All four source packages exclude native
libraries and raw NuGets.

The optional `racket -l skia/tools/install-windows-natives` developer command
still acquires the pinned pair directly from NuGet, with Python 3.12 or later.
Its separate `skia-upstream-1` cache is used only when no managed generation or
installed native dependency exists. A selected broken managed payload fails
clearly. Explicit per-library overrides retain highest precedence. The developer
`--root` route and feature/ABI workflow installers remain available.

The optional cache is separately removed with
`racket -l skia/tools/install-windows-natives -- --remove` after closing native
processes. Ordinary package removal owns the managed Windows payload.
See [Windows validation and evidence](WINDOWS-NATIVE-PACKAGE.md).

## Updating a registered package

1. Keep the six native pins when the lock and native inputs are unchanged.
   Changing the source version in the lock changes all six manifests. In that case,
   rebuild from reviewed inputs, compare every changed member and preserve
   original line endings. Publish an approved native update only on its own
   platform branch. Record its full commit and root tree in `tools/native_git.py`
   and review the release ledger. Moving a registered branch affects users
   at the next catalog refresh. Coordinate incompatible changes using a new
   package generation before changing any dependency.
2. Run the full manual gate on the exact source candidate. With maintainer
   approval, advance public `main` to the qualified commit.
3. Run `tools/prepare-git-catalog.py --execute --commit <source-commit>` with
   a released `--runtime`, a staged standard `--base-catalog` and a new `--work`
   directory. It checks all seven branch heads, then tests library-only and full
   installation, native loading, documentation setup, tests and removal.
4. After the catalog refresh, compare all ten sources and checksums, test
   `raco pkg install --auto skia` in a fresh user scope, and check the package
   server's build, tests and documentation links. See the
   [preflight](PUBLICATION-PREFLIGHT.md).

Racket CS 8.18 testing confirms that `raco pkg create --binary-lib` removes
manual registrations, Scribble manual sources and generated documentation by
definition. The binary-library round trip must retain all three fonts, notices,
43 editable assets, the copier and core rendering/shaping. Full registered
manual/navigation checks apply to source and built round trips. This follows
Racket's package-strip semantics; metadata is not disguised to bypass them.
