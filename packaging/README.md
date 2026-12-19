# Native distribution preparation

The six data packages use seven NuGet archives. Linux AArch64 takes
SkiaSharp 3.119.4 from its own Linux archive. The other targets use 3.119.1.
All use HarfBuzzSharp 8.3.1.2. The target overrides in `native-assets.json`
select the correct archive before choosing its runtime ID.

Use `tools/audit-native-inputs.py` to inspect archives and
`tools/prepare-native-packages.py` to verify them against the reviewed lock.
The latter also verifies the thinned, signed macOS libraries.
`tools/build-native-packages.py` assembles packages offline. Keep temporary
archives, inputs, and logs outside the source packages.

Use [the audit](../docs/PACKAGE-PUBLICATION-AUDIT.md) and
[runbook](../docs/PACKAGE-PUBLICATION.md) and
[current validation](../docs/CATALOG-VALIDATION.md). Every native manifest and the documentation font manifest
record the shared lock digest. Rebuild all six packages after lock changes
and verify their Git trees and the installed copy of the lock in `skia-lib`.

[prototypes/linux-audit.Dockerfile](prototypes/linux-audit.Dockerfile) prepares
the Debian x86-64 audit environment. Its networking is for acquisition only.
Run `probe-linux-native-packages.py` with Docker `--network none` and read-only
input/tool mounts. Record the actual image digest and system inventory.
