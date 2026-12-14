# Publication preflight — Git package catalog

Nothing in this implementation authorizes a push, new public repository, tag,
release upload, catalog registration, or account/repository-setting change.
The maintainer has accepted redistribution of the unmodified
[SkiaSharp project](https://github.com/mono/SkiaSharp) binaries with notices.
The pinned native pair is unchanged. The November 23 request adds a managed
Windows native package; the explicit NuGet installer remains a developer tool.

All six packages are registered. The [publication runbook](PACKAGE-PUBLICATION.md)
lists the source directories on `skia-for-racket/main` and the three native
branch roots in `skia-libs`.

1. Verify the three public pins with `python3 tools/prepare-git-catalog.py --check-native`.
   Confirm the source repository tracks no platform package directories.
2. Review the workflow and release-scope changes. Run the manual Release
   candidate workflow on the committed source candidate and inspect the
   same-attempt receipts and all ten catalog lanes.
3. After the maintainer advances public `main`, test the Git sources in an
   isolated install. Check the refreshed catalog, all six checksums and a clean
   catalog installation. Source-only updates require no catalog edits.
4. Treat any [source history cleanup](../plans/skia-native-history-cleanup.md)
   as a separate decision after verifying the published source snapshot.
