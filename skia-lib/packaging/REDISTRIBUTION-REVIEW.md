# Native binary redistribution

The native packages redistribute binaries from the
[SkiaSharp project](https://github.com/mono/SkiaSharp). Original licenses and
third-party notices are included. Linux AArch64 uses SkiaSharp 3.119.4. The other five targets use
SkiaSharp 3.119.1. All targets use HarfBuzzSharp 8.3.1.2.

On November 22, 2026, the project maintainer approved this licensing basis,
relying on the SkiaSharp project for its upstream binary licensing. The
component inventory, supplemental notices and source research remain available
as supporting records.

This covers the macOS/Linux native packages. On November 23, 2026, the maintainer
requested the equivalent Windows x86-64 native package. It redistributes the
same pinned SkiaSharp/HarfBuzzSharp DLLs and retains their original notices.
Raw NuGets and native libraries remain excluded from the four source
packages. The architecture-specific Windows packages contain the DLLs.
The three documentation fonts belong to `skia-doc`, retaining their original
files, OFL notices and copyright records.

On December 17, 2026, Jens Axel Søgaard approved redistribution of the
Linux AArch64 and Windows ARM64 packages from the same pinned upstream
NuGet archives. All six architecture-specific packages now have maintainer
approval for redistribution. The macOS libraries are thinned and re-signed
as recorded in each package's manifest.

The December 19 Linux AArch64 update uses the unmodified SkiaSharp 3.119.4
library from the Linux NuGet archive. Its LICENSE.txt and THIRD-PARTY-NOTICES.txt
are byte-identical to those in 3.119.1. The existing upstream licensing basis
applies. This build dynamically links the separately supplied libfontconfig.so.1.
This record does not authorize publication.

All ten catalog lanes passed at `cc9bb58545c55297b6c050cc77eb0b268e638247`
on Racket CS 8.18 and 9.3, including the direct Windows acquisition route and
real Linux natipkg. The exact receipts are recorded in the catalog validation
record. This establishes the tested transitive dependency qualification.

The unsplit candidate at `7693d907` passed the full manual Release candidate
gate (run `45096827302`, attempt 2, November 23, 2026). The revised source
package boundaries and new architectures require a fresh run. The two
new ARM64 targets still need runtime qualification.
