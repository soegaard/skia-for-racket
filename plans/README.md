# Implementation and editorial plans

These documents record scoped implementation proposals and handoffs. They help
contributors understand intended work, but may describe future or completed
stages; check the implementation and current [Reference](../scribblings/reference/reference.scrbl)
before treating a plan as the public API contract.

| Document | Contents |
| --- | --- |
| [Gap-reduction roadmap](skia-for-racket-gap-reduction-roadmap.md) | Priorities and staged work for reducing gaps in the Skia wrapper. |
| [CPU drawing performance](skia-cpu-drawing-performance.md) | Permanent CPU benchmarks, a checked raster fast path, regression tests and an implementation prompt. |
| [Racket Draw interoperability](skia-racket-draw-interop.md) | Design and acceptance plan for explicit value conversion with `racket/draw`. |
| [Pict bridge](skia-pict-bridge.md) | Design and acceptance plan for eager, independent pict snapshots. |
| [Reference visual examples](skia-reference-visual-examples.md) | Implementation plan for rendering existing examples and filling visible API example gaps. |
| [Visual-example progress](skia-reference-visual-examples-progress.md) | Completion and verification notes for that rendering pass. |
| [Conceptual diagrams](skia-reference-conceptual-diagrams.md) | Editorial plan for explanatory Reference figures and the concepts each should teach. |
| [Diagram progress](skia-reference-conceptual-diagrams-progress.md) | Implementation and verification notes for those figures. |
| [Documentation navigation](skia-documentation-navigation.md) | Reference/Guide/Tutorial navigation, tutorial subject categories, and separate reading routes. |
| [Git-based catalog publication](skia-package-catalog-git-publication.md) | Current publication plan: skia/skia-lib/skia-doc split, fonts inside skia-doc, ordinary Git sources, native packages, and implementation hand-off. |
| [Original package catalog implementation](skia-package-catalog-publication.md) | Implemented native packaging and validation design; its archive-hosting requirement is superseded by the Git publication plan. |

Maintainer procedures live in [docs/](../docs/README.md); runnable source and
manual assets live in [examples/](../examples/README.md) and
[scribblings/](../scribblings/README.md).
