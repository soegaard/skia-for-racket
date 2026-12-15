# Optional Git history cleanup after the native package split

Removing the three package directories from the source tip reduces the current
snapshot used for catalog installs. Rewriting history is a separate, optional
step for smaller full clones. It changes published commit IDs and requires
explicit maintainer approval. This plan performs no Git operations.

## December 15 extension for the CI font

The combined cleanup starts from the common parent `7693d907` because
`c8cf88a0` first added `skia-doc/fonts/NotoSansCJKjp-Regular.otf`.
Remove that path throughout the affected history. Preserve all three smaller
font blobs, the native lock, original notices in the lock inventory and the
native branch pins. The tip also changes documentation metadata and CI, so
compare the filtered tip to the prepared three-font tree. Check that the
removed font blob and all six native blobs are absent from a fresh clone.
The [runbook](../docs/PACKAGE-PUBLICATION.md) records the current font policy.

## Scope observed on December 14, 2026

The last unaffected commit is `f5b5e86a029208b6780d0e687785b753fdfbafc2`.
The first affected commit is `40301cf7721d5d84c679078f2c6e28956754d838`.
It added these directories alongside source and CI changes.

- `skia-native-macos-1/`
- `skia-native-x86_64-linux-1/`
- `skia-native-win32-x86_64-1/`

Only `main` and `codex/catalog-ci` and their remote-tracking refs contained
that commit in the inspected checkout. The latter still pointed at `40301cf7`.
The license fix at `057f19ba` also changed the generator. Preserve that work,
the manual fixes at `8034dc2c`, the CPU improvements at `b8a296a5`, the
migration commit and any subsequent work. Keep the three distributed documentation fonts,
source locks, notices and platform selectors. Leave `skia-libs` untouched.

## First ship the smaller snapshot

1. Review the [catalog runbook](../docs/PACKAGE-PUBLICATION.md), commit the
   migration and run the complete Release candidate workflow on that commit.
2. After the maintainer pushes the qualified source tip, wait for the public
   catalog to show that commit for all three source entries and the three
   independent native pins. Check a fresh installation and the build service.
3. Measure a fresh shallow source download and a full clone. Stop here if the
   installation improvement is sufficient. Existing local clones retain their
   objects and reflogs.

## If a rewrite is approved

1. Pause concurrent pushes. Recheck public branches and tags with
   `git ls-remote --heads --tags origin`, open pull requests, protections and
   any outstanding collaborator work. Record exact old tips and the tree ID
   of the verified migration tip. Reassess if refs have changed. Check available
   space and create a private, verified recovery bundle outside the checkout
   containing both affected branches and any other refs to be changed.
2. In a disposable bare clone of the public source repository, remove only the
   three paths above from affected history using a path filter. Preserve all
   other changes, commit authors, commit messages and topology. Retain the old
   to new ID map with the backup. Verify the last unaffected ID is unchanged.
   For each rewritten commit compare its tree with its original after excluding
   exactly those paths. The final tree must equal the recorded tip tree.
3. Compare the six original library blob IDs from `git ls-tree -r 40301cf7`
   with the objects reachable from the proposed refs. No library blob or
   removed package path may remain. Run `git fsck --full` and inspect the
   complete ref list. Decide with the maintainer whether to retire the obsolete
   CI branch or move it to the corresponding filtered tip.
4. With separate push approval, qualify the proposed new tip on a temporary
   branch, rerun the manual gate and check the new Git sources in isolation.
   Keep the previous source checksum reachable via a temporary recovery ref
   during catalog propagation. Coordinate the branch switch with collaborators.
   Use explicit per-ref leases bound to the recorded public tips. Stop on any
   mismatch. Never mirror-push the backup or the disposable clone.
5. Confirm the three source catalog checksums have refreshed, the native
   checksums are unchanged and clean installs, rendering and documentation
   work. Check a fresh clone. Only then retire the temporary refs with approval.
   Tell collaborators to reclone or replay local changes on the new history.
   Keep historical CI links identified by their original IDs. Pull request
   refs, caches, forks and existing clones may retain old objects.

If verification fails, stop and retain the backup. With maintainer approval,
restore the recorded public tips using leases against the observed new tips,
then recheck the catalog and a clean install. Avoid pruning the original clone
or expiring its reflogs as part of this procedure.
