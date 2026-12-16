# skia-core-lib

This package contributes most of the `skia` collection: the Racket binding for Skia and
HarfBuzz, with codecs, PDF and SVG documents, text shaping, and GPU support. It depends only
on `base` and the native-library packages, so it can be used by `draw-lib` without a
dependency cycle.

The `skia-lib` package adds to the same collection the adapters that need `racket/draw`,
`racket/gui`, `pict`, or `plot` (such as `skia/racket-draw`, `skia/dc`, `skia/canvas`, and
`skia/pict`), and it holds the tests, examples, and tools for both packages. Both packages
install modules into the `skia` collection, so `require` paths do not depend on which package
provides a module.
