# Publication preflight — Git package catalog

Nothing in this implementation authorizes a push, new public repository, tag,
release upload, catalog registration, or account/repository-setting change.
The maintainer has accepted redistribution of the unmodified
[SkiaSharp project](https://github.com/mono/SkiaSharp) binaries with notices.
The pinned native pair is unchanged. The November 23 request adds a managed
Windows native package; the explicit NuGet installer remains a developer tool.

The six package directories now live in `skia-for-racket`. Release candidate
[run 48684388734](https://github.com/soegaard/skia-for-racket/actions/runs/48684388734)
qualified `f5b5e86a` before the native directories moved into the repository.
The six Git URLs and the public fetch procedure are in
[the publication runbook](PACKAGE-PUBLICATION.md).

Before a full manual gate, review the implementation and its explicit workflow/
release-scope review, commit it, and run the Release candidate workflow at that
exact commit. This validation workflow does not publish packages. Check its
final same-attempt source/native receipts and ten catalog lanes; do not reuse
old-layout evidence or substitute source-only checks.

After that validated candidate is ready, the maintainer still needs to:

- Advance public `main` in `skia-for-racket` to that qualified commit.
- Complete the prepared fresh anonymous Git-source installation check. Local
  copied-directory and rebuilt-archive installation are different evidence.
- Confirm the catalog account/contact and current availability of all six
  names, then explicitly authorize catalog registration using the six Git URLs.

These are later external actions. This chat's implementation phase performs
none of them. Existing catalog/repository name observations are historical;
name availability must be checked again at registration time.
