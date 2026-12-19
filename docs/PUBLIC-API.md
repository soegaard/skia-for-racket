# Public API baseline — 0.80

<!-- Generated from checked-in public-api snapshots, not from source regexes. -->

Original 0.78c baseline: `cc6e63c3e14a9059b326f515ee01fd2b582c123f`. See the [0.80 capture record](../api/public-api-capture.json) for the added modules.

The native group loads Skia and HarfBuzz in a separate process. Lazy foreign procedures can initially accept any argument count. Use the C declarations for their actual signatures.

This is an exact export/call-boundary baseline, **not a 1.0 release approval**, an overload-parity claim, or native/backend execution evidence.

See [ownership, errors and output contracts](API-CONTRACTS.md). Stable means a compatibility commitment for the reviewed API surface; experimental exports remain explicitly tracked, not silently omitted.

Nonzero phases and binding spaces are inventoried by name. Macro grammars, class constructor arguments/method arities, constant contents, defaults, return-value contracts and numerical/rendering semantics are not inferred by reflection. Existing class/consumer and native acceptance tests remain necessary.

Experimental names retain that label through convenience re-exports.

## Module policy

| Module | Default stability | Import group |
|---|---|---|
| `advanced-layers.rkt` | stable | headless |
| `annotations.rkt` | stable | headless |
| `bidi.rkt` | experimental | headless |
| `bitmap.rkt` | stable | headless |
| `canvas-matrix.rkt` | stable | headless |
| `canvas-primitives.rkt` | stable | headless |
| `canvas.rkt` | experimental | gui |
| `codec-incremental.rkt` | stable | headless |
| `codec-queries.rkt` | stable | headless |
| `codec-scanlines.rkt` | stable | headless |
| `color-filters.rkt` | stable | headless |
| `color-space.rkt` | stable | headless |
| `color.rkt` | stable | headless |
| `color4f.rkt` | stable | headless |
| `dc-output.rkt` | experimental | headless |
| `dc.rkt` | experimental | headless |
| `drawables.rkt` | stable | headless |
| `effects.rkt` | stable | headless |
| `file-streams.rkt` | stable | headless |
| `float-colors.rkt` | stable | headless |
| `fonts.rkt` | stable | headless |
| `geometry-primitives.rkt` | stable | headless |
| `geometry.rkt` | stable | headless |
| `gpu-canvas.rkt` | experimental | gui |
| `gpu-context-options.rkt` | experimental | headless |
| `gpu-dc.rkt` | experimental | headless |
| `gpu-diagnostics.rkt` | experimental | headless |
| `gpu-egl.rkt` | experimental | headless |
| `gpu-gl-interop.rkt` | experimental | headless |
| `gpu-gui.rkt` | experimental | gui |
| `gpu-interop.rkt` | experimental | headless |
| `gpu-output.rkt` | experimental | headless |
| `gpu-racket-gl.rkt` | experimental | gui |
| `gpu.rkt` | experimental | headless |
| `graphics.rkt` | stable | headless |
| `image-info.rkt` | stable | headless |
| `image-operations.rkt` | stable | headless |
| `layer-options.rkt` | stable | headless |
| `live-streams.rkt` | stable | headless |
| `main.rkt` | stable | headless |
| `matrix.rkt` | stable | headless |
| `native-capabilities.rkt` | stable | headless |
| `output-audit.rkt` | stable | headless |
| `output-groups.rkt` | stable | headless |
| `output-policy.rkt` | stable | headless |
| `output.rkt` | stable | headless |
| `pict.rkt` | experimental | headless |
| `pictures.rkt` | stable | headless |
| `portable-drawing.rkt` | stable | headless |
| `projective-matrix.rkt` | stable | headless |
| `racket-draw.rkt` | stable | headless |
| `raster-buffers.rkt` | stable | headless |
| `render-canvas.rkt` | experimental | gui |
| `runtime-effects.rkt` | stable | headless |
| `specialized-canvases.rkt` | stable | headless |
| `stream-inputs.rkt` | stable | headless |
| `streams.rkt` | stable | headless |
| `surface-properties.rkt` | stable | headless |
| `text-blobs.rkt` | stable | headless |
| `typefaces.rkt` | stable | headless |
| `unsafe/gpu-d3d12.rkt` | experimental | headless |
| `unsafe/gpu-metal.rkt` | experimental | headless |
| `unsafe/gpu.rkt` | experimental | native |
| `unsafe/harfbuzz.rkt` | experimental | native |
| `unsafe/native.rkt` | experimental | native |

## Headless exports

### advanced-layers.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-canvas-layer/options | stable | 0 | procedure | 2 | none | #:backdrop, #:clip, #:options, #:paint |
| canvas-discard! | stable | 0 | procedure | 1 | none | none |
| canvas-save-layer/options! | stable | 0 | procedure | 1 | none | #:backdrop, #:options, #:paint |
### annotations.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| canvas-annotate-url! | stable | 0 | procedure | 6 | none | none |
| canvas-annotation-backend | stable | 0 | procedure | 1 | none | none |
| canvas-define-destination! | stable | 0 | procedure | 4 | none | none |
| canvas-link-destination! | stable | 0 | procedure | 6 | none | none |
| destination-id | stable | 0 | procedure | 1 | none | none |
| svg-destination-id | stable | 0 | procedure | 1 | none | #:id-prefix |
### bidi.rkt

Experimental Unicode bidirectional text helpers for resolving levels and reordering items.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| bidi-class | experimental | 0 | procedure | 1 | none | none |
| bidi-reorder-items | experimental | 0 | procedure | 2 | none | none |
| bidi-resolve-levels | experimental | 0 | procedure | 1, 2 | none | #:line-breaks |
### bitmap.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| image->bitmap | stable | 0 | procedure | 1 | none | none |
| surface->bitmap | stable | 0 | procedure | 1 | none | none |
### canvas-matrix.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-canvas-matrix | stable | 0 | procedure | 3 | none | #:replace? |
| canvas-concat-matrix3! | stable | 0 | procedure | 2 | none | none |
| canvas-concat-matrix4! | stable | 0 | procedure | 2 | none | none |
| canvas-matrix4 | stable | 0 | procedure | 1 | none | none |
| canvas-set-matrix3! | stable | 0 | procedure | 2 | none | none |
| canvas-set-matrix4! | stable | 0 | procedure | 2 | none | none |
| with-canvas-matrix | stable | 0 | syntax | — | — | — |
### canvas-primitives.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-canvas-layer | stable | 0 | procedure | 2 | none | #:bounds, #:paint |
| canvas-clip-empty? | stable | 0 | procedure | 1 | none | none |
| canvas-clip-rect? | stable | 0 | procedure | 1 | none | none |
| canvas-clip-rounded-rect! | stable | 0 | procedure | 2 | none | #:antialias?, #:operation |
| canvas-device-clip-bounds | stable | 0 | procedure | 1 | none | none |
| canvas-local-clip-bounds | stable | 0 | procedure | 1 | none | none |
| canvas-quick-reject? | stable | 0 | procedure | 5 | none | none |
| canvas-save-layer! | stable | 0 | procedure | 1 | none | #:bounds, #:paint |
| draw-arc! | stable | 0 | procedure | 8 | none | #:use-center? |
| draw-color! | stable | 0 | procedure | 2 | none | #:blend-mode |
| draw-double-rounded-rect! | stable | 0 | procedure | 4 | none | none |
| draw-point! | stable | 0 | procedure | 4 | none | none |
| draw-points! | stable | 0 | procedure | 3 | none | #:mode |
| draw-rounded-rect! | stable | 0 | procedure | 3, 8 | none | none |
| make-rounded-rect | stable | 0 | procedure | 4 | none | #:radii |
| rounded-rect-bounds | stable | 0 | procedure | 1 | none | none |
| rounded-rect-radii | stable | 0 | procedure | 1 | none | none |
| rounded-rect? | stable | 0 | procedure | 1 | none | none |
| with-canvas-layer | stable | 0 | syntax | — | — | — |
### codec-incremental.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| codec-incremental-cancel! | stable | 0 | procedure | 1 | none | none |
| codec-incremental-feed! | stable | 0 | procedure | 2 | none | #:final? |
| codec-incremental-info | stable | 0 | procedure | 1 | none | none |
| codec-incremental-origin | stable | 0 | procedure | 1 | none | none |
| codec-incremental-session? | stable | 0 | procedure | 1 | none | none |
| codec-incremental-snapshot | stable | 0 | procedure | 1 | none | none |
| codec-incremental-state | stable | 0 | procedure | 1 | none | none |
| codec-incremental-statistics | stable | 0 | procedure | 1 | none | none |
| codec-incremental-step! | stable | 0 | procedure | 1 | none | #:cancel-evt |
| incremental-progress-initialized-rows | stable | 0 | procedure | 1 | none | none |
| incremental-progress-result | stable | 0 | procedure | 1 | none | none |
| incremental-progress-state | stable | 0 | procedure | 1 | none | none |
| incremental-progress? | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot->raster-buffer | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-bytes | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-info | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-progress | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-row-bytes | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot? | stable | 0 | procedure | 1 | none | none |
| make-codec-incremental | stable | 0 | procedure | 0 | none | #:alpha-type, #:color-space, #:color-type, #:limit, #:row-bytes |
### codec-queries.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| codec-scaled-dimensions | stable | 0 | procedure | 2 | none | none |
| codec-supported-subset | stable | 0 | procedure | 5 | none | none |
### codec-scanlines.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| codec-scanline-from-bytes | stable | 0 | procedure | 1 | none | #:alpha-type, #:color-space, #:color-type, #:scale |
| codec-scanline-from-port/buffered | stable | 0 | procedure | 1 | none | #:alpha-type, #:cancel-evt, #:close?, #:color-space, #:color-type, #:limit, #:scale |
| codec-scanline-from-stream | stable | 0 | procedure | 1 | none | #:alpha-type, #:color-space, #:color-type, #:scale |
| codec-scanline-info | stable | 0 | procedure | 1 | none | none |
| codec-scanline-next-row | stable | 0 | procedure | 1 | none | none |
| codec-scanline-order | stable | 0 | procedure | 1 | none | none |
| codec-scanline-output-row | stable | 0 | procedure | 2 | none | none |
| codec-scanline-position | stable | 0 | procedure | 1 | none | none |
| codec-scanline-read! | stable | 0 | procedure | 1, 2 | none | #:row-bytes |
| codec-scanline-session? | stable | 0 | procedure | 1 | none | none |
| codec-scanline-skip! | stable | 0 | procedure | 2 | none | none |
| codec-scanline-source-info | stable | 0 | procedure | 1 | none | none |
| codec-scanline-state | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline-native-code | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline-result | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline? | stable | 0 | procedure | 1 | none | none |
| scanline-batch->raster-buffer | stable | 0 | procedure | 1 | none | none |
| scanline-batch-bytes | stable | 0 | procedure | 1 | none | none |
| scanline-batch-complete? | stable | 0 | procedure | 1 | none | none |
| scanline-batch-decoded-count | stable | 0 | procedure | 1 | none | none |
| scanline-batch-first-row | stable | 0 | procedure | 1 | none | none |
| scanline-batch-info | stable | 0 | procedure | 1 | none | none |
| scanline-batch-requested-count | stable | 0 | procedure | 1 | none | none |
| scanline-batch-row-bytes | stable | 0 | procedure | 1 | none | none |
| scanline-batch? | stable | 0 | procedure | 1 | none | none |
### color-filters.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-high-contrast-color-filter | stable | 0 | procedure | 0 | none | #:contrast, #:grayscale?, #:invert-style |
| make-hsla-matrix-filter | stable | 0 | procedure | 1 | none | none |
| make-lerp-color-filter | stable | 0 | procedure | 3 | none | none |
| make-lighting-color-filter | stable | 0 | procedure | 2 | none | none |
| make-linear-to-srgb-gamma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-luma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-srgb-to-linear-gamma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-table-argb-color-filter | stable | 0 | procedure | 0 | none | #:alpha, #:blue, #:green, #:red |
| make-table-color-filter | stable | 0 | procedure | 1 | none | none |
### color-space.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| color-space-transfer-function | stable | 0 | procedure | 1 | none | none |
| color-space-xyz-d50 | stable | 0 | procedure | 1 | none | none |
| make-rgb-color-space | stable | 0 | procedure | 2 | none | none |
| make-transfer-function | stable | 0 | procedure | 7 | none | none |
| named-transfer-function | stable | 0 | procedure | 1 | none | none |
| named-xyz-d50 | stable | 0 | procedure | 1 | none | none |
| primaries->xyz-d50 | stable | 0 | procedure | 4 | none | none |
| transfer-function-coefficients | stable | 0 | procedure | 1 | none | none |
| transfer-function-evaluate | stable | 0 | procedure | 2 | none | none |
| transfer-function-invert | stable | 0 | procedure | 1 | none | none |
| transfer-function? | stable | 0 | procedure | 1 | none | none |
| xyz-d50-concat | stable | 0 | procedure | 2 | none | none |
| xyz-d50-invert | stable | 0 | procedure | 1 | none | none |
### color.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| color->argb | stable | 0 | procedure | 1 | none | none |
| color->rgba | stable | 0 | procedure | 1 | none | none |
| color? | stable | 0 | procedure | 1 | none | none |
| rgb | stable | 0 | procedure | 3 | none | none |
| rgba | stable | 0 | procedure | 4 | none | none |
| rgba-alpha | stable | 0 | procedure | 1 | none | none |
| rgba-blue | stable | 0 | procedure | 1 | none | none |
| rgba-green | stable | 0 | procedure | 1 | none | none |
| rgba-red | stable | 0 | procedure | 1 | none | none |
| rgba? | stable | 0 | procedure | 1 | none | none |
| struct:rgba | stable | 0 | value | — | — | — |
### color4f.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| color->color4f | stable | 0 | procedure | 1 | none | none |
| color4f->rgba | stable | 0 | procedure | 1 | none | #:out-of-range |
| color4f->vector | stable | 0 | procedure | 1 | none | none |
| color4f-alpha | stable | 0 | procedure | 1 | none | none |
| color4f-blue | stable | 0 | procedure | 1 | none | none |
| color4f-green | stable | 0 | procedure | 1 | none | none |
| color4f-red | stable | 0 | procedure | 1 | none | none |
| color4f? | stable | 0 | procedure | 1 | none | none |
| make-color4f | stable | 0 | procedure | 3, 4 | none | none |
### dc-output.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-output-dc | experimental | 0 | procedure | 4 | none | #:background, #:policy, #:raster-scale, #:smoothing, #:text-mode |
| current-output-dc-command-limit | experimental | 0 | parameter | 0, 1 | none | none |
| dc-annotate-url! | experimental | 0 | procedure | 6 | none | none |
| dc-define-destination! | experimental | 0 | procedure | 4 | none | none |
| dc-link-destination! | experimental | 0 | procedure | 6 | none | none |
| draw-dc-raster-group! | experimental | 0 | procedure | 6 | none | #:label, #:scale |
| make-dc-output-page | experimental | 0 | procedure | 3 | none | #:background, #:margins, #:on-report, #:policy, #:smoothing, #:unit |
| output-dc-capabilities | experimental | 0 | procedure | 0 | none | none |
| skia-output-dc? | experimental | 0 | procedure | 1 | none | none |
### dc.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-skia-dc | experimental | 0 | procedure | 3 | none | #:background, #:backing-scale, #:smoothing |
| exn:fail:skia-dc:unsupported | experimental | 0 | procedure | 5 | none | none |
| exn:fail:skia-dc:unsupported-feature | experimental | 0 | procedure | 1 | none | none |
| exn:fail:skia-dc:unsupported-method | experimental | 0 | procedure | 1 | none | none |
| exn:fail:skia-dc:unsupported-stage | experimental | 0 | procedure | 1 | none | none |
| exn:fail:skia-dc:unsupported? | experimental | 0 | procedure | 1 | none | none |
| skia-dc% | experimental | 0 | class | — | — | — |
| skia-dc-capabilities | experimental | 0 | procedure | 0 | none | none |
| skia-dc-compatibility | experimental | 0 | procedure | 0, 1 | none | none |
| skia-dc? | experimental | 0 | procedure | 1 | none | none |
| struct:exn:fail:skia-dc:unsupported | experimental | 0 | value | — | — | — |
### drawables.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-drawable | stable | 0 | procedure | 3 | none | none |
| draw-drawable! | stable | 0 | procedure | 2 | none | #:matrix, #:mode |
| drawable->picture | stable | 0 | procedure | 1 | none | none |
| drawable-approximate-bytes-used | stable | 0 | procedure | 1 | none | none |
| drawable-bounds | stable | 0 | procedure | 1 | none | none |
| drawable-generation-id | stable | 0 | procedure | 1 | none | none |
| drawable-notify-drawing-changed! | stable | 0 | procedure | 1 | none | none |
| drawable? | stable | 0 | procedure | 1 | none | none |
| picture->drawable | stable | 0 | procedure | 1 | none | none |
### effects.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-1d-path-effect | stable | 0 | procedure | 2, 3 | none | #:style |
| make-2d-line-path-effect | stable | 0 | procedure | 2 | none | none |
| make-2d-path-effect | stable | 0 | procedure | 2 | none | none |
| make-arithmetic-blender | stable | 0 | procedure | 4 | none | #:enforce-premul? |
| make-blender-image-filter | stable | 0 | procedure | 3 | none | #:crop |
| make-blender-shader | stable | 0 | procedure | 3 | none | none |
| make-clip-mask-filter | stable | 0 | procedure | 2 | none | none |
| make-empty-shader | stable | 0 | procedure | 0 | none | none |
| make-fractal-noise-shader | stable | 0 | procedure | 3, 4 | none | #:tile-size |
| make-gamma-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-shader-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-table-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-turbulence-shader | stable | 0 | procedure | 3, 4 | none | #:tile-size |
| shader-with-color-filter | stable | 0 | procedure | 2 | none | none |
### file-streams.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-file-output-stream | stable | 0 | procedure | 1 | none | #:exists, #:limit |
| output-stream-flush! | stable | 0 | procedure | 1 | none | none |
### float-colors.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| canvas-clear-color4f! | stable | 0 | procedure | 2 | none | none |
| draw-color4f! | stable | 0 | procedure | 2 | none | #:blend-mode |
| make-color4f-shader | stable | 0 | procedure | 1 | #:color-space | #:color-space |
| make-linear-gradient-color4f-shader | stable | 0 | procedure | 5 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| make-paint/color4f | stable | 0 | procedure | 1 | #:color-space | #:antialias?, #:color-space, #:stroke-width, #:style |
| make-radial-gradient-color4f-shader | stable | 0 | procedure | 4 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| make-sweep-gradient-color4f-shader | stable | 0 | procedure | 3 | #:color-space | #:color-space, #:end-angle, #:matrix, #:positions, #:start-angle, #:tile-mode |
| make-two-point-conical-gradient-color4f-shader | stable | 0 | procedure | 7 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| paint-color4f | stable | 0 | procedure | 1 | none | none |
| paint-set-color4f! | stable | 0 | procedure | 2 | #:color-space | #:color-space |
### fonts.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| font-baseline-snap? | stable | 0 | procedure | 1 | none | none |
| font-break-text | stable | 0 | procedure | 3 | none | #:paint |
| font-embedded-bitmaps? | stable | 0 | procedure | 1 | none | none |
| font-force-auto-hinting? | stable | 0 | procedure | 1 | none | none |
| font-glyph-bounds | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-paths | stable | 0 | procedure | 2 | none | none |
| font-glyph-positions | stable | 0 | procedure | 2 | none | #:origin |
| font-glyph-widths | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-widths+bounds | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-x-positions | stable | 0 | procedure | 2 | none | #:origin |
| font-set-baseline-snap! | stable | 0 | procedure | 2 | none | none |
| font-set-embedded-bitmaps! | stable | 0 | procedure | 2 | none | none |
| font-set-force-auto-hinting! | stable | 0 | procedure | 2 | none | none |
| font-set-typeface! | stable | 0 | procedure | 2 | none | none |
| font-typeface | stable | 0 | procedure | 1 | none | none |
### geometry-primitives.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| atlas-transform-coefficients | stable | 0 | procedure | 1 | none | none |
| atlas-transform? | stable | 0 | procedure | 1 | none | none |
| canvas-clip-region! | stable | 0 | procedure | 2 | none | #:operation |
| cubic-patch-colors | stable | 0 | procedure | 1 | none | none |
| cubic-patch-points | stable | 0 | procedure | 1 | none | none |
| cubic-patch-texture-coordinates | stable | 0 | procedure | 1 | none | none |
| cubic-patch? | stable | 0 | procedure | 1 | none | none |
| draw-atlas! | stable | 0 | procedure | 4 | none | #:blend-mode, #:colors, #:cull, #:paint, #:sampling |
| draw-image-lattice! | stable | 0 | procedure | 7 | none | #:paint, #:sampling |
| draw-image-nine! | stable | 0 | procedure | 7 | none | #:paint, #:sampling |
| draw-patch! | stable | 0 | procedure | 3 | none | #:blend-mode |
| draw-region! | stable | 0 | procedure | 3 | none | none |
| draw-vertices! | stable | 0 | procedure | 3 | none | #:blend-mode |
| image-lattice-bounds | stable | 0 | procedure | 1 | none | none |
| image-lattice-cell-types | stable | 0 | procedure | 1 | none | none |
| image-lattice-colors | stable | 0 | procedure | 1 | none | none |
| image-lattice-x-divisions | stable | 0 | procedure | 1 | none | none |
| image-lattice-y-divisions | stable | 0 | procedure | 1 | none | none |
| image-lattice? | stable | 0 | procedure | 1 | none | none |
| in-region-rectangles | stable | 0 | procedure | 1 | none | none |
| make-atlas-transform | stable | 0 | procedure | 2 | none | #:anchor, #:rotation, #:scale |
| make-cubic-patch | stable | 0 | procedure | 1 | none | #:colors, #:texture-coordinates |
| make-image-lattice | stable | 0 | procedure | 2 | none | #:bounds, #:cell-types, #:colors |
| make-region | stable | 0 | procedure | 0, 1 | none | none |
| make-vertices | stable | 0 | procedure | 2 | none | #:colors, #:indices, #:texture-coordinates |
| path->region | stable | 0 | procedure | 2 | none | none |
| region->path | stable | 0 | procedure | 1 | none | none |
| region-bounds | stable | 0 | procedure | 1 | none | none |
| region-complex? | stable | 0 | procedure | 1 | none | none |
| region-contains-point? | stable | 0 | procedure | 3 | none | none |
| region-contains-rect? | stable | 0 | procedure | 2 | none | none |
| region-contains-region? | stable | 0 | procedure | 2 | none | none |
| region-copy | stable | 0 | procedure | 1 | none | none |
| region-difference | stable | 0 | procedure | 2 | none | none |
| region-empty? | stable | 0 | procedure | 1 | none | none |
| region-intersect | stable | 0 | procedure | 2 | none | none |
| region-intersects? | stable | 0 | procedure | 2 | none | none |
| region-op | stable | 0 | procedure | 3 | none | none |
| region-rect? | stable | 0 | procedure | 1 | none | none |
| region-rectangles | stable | 0 | procedure | 1 | none | none |
| region-reverse-difference | stable | 0 | procedure | 2 | none | none |
| region-translate | stable | 0 | procedure | 3 | none | none |
| region-union | stable | 0 | procedure | 2 | none | none |
| region-xor | stable | 0 | procedure | 2 | none | none |
| region? | stable | 0 | procedure | 1 | none | none |
| vertices-colors | stable | 0 | procedure | 1 | none | none |
| vertices-count | stable | 0 | procedure | 1 | none | none |
| vertices-indices | stable | 0 | procedure | 1 | none | none |
| vertices-mode | stable | 0 | procedure | 1 | none | none |
| vertices-positions | stable | 0 | procedure | 1 | none | none |
| vertices-texture-coordinates | stable | 0 | procedure | 1 | none | none |
| vertices? | stable | 0 | procedure | 1 | none | none |
### geometry.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| conic->quadratics | stable | 0 | procedure | 4 | none | #:subdivisions |
| current-path-operation-limit | stable | 0 | parameter | 0, 1 | none | none |
| in-region-clipped-rectangles | stable | 0 | procedure | 2 | none | none |
| in-region-spans | stable | 0 | procedure | 4 | none | none |
| make-empty-rounded-rect | stable | 0 | procedure | 0 | none | none |
| make-nine-patch-rounded-rect | stable | 0 | procedure | 8 | none | none |
| paint->fill-path | stable | 0 | procedure | 2 | none | #:cull, #:matrix |
| paint-antialias? | stable | 0 | procedure | 1 | none | none |
| paint-blend-mode-or-src-over | stable | 0 | procedure | 1 | none | none |
| paint-cap | stable | 0 | procedure | 1 | none | none |
| paint-dither? | stable | 0 | procedure | 1 | none | none |
| paint-join | stable | 0 | procedure | 1 | none | none |
| paint-miter-limit | stable | 0 | procedure | 1 | none | none |
| paint-reset! | stable | 0 | procedure | 1 | none | none |
| paint-set-dither! | stable | 0 | procedure | 2 | none | none |
| paint-stroke-width | stable | 0 | procedure | 1 | none | none |
| paint-style | stable | 0 | procedure | 1 | none | none |
| path-add-arc! | stable | 0 | procedure | 7 | none | none |
| path-add-polygon! | stable | 0 | procedure | 2 | none | #:closed? |
| path-add-rect-start! | stable | 0 | procedure | 6 | none | #:direction |
| path-add-rounded-rect! | stable | 0 | procedure | 2, 7 | none | #:direction, #:start-index |
| path-add-transformed! | stable | 0 | procedure | 3 | none | #:mode |
| path-arc-to! | stable | 0 | procedure | 6 | none | #:direction, #:large? |
| path-arc-to-oval! | stable | 0 | procedure | 7 | none | #:force-move? |
| path-as-line | stable | 0 | procedure | 1 | none | none |
| path-as-oval | stable | 0 | procedure | 1 | none | none |
| path-as-rectangle | stable | 0 | procedure | 1 | none | none |
| path-as-rounded-rect | stable | 0 | procedure | 1 | none | none |
| path-combine | stable | 0 | procedure | 1 | none | none |
| path-rarc-to! | stable | 0 | procedure | 6 | none | #:direction, #:large? |
| path-rectangle-bounds | stable | 0 | procedure | 1 | none | none |
| path-rectangle-closed? | stable | 0 | procedure | 1 | none | none |
| path-rectangle-direction | stable | 0 | procedure | 1 | none | none |
| path-rectangle? | stable | 0 | procedure | 1 | none | none |
| path-rewind! | stable | 0 | procedure | 1 | none | none |
| path-segment-kinds | stable | 0 | procedure | 1 | none | none |
| path-tangent-arc-to! | stable | 0 | procedure | 6 | none | none |
| path-verbs | stable | 0 | procedure | 1 | none | none |
| region-clear! | stable | 0 | procedure | 1 | none | none |
| region-clipped-rectangles | stable | 0 | procedure | 2 | none | none |
| region-intersects-rect? | stable | 0 | procedure | 2 | none | none |
| region-op-rect | stable | 0 | procedure | 3 | none | none |
| region-quick-contains-rect? | stable | 0 | procedure | 2 | none | none |
| region-quick-reject-rect? | stable | 0 | procedure | 2 | none | none |
| region-quick-reject? | stable | 0 | procedure | 2 | none | none |
| region-set-rect! | stable | 0 | procedure | 2 | none | none |
| region-spans | stable | 0 | procedure | 4 | none | none |
| rounded-rect-inset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-normalize | stable | 0 | procedure | 1 | none | none |
| rounded-rect-offset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-outset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-transform | stable | 0 | procedure | 2 | none | none |
| rounded-rect-type | stable | 0 | procedure | 1 | none | none |
### gpu-context-options.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| gpu-context-options->jsexpr | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-allow-path-mask-caching? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-avoid-stencil-buffers? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-buffer-map-threshold | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-glyph-cache-texture-maximum-bytes | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-manual-mipmapping? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-runtime-program-cache-size | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options? | experimental | 0 | procedure | 1 | none | none |
| make-gpu-context-options | experimental | 0 | procedure | 0 | none | #:allow-path-mask-caching?, #:avoid-stencil-buffers?, #:buffer-map-threshold, #:glyph-cache-texture-maximum-bytes, #:manual-mipmapping?, #:runtime-program-cache-size |
### gpu-dc.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-frame-dc | experimental | 0 | procedure | 2 | none | #:background, #:color-space, #:color-type, #:sample-count, #:smoothing, #:surface-properties |
| call-with-gpu-surface-dc | experimental | 0 | procedure | 2 | none | #:background, #:clear?, #:logical-height, #:logical-width, #:smoothing |
| skia-gpu-dc-capabilities | experimental | 0 | procedure | 0 | none | none |
| skia-gpu-dc? | experimental | 0 | procedure | 1 | none | none |
### gpu-diagnostics.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| gpu-gl-has-extension? | experimental | 0 | procedure | 2 | none | none |
| gpu-gl-interface-info | experimental | 0 | procedure | 1 | none | none |
| gpu-memory-statistics | experimental | 0 | procedure | 1 | none | #:byte-limit, #:detailed?, #:dump-wrapped?, #:max-entries, #:string-limit |
### gpu-egl.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-current-egl-gpu-provider | experimental | 0 | procedure | 0 | none | none |
| make-egl-gpu-context | experimental | 0 | procedure | 0 | none | #:device-index, #:gl-interface, #:options, #:platform, #:surface |
### gpu-gl-interop.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-external-gl | experimental | 0 | procedure | 2 | none | #:wait? |
| call-with-gpu-gl-framebuffer | experimental | 0 | procedure | 5 | none | #:color-space, #:origin, #:wait? |
| gpu-copy-gl-texture | experimental | 0 | procedure | 4 | none | #:color-space, #:origin, #:premultiplied?, #:wait? |
### gpu-interop.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-external-surface | experimental | 0 | procedure | 3 | none | none |
| call-with-gpu-external-texture | experimental | 0 | procedure | 2 | none | none |
| gpu-external-texture-close! | experimental | 0 | procedure | 1 | none | none |
| gpu-external-texture-info | experimental | 0 | procedure | 1 | none | none |
| gpu-external-texture? | experimental | 0 | procedure | 1 | none | none |
| gpu-import-image | experimental | 0 | procedure | 2 | none | none |
### gpu-output.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-raster-executor | experimental | 0 | procedure | 2 | none | #:on-unavailable |
| make-gpu-raster-executor | experimental | 0 | procedure | 1 | none | none |
### gpu.rkt

Experimental optional execution/integration API; existing backend, owner-thread and document restrictions remain unchanged.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-context | experimental | 0 | procedure | 2 | none | none |
| call-with-new-gpu-context | experimental | 0 | procedure | 2 | none | none |
| exn:fail:gpu:unavailable-step | experimental | 0 | procedure | 1 | none | none |
| exn:fail:gpu:unavailable? | experimental | 0 | procedure | 1 | none | none |
| gpu-backend-capabilities | experimental | 0 | procedure | 1 | none | none |
| gpu-backend? | experimental | 0 | procedure | 1 | none | none |
| gpu-backends | experimental | 0 | procedure | 0 | none | none |
| gpu-cache-info | experimental | 0 | procedure | 1 | none | none |
| gpu-context-abandon! | experimental | 0 | procedure | 1 | none | none |
| gpu-context-backend | experimental | 0 | procedure | 1 | none | none |
| gpu-context-close! | experimental | 0 | procedure | 1 | none | none |
| gpu-context-generation | experimental | 0 | procedure | 1 | none | none |
| gpu-context-info | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options->jsexpr | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-allow-path-mask-caching? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-avoid-stencil-buffers? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-buffer-map-threshold | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-glyph-cache-texture-maximum-bytes | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-manual-mipmapping? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options-runtime-program-cache-size | experimental | 0 | procedure | 1 | none | none |
| gpu-context-options? | experimental | 0 | procedure | 1 | none | none |
| gpu-context-release-and-abandon! | experimental | 0 | procedure | 1 | none | none |
| gpu-context-request-shutdown! | experimental | 0 | procedure | 1 | none | none |
| gpu-context-state | experimental | 0 | procedure | 1 | none | none |
| gpu-context? | experimental | 0 | procedure | 1 | none | none |
| gpu-drain-pending-contexts! | experimental | 0 | procedure | 0 | none | #:abandon? |
| gpu-drain-pending-presenters! | experimental | 0 | procedure | 0 | none | none |
| gpu-drain-releases! | experimental | 0 | procedure | 1 | none | none |
| gpu-flush! | experimental | 0 | procedure | 1 | none | none |
| gpu-flush-and-submit! | experimental | 0 | procedure | 1 | none | #:wait? |
| gpu-flush-image! | experimental | 0 | procedure | 2 | none | none |
| gpu-flush-surface! | experimental | 0 | procedure | 2 | none | none |
| gpu-frame-canvas | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-context | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-expired? | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-generation | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-height | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-index | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-info | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-logical-height | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-logical-width | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-scale-x | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-scale-y | experimental | 0 | procedure | 1 | none | none |
| gpu-frame-width | experimental | 0 | procedure | 1 | none | none |
| gpu-frame? | experimental | 0 | procedure | 1 | none | none |
| gpu-free-resources! | experimental | 0 | procedure | 1 | none | none |
| gpu-gl-has-extension? | experimental | 0 | procedure | 2 | none | none |
| gpu-gl-interface-info | experimental | 0 | procedure | 1 | none | none |
| gpu-image->raster-buffer | experimental | 0 | procedure | 1 | none | #:info, #:row-bytes |
| gpu-image->raster-image | experimental | 0 | procedure | 1 | none | none |
| gpu-image->rgba-bytes | experimental | 0 | procedure | 1 | none | #:color-space, #:premultiplied? |
| gpu-image-apply-filter | experimental | 0 | procedure | 2 | #:clip | #:clip, #:subset |
| gpu-image-info | experimental | 0 | procedure | 1 | none | none |
| gpu-image-read-pixmap! | experimental | 0 | procedure | 2 | none | none |
| gpu-image-read-raster-buffer! | experimental | 0 | procedure | 2 | none | none |
| gpu-image-subset | experimental | 0 | procedure | 5 | none | none |
| gpu-image? | experimental | 0 | procedure | 1 | none | none |
| gpu-memory-statistics | experimental | 0 | procedure | 1 | none | #:byte-limit, #:detailed?, #:dump-wrapped?, #:max-entries, #:string-limit |
| gpu-perform-deferred-cleanup! | experimental | 0 | procedure | 2 | none | none |
| gpu-presenter-backend | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-close! | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-context | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-info | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-render! | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-request-render! | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter-set-render! | experimental | 0 | procedure | 2 | none | none |
| gpu-presenter-state | experimental | 0 | procedure | 1 | none | none |
| gpu-presenter? | experimental | 0 | procedure | 1 | none | none |
| gpu-provider-backend | experimental | 0 | procedure | 1 | none | none |
| gpu-provider-name | experimental | 0 | procedure | 1 | none | none |
| gpu-provider? | experimental | 0 | procedure | 1 | none | none |
| gpu-purge-bytes! | experimental | 0 | procedure | 2 | none | #:prefer-scratch? |
| gpu-purge-unlocked! | experimental | 0 | procedure | 1 | none | #:scratch-only? |
| gpu-set-cache-limit! | experimental | 0 | procedure | 2 | none | none |
| gpu-smoke-test | experimental | 0 | procedure | 1 | none | none |
| gpu-submit! | experimental | 0 | procedure | 1 | none | #:wait? |
| gpu-surface->image-info | experimental | 0 | procedure | 1 | none | none |
| gpu-surface->raster-buffer | experimental | 0 | procedure | 1 | none | #:info, #:row-bytes |
| gpu-surface->raster-image | experimental | 0 | procedure | 1 | none | none |
| gpu-surface->rgba-bytes | experimental | 0 | procedure | 1 | none | #:color-space, #:premultiplied? |
| gpu-surface-format-info | experimental | 0 | procedure | 2 | none | none |
| gpu-surface-info | experimental | 0 | procedure | 1 | none | none |
| gpu-surface-read-pixmap! | experimental | 0 | procedure | 2 | none | none |
| gpu-surface-read-raster-buffer! | experimental | 0 | procedure | 2 | none | none |
| gpu-surface-snapshot | experimental | 0 | procedure | 1 | none | none |
| gpu-surface? | experimental | 0 | procedure | 1 | none | none |
| gpu-upload-image | experimental | 0 | procedure | 2 | none | #:budgeted?, #:mipmapped? |
| gpu-wait! | experimental | 0 | procedure | 1 | none | none |
| image-residency | experimental | 0 | procedure | 1 | none | none |
| make-gpu-context | experimental | 0 | procedure | 0, 1 | none | #:adapter, #:adapter-index, #:backend, #:gl-interface, #:options |
| make-gpu-context-options | experimental | 0 | procedure | 0 | none | #:allow-path-mask-caching?, #:avoid-stencil-buffers?, #:buffer-map-threshold, #:glyph-cache-texture-maximum-bytes, #:manual-mipmapping?, #:runtime-program-cache-size |
| make-gpu-provider | experimental | 0 | procedure | 0 | #:backend, #:call-as-current, #:current?, #:key, #:name | #:backend, #:call-as-current, #:current?, #:describe, #:get-proc-address, #:key, #:name |
| make-gpu-surface | experimental | 0 | procedure | 3 | none | #:alpha-type, #:background, #:budgeted?, #:color-space, #:color-type, #:opaque?, #:sample-count, #:surface-properties |
| render-gpu->raster-image | experimental | 0 | procedure | 3 | #:backend | #:adapter, #:adapter-index, #:backend, #:background, #:provider |
| skia-resource-gpu-context | experimental | 0 | procedure | 1 | none | none |
### graphics.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| memory-statistic-kind | stable | 0 | procedure | 1 | none | none |
| memory-statistic-name | stable | 0 | procedure | 1 | none | none |
| memory-statistic-units | stable | 0 | procedure | 1 | none | none |
| memory-statistic-value | stable | 0 | procedure | 1 | none | none |
| memory-statistic-value-name | stable | 0 | procedure | 1 | none | none |
| memory-statistic? | stable | 0 | procedure | 1 | none | none |
| memory-statistics->jsexpr | stable | 0 | procedure | 1 | none | none |
| memory-statistics-detailed? | stable | 0 | procedure | 1 | none | none |
| memory-statistics-dropped-count | stable | 0 | procedure | 1 | none | none |
| memory-statistics-dump-wrapped? | stable | 0 | procedure | 1 | none | none |
| memory-statistics-entries | stable | 0 | procedure | 1 | none | none |
| memory-statistics-scope | stable | 0 | procedure | 1 | none | none |
| memory-statistics-string-bytes | stable | 0 | procedure | 1 | none | none |
| memory-statistics-truncated? | stable | 0 | procedure | 1 | none | none |
| memory-statistics? | stable | 0 | procedure | 1 | none | none |
| skia-cache-statistics | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-count-limit | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-count-used | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-limit | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-used | stable | 0 | procedure | 0 | none | none |
| skia-initialize! | stable | 0 | procedure | 0 | none | none |
| skia-memory-statistics | stable | 0 | procedure | 0 | none | #:byte-limit, #:detailed?, #:dump-wrapped?, #:max-entries, #:string-limit |
| skia-purge-all-caches! | stable | 0 | procedure | 0 | none | none |
| skia-purge-font-cache! | stable | 0 | procedure | 0 | none | none |
| skia-purge-resource-cache! | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-limit | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-single-allocation-limit | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-used | stable | 0 | procedure | 0 | none | none |
| skia-set-font-cache-count-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-font-cache-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-resource-cache-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-resource-cache-single-allocation-limit! | stable | 0 | procedure | 1 | none | none |
### image-info.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| color-space-descriptor? | stable | 0 | procedure | 1 | none | none |
| float-pixel-formats | stable | 0 | value | — | — | — |
| image-info-alpha-type | stable | 0 | procedure | 1 | none | none |
| image-info-byte-order | stable | 0 | procedure | 1 | none | none |
| image-info-bytes-per-pixel | stable | 0 | procedure | 1 | none | none |
| image-info-channel-bits | stable | 0 | procedure | 1 | none | none |
| image-info-color-space | stable | 0 | procedure | 1 | none | none |
| image-info-color-type | stable | 0 | procedure | 1 | none | none |
| image-info-height | stable | 0 | procedure | 1 | none | none |
| image-info-min-row-bytes | stable | 0 | procedure | 1 | none | none |
| image-info-sample-type | stable | 0 | procedure | 1 | none | none |
| image-info-storage-layout | stable | 0 | procedure | 1 | none | #:row-bytes |
| image-info-supports? | stable | 0 | procedure | 2 | none | none |
| image-info-width | stable | 0 | procedure | 1 | none | none |
| image-info-with-dimensions | stable | 0 | procedure | 3 | none | none |
| image-info? | stable | 0 | procedure | 1 | none | none |
| integer-pixel-formats | stable | 0 | value | — | — | — |
| make-image-info | stable | 0 | procedure | 2 | none | #:alpha-type, #:color-space, #:color-type |
| pixel-formats | stable | 0 | value | — | — | — |
### image-operations.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| image->non-texture-image | stable | 0 | procedure | 1 | none | none |
| image->raster-buffer | stable | 0 | procedure | 1 | none | #:cache?, #:info, #:row-bytes, #:sampling |
| image->raster-image | stable | 0 | procedure | 1 | none | none |
| image-alpha-only? | stable | 0 | procedure | 1 | none | none |
| image-apply-filter | stable | 0 | procedure | 2 | #:clip | #:clip, #:subset |
| image-lazy-generated? | stable | 0 | procedure | 1 | none | none |
| image-pixels-available? | stable | 0 | procedure | 1 | none | none |
| image-read-pixmap! | stable | 0 | procedure | 2 | none | #:cache?, #:source-x, #:source-y |
| image-scale-pixmap! | stable | 0 | procedure | 2 | none | #:cache?, #:sampling |
| image-texture-backed? | stable | 0 | procedure | 1 | none | none |
| image-unique-id | stable | 0 | procedure | 1 | none | none |
| image-valid? | stable | 0 | procedure | 1 | none | none |
| make-raw-image-shader | stable | 0 | procedure | 1 | none | #:matrix, #:sampling, #:tile-x, #:tile-y |
### layer-options.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| layer-options-bounds | stable | 0 | procedure | 1 | none | none |
| layer-options-f16? | stable | 0 | procedure | 1 | none | none |
| layer-options-flags | stable | 0 | procedure | 1 | none | none |
| layer-options-initialize-with-previous? | stable | 0 | procedure | 1 | none | none |
| layer-options-preserve-lcd-text? | stable | 0 | procedure | 1 | none | none |
| layer-options? | stable | 0 | procedure | 1 | none | none |
| make-layer-options | stable | 0 | procedure | 0 | none | #:bounds, #:f16?, #:initialize-with-previous?, #:preserve-lcd-text? |
### live-streams.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| copy-port/streaming | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close-input?, #:close-output?, #:limit |
| image->port | stable | 0 | procedure | 3 | none | #:cancel-evt, #:close?, #:color-space, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:limit, #:png-compression, #:quality, #:webp-lossless? |
| image-from-port | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:length, #:limit, #:normalize-origin?, #:seekable? |
| image-write-stream! | stable | 0 | procedure | 3 | none | #:color-space, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:png-compression, #:quality, #:webp-lossless? |
| live-streams-available? | stable | 0 | procedure | 0 | none | none |
| live-streams-check! | stable | 0 | procedure | 0 | none | none |
| output->port | stable | 0 | procedure | 3 | none | #:cancel-evt, #:close?, #:description, #:encoding-quality, #:id-prefix, #:limit, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| output-write-stream! | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| picture->port | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close?, #:limit |
| picture-from-port | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:height, #:length, #:limit, #:seekable?, #:trusted?, #:width |
| picture-write-stream! | stable | 0 | procedure | 2 | none | none |
### main.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| analyze-output-page | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| atlas-transform-coefficients | stable | 0 | procedure | 1 | none | none |
| atlas-transform? | stable | 0 | procedure | 1 | none | none |
| blender? | stable | 0 | procedure | 1 | none | none |
| buffered-port->input-stream | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| call-with-canvas-layer | stable | 0 | procedure | 2 | none | #:bounds, #:paint |
| call-with-canvas-layer/options | stable | 0 | procedure | 2 | none | #:backdrop, #:clip, #:options, #:paint |
| call-with-canvas-matrix | stable | 0 | procedure | 3 | none | #:replace? |
| call-with-canvas-state | stable | 0 | procedure | 2 | none | none |
| call-with-drawable | stable | 0 | procedure | 3 | none | none |
| call-with-nodraw-canvas | stable | 0 | procedure | 3 | none | none |
| call-with-nway-canvas | stable | 0 | procedure | 2 | none | none |
| call-with-output-label | stable | 0 | procedure | 2 | none | none |
| call-with-overdraw-canvas | stable | 0 | procedure | 2 | none | none |
| call-with-pdf-bytes | stable | 0 | procedure | 1 | none | #:author, #:creation-date, #:creator, #:encoding-quality, #:keywords, #:modified-date, #:pdfa?, #:producer, #:raster-dpi, #:subject, #:title |
| call-with-pdf-file | stable | 0 | procedure | 2 | none | #:author, #:creation-date, #:creator, #:encoding-quality, #:exists, #:keywords, #:modified-date, #:pdfa?, #:producer, #:raster-dpi, #:subject, #:title |
| call-with-pdf-page | stable | 0 | procedure | 4 | none | none |
| call-with-picture | stable | 0 | procedure | 3 | none | #:spatial-index |
| call-with-raster-buffer-canvas | stable | 0 | procedure | 2 | none | #:surface-properties |
| call-with-raster-buffer-pixmap | stable | 0 | procedure | 2 | none | #:writable? |
| call-with-skia-resource | stable | 0 | procedure | 2 | none | none |
| call-with-svg-bytes | stable | 0 | procedure | 3 | none | #:description, #:id-prefix, #:title |
| call-with-svg-file | stable | 0 | procedure | 4 | none | #:description, #:exists, #:id-prefix, #:title |
| call-with-svg-string | stable | 0 | procedure | 3 | none | #:description, #:id-prefix, #:title |
| canvas-annotate-url! | stable | 0 | procedure | 6 | none | none |
| canvas-annotation-backend | stable | 0 | procedure | 1 | none | none |
| canvas-clear! | stable | 0 | procedure | 2 | none | none |
| canvas-clear-color4f! | stable | 0 | procedure | 2 | none | none |
| canvas-clip-empty? | stable | 0 | procedure | 1 | none | none |
| canvas-clip-path! | stable | 0 | procedure | 2 | none | #:antialias?, #:operation |
| canvas-clip-rect! | stable | 0 | procedure | 5 | none | #:antialias?, #:operation |
| canvas-clip-rect? | stable | 0 | procedure | 1 | none | none |
| canvas-clip-region! | stable | 0 | procedure | 2 | none | #:operation |
| canvas-clip-rounded-rect! | stable | 0 | procedure | 2 | none | #:antialias?, #:operation |
| canvas-concat! | stable | 0 | procedure | 2 | none | none |
| canvas-concat-matrix3! | stable | 0 | procedure | 2 | none | none |
| canvas-concat-matrix4! | stable | 0 | procedure | 2 | none | none |
| canvas-define-destination! | stable | 0 | procedure | 4 | none | none |
| canvas-device-clip-bounds | stable | 0 | procedure | 1 | none | none |
| canvas-discard! | stable | 0 | procedure | 1 | none | none |
| canvas-execution-backend | stable | 0 | procedure | 1 | none | none |
| canvas-link-destination! | stable | 0 | procedure | 6 | none | none |
| canvas-local-clip-bounds | stable | 0 | procedure | 1 | none | none |
| canvas-matrix4 | stable | 0 | procedure | 1 | none | none |
| canvas-quick-reject? | stable | 0 | procedure | 5 | none | none |
| canvas-reset-transform! | stable | 0 | procedure | 1 | none | none |
| canvas-restore! | stable | 0 | procedure | 1 | none | none |
| canvas-restore-to-count! | stable | 0 | procedure | 2 | none | none |
| canvas-rotate! | stable | 0 | procedure | 2 | none | none |
| canvas-rotate-radians! | stable | 0 | procedure | 2 | none | none |
| canvas-save! | stable | 0 | procedure | 1 | none | none |
| canvas-save-count | stable | 0 | procedure | 1 | none | none |
| canvas-save-layer! | stable | 0 | procedure | 1 | none | #:bounds, #:paint |
| canvas-save-layer/options! | stable | 0 | procedure | 1 | none | #:backdrop, #:options, #:paint |
| canvas-scale! | stable | 0 | procedure | 2, 3 | none | none |
| canvas-set-matrix3! | stable | 0 | procedure | 2 | none | none |
| canvas-set-matrix4! | stable | 0 | procedure | 2 | none | none |
| canvas-set-transform! | stable | 0 | procedure | 2 | none | none |
| canvas-skew! | stable | 0 | procedure | 3 | none | none |
| canvas-transform | stable | 0 | procedure | 1 | none | none |
| canvas-translate! | stable | 0 | procedure | 3 | none | none |
| canvas? | stable | 0 | procedure | 1 | none | none |
| codec->image | stable | 0 | procedure | 1 | none | #:color-space, #:frame-index, #:normalize-origin? |
| codec-color-space | stable | 0 | procedure | 1 | none | none |
| codec-frame-count | stable | 0 | procedure | 1 | none | none |
| codec-frame-info | stable | 0 | procedure | 2 | none | none |
| codec-frame-info-alpha-type | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-blend | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-disposal-method | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-duration | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-fully-received? | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-has-alpha-within-bounds? | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-index | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-rect | stable | 0 | procedure | 1 | none | none |
| codec-frame-info-required-frame | stable | 0 | procedure | 1 | none | none |
| codec-frame-info? | stable | 0 | procedure | 1 | none | none |
| codec-from-bytes | stable | 0 | procedure | 1 | none | none |
| codec-from-file | stable | 0 | procedure | 1 | none | none |
| codec-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| codec-from-stream | stable | 0 | procedure | 1 | none | none |
| codec-incremental-cancel! | stable | 0 | procedure | 1 | none | none |
| codec-incremental-feed! | stable | 0 | procedure | 2 | none | #:final? |
| codec-incremental-info | stable | 0 | procedure | 1 | none | none |
| codec-incremental-origin | stable | 0 | procedure | 1 | none | none |
| codec-incremental-session? | stable | 0 | procedure | 1 | none | none |
| codec-incremental-snapshot | stable | 0 | procedure | 1 | none | none |
| codec-incremental-state | stable | 0 | procedure | 1 | none | none |
| codec-incremental-statistics | stable | 0 | procedure | 1 | none | none |
| codec-incremental-step! | stable | 0 | procedure | 1 | none | #:cancel-evt |
| codec-info | stable | 0 | procedure | 1 | none | none |
| codec-repetition-count | stable | 0 | procedure | 1 | none | none |
| codec-scaled-dimensions | stable | 0 | procedure | 2 | none | none |
| codec-scanline-from-bytes | stable | 0 | procedure | 1 | none | #:alpha-type, #:color-space, #:color-type, #:scale |
| codec-scanline-from-port/buffered | stable | 0 | procedure | 1 | none | #:alpha-type, #:cancel-evt, #:close?, #:color-space, #:color-type, #:limit, #:scale |
| codec-scanline-from-stream | stable | 0 | procedure | 1 | none | #:alpha-type, #:color-space, #:color-type, #:scale |
| codec-scanline-info | stable | 0 | procedure | 1 | none | none |
| codec-scanline-next-row | stable | 0 | procedure | 1 | none | none |
| codec-scanline-order | stable | 0 | procedure | 1 | none | none |
| codec-scanline-output-row | stable | 0 | procedure | 2 | none | none |
| codec-scanline-position | stable | 0 | procedure | 1 | none | none |
| codec-scanline-read! | stable | 0 | procedure | 1, 2 | none | #:row-bytes |
| codec-scanline-session? | stable | 0 | procedure | 1 | none | none |
| codec-scanline-skip! | stable | 0 | procedure | 2 | none | none |
| codec-scanline-source-info | stable | 0 | procedure | 1 | none | none |
| codec-scanline-state | stable | 0 | procedure | 1 | none | none |
| codec-supported-subset | stable | 0 | procedure | 5 | none | none |
| codec? | stable | 0 | procedure | 1 | none | none |
| color->argb | stable | 0 | procedure | 1 | none | none |
| color->color4f | stable | 0 | procedure | 1 | none | none |
| color->rgba | stable | 0 | procedure | 1 | none | none |
| color-filter? | stable | 0 | procedure | 1 | none | none |
| color-space->descriptor | stable | 0 | procedure | 1 | none | none |
| color-space->icc-bytes | stable | 0 | procedure | 1 | none | none |
| color-space->linear-gamma | stable | 0 | procedure | 1 | none | none |
| color-space->srgb-gamma | stable | 0 | procedure | 1 | none | none |
| color-space-descriptor? | stable | 0 | procedure | 1 | none | none |
| color-space-from-icc-bytes | stable | 0 | procedure | 1 | none | none |
| color-space-gamma-close-to-srgb? | stable | 0 | procedure | 1 | none | none |
| color-space-linear-gamma? | stable | 0 | procedure | 1 | none | none |
| color-space-srgb? | stable | 0 | procedure | 1 | none | none |
| color-space-transfer-function | stable | 0 | procedure | 1 | none | none |
| color-space-xyz-d50 | stable | 0 | procedure | 1 | none | none |
| color-space=? | stable | 0 | procedure | 2 | none | none |
| color-space? | stable | 0 | procedure | 1 | none | none |
| color4f->rgba | stable | 0 | procedure | 1 | none | #:out-of-range |
| color4f->vector | stable | 0 | procedure | 1 | none | none |
| color4f-alpha | stable | 0 | procedure | 1 | none | none |
| color4f-blue | stable | 0 | procedure | 1 | none | none |
| color4f-green | stable | 0 | procedure | 1 | none | none |
| color4f-red | stable | 0 | procedure | 1 | none | none |
| color4f? | stable | 0 | procedure | 1 | none | none |
| color? | stable | 0 | procedure | 1 | none | none |
| conic->quadratics | stable | 0 | procedure | 4 | none | #:subdivisions |
| copy-port/streaming | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close-input?, #:close-output?, #:limit |
| cubic-patch-colors | stable | 0 | procedure | 1 | none | none |
| cubic-patch-points | stable | 0 | procedure | 1 | none | none |
| cubic-patch-texture-coordinates | stable | 0 | procedure | 1 | none | none |
| cubic-patch? | stable | 0 | procedure | 1 | none | none |
| current-output-audit-event-limit | stable | 0 | parameter | 0, 1 | none | none |
| current-path-operation-limit | stable | 0 | parameter | 0, 1 | none | none |
| current-raster-output-scale | stable | 0 | parameter | 0, 1 | none | none |
| current-skia-byte-limit | stable | 0 | parameter | 0, 1 | none | none |
| current-text-output-mode | stable | 0 | parameter | 0, 1 | none | none |
| default-font-manager | stable | 0 | procedure | 0 | none | none |
| descriptor->color-space | stable | 0 | procedure | 1 | none | none |
| destination-id | stable | 0 | procedure | 1 | none | none |
| draw-arc! | stable | 0 | procedure | 8 | none | #:use-center? |
| draw-atlas! | stable | 0 | procedure | 4 | none | #:blend-mode, #:colors, #:cull, #:paint, #:sampling |
| draw-atlas/portable! | stable | 0 | procedure | 4 | none | #:alpha, #:sampling |
| draw-circle! | stable | 0 | procedure | 5 | none | none |
| draw-color! | stable | 0 | procedure | 2 | none | #:blend-mode |
| draw-color4f! | stable | 0 | procedure | 2 | none | #:blend-mode |
| draw-double-rounded-rect! | stable | 0 | procedure | 4 | none | none |
| draw-drawable! | stable | 0 | procedure | 2 | none | #:matrix, #:mode |
| draw-image! | stable | 0 | procedure | 4 | none | #:paint, #:sampling |
| draw-image-lattice! | stable | 0 | procedure | 7 | none | #:paint, #:sampling |
| draw-image-lattice/portable! | stable | 0 | procedure | 7 | none | #:alpha, #:sampling |
| draw-image-nine! | stable | 0 | procedure | 7 | none | #:paint, #:sampling |
| draw-image-nine/portable! | stable | 0 | procedure | 7 | none | #:alpha, #:sampling |
| draw-image-rect! | stable | 0 | procedure | 6 | none | #:paint, #:sampling |
| draw-image-subrect! | stable | 0 | procedure | 10 | none | #:paint, #:sampling |
| draw-line! | stable | 0 | procedure | 6 | none | none |
| draw-markers! | stable | 0 | procedure | 4 | none | #:shape |
| draw-mixed-text-layout! | stable | 0 | procedure | 5 | none | none |
| draw-output-group! | stable | 0 | procedure | 6 | none | #:color-space, #:label, #:padding, #:policy, #:raster-executor, #:scale |
| draw-output-page! | stable | 0 | procedure | 2 | none | #:raster-dpi, #:text-mode |
| draw-oval! | stable | 0 | procedure | 6 | none | none |
| draw-paint! | stable | 0 | procedure | 2 | none | none |
| draw-patch! | stable | 0 | procedure | 3 | none | #:blend-mode |
| draw-path! | stable | 0 | procedure | 3 | none | none |
| draw-picture! | stable | 0 | procedure | 2 | none | #:height, #:width, #:x, #:y |
| draw-point! | stable | 0 | procedure | 4 | none | none |
| draw-points! | stable | 0 | procedure | 3 | none | #:mode |
| draw-polygon! | stable | 0 | procedure | 3 | none | #:closed? |
| draw-rasterized! | stable | 0 | procedure | 6 | none | #:color-space, #:padding, #:scale |
| draw-rect! | stable | 0 | procedure | 6 | none | none |
| draw-region! | stable | 0 | procedure | 3 | none | none |
| draw-rounded-rect! | stable | 0 | procedure | 3, 8 | none | none |
| draw-shaped-run! | stable | 0 | procedure | 5 | none | none |
| draw-shaped-run/on-path! | stable | 0 | procedure | 4 | none | #:contour, #:force-closed?, #:normal-offset, #:start-offset |
| draw-shaped-text! | stable | 0 | procedure | 6 | none | #:direction, #:features, #:language, #:script |
| draw-simple-text! | stable | 0 | procedure | 6 | none | none |
| draw-text-blob! | stable | 0 | procedure | 5 | none | none |
| draw-text-layout! | stable | 0 | procedure | 5 | none | none |
| draw-vertices! | stable | 0 | procedure | 3 | none | #:blend-mode |
| drawable->picture | stable | 0 | procedure | 1 | none | none |
| drawable-approximate-bytes-used | stable | 0 | procedure | 1 | none | none |
| drawable-bounds | stable | 0 | procedure | 1 | none | none |
| drawable-generation-id | stable | 0 | procedure | 1 | none | none |
| drawable-notify-drawing-changed! | stable | 0 | procedure | 1 | none | none |
| drawable? | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-alpha-type | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-color-type | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-display-height | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-display-width | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-format | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-frame-count | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-from-bytes | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-from-file | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-height | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-origin | stable | 0 | procedure | 1 | none | none |
| encoded-image-info-width | stable | 0 | procedure | 1 | none | none |
| encoded-image-info? | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline-native-code | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline-result | stable | 0 | procedure | 1 | none | none |
| exn:fail:codec-scanline? | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-audit-event | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-audit? | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-group-report | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-group? | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-diagnostics | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-kind | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-source | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl? | stable | 0 | procedure | 1 | none | none |
| float-pixel-formats | stable | 0 | value | — | — | — |
| font-baseline-snap? | stable | 0 | procedure | 1 | none | none |
| font-break-text | stable | 0 | procedure | 3 | none | #:paint |
| font-char->glyph | stable | 0 | procedure | 2 | none | none |
| font-edging | stable | 0 | procedure | 1 | none | none |
| font-embedded-bitmaps? | stable | 0 | procedure | 1 | none | none |
| font-embolden? | stable | 0 | procedure | 1 | none | none |
| font-force-auto-hinting? | stable | 0 | procedure | 1 | none | none |
| font-get-metrics | stable | 0 | procedure | 1 | none | none |
| font-glyph-bounds | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-path | stable | 0 | procedure | 2 | none | none |
| font-glyph-paths | stable | 0 | procedure | 2 | none | none |
| font-glyph-positions | stable | 0 | procedure | 2 | none | #:origin |
| font-glyph-widths | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-widths+bounds | stable | 0 | procedure | 2 | none | #:paint |
| font-glyph-x-positions | stable | 0 | procedure | 2 | none | #:origin |
| font-hinting | stable | 0 | procedure | 1 | none | none |
| font-linear-metrics? | stable | 0 | procedure | 1 | none | none |
| font-manager-families | stable | 0 | procedure | 1 | none | none |
| font-manager-family-count | stable | 0 | procedure | 1 | none | none |
| font-manager-family-name | stable | 0 | procedure | 2 | none | none |
| font-manager-match-character | stable | 0 | procedure | 2 | none | #:family, #:languages, #:slant, #:weight, #:width |
| font-manager-match-family | stable | 0 | procedure | 2 | none | #:slant, #:weight, #:width |
| font-manager-style-set | stable | 0 | procedure | 2 | none | none |
| font-manager-style-set-ref | stable | 0 | procedure | 2 | none | none |
| font-manager-typeface-from-bytes | stable | 0 | procedure | 2 | none | #:index |
| font-manager? | stable | 0 | procedure | 1 | none | none |
| font-metrics-ascent | stable | 0 | procedure | 1 | none | none |
| font-metrics-average-character-width | stable | 0 | procedure | 1 | none | none |
| font-metrics-bottom | stable | 0 | procedure | 1 | none | none |
| font-metrics-cap-height | stable | 0 | procedure | 1 | none | none |
| font-metrics-descent | stable | 0 | procedure | 1 | none | none |
| font-metrics-leading | stable | 0 | procedure | 1 | none | none |
| font-metrics-max-character-width | stable | 0 | procedure | 1 | none | none |
| font-metrics-spacing | stable | 0 | procedure | 1 | none | none |
| font-metrics-strikeout-position | stable | 0 | procedure | 1 | none | none |
| font-metrics-strikeout-thickness | stable | 0 | procedure | 1 | none | none |
| font-metrics-top | stable | 0 | procedure | 1 | none | none |
| font-metrics-underline-position | stable | 0 | procedure | 1 | none | none |
| font-metrics-underline-thickness | stable | 0 | procedure | 1 | none | none |
| font-metrics-x-height | stable | 0 | procedure | 1 | none | none |
| font-metrics-x-max | stable | 0 | procedure | 1 | none | none |
| font-metrics-x-min | stable | 0 | procedure | 1 | none | none |
| font-metrics? | stable | 0 | procedure | 1 | none | none |
| font-scale-x | stable | 0 | procedure | 1 | none | none |
| font-set-baseline-snap! | stable | 0 | procedure | 2 | none | none |
| font-set-edging! | stable | 0 | procedure | 2 | none | none |
| font-set-embedded-bitmaps! | stable | 0 | procedure | 2 | none | none |
| font-set-embolden! | stable | 0 | procedure | 2 | none | none |
| font-set-force-auto-hinting! | stable | 0 | procedure | 2 | none | none |
| font-set-hinting! | stable | 0 | procedure | 2 | none | none |
| font-set-linear-metrics! | stable | 0 | procedure | 2 | none | none |
| font-set-scale-x! | stable | 0 | procedure | 2 | none | none |
| font-set-size! | stable | 0 | procedure | 2 | none | none |
| font-set-skew-x! | stable | 0 | procedure | 2 | none | none |
| font-set-subpixel! | stable | 0 | procedure | 2 | none | none |
| font-set-typeface! | stable | 0 | procedure | 2 | none | none |
| font-size | stable | 0 | procedure | 1 | none | none |
| font-skew-x | stable | 0 | procedure | 1 | none | none |
| font-style-entry-index | stable | 0 | procedure | 1 | none | none |
| font-style-entry-name | stable | 0 | procedure | 1 | none | none |
| font-style-entry-style | stable | 0 | procedure | 1 | none | none |
| font-style-entry? | stable | 0 | procedure | 1 | none | none |
| font-style-set-count | stable | 0 | procedure | 1 | none | none |
| font-style-set-match | stable | 0 | procedure | 1, 2 | none | none |
| font-style-set-ref | stable | 0 | procedure | 2 | none | none |
| font-style-set-styles | stable | 0 | procedure | 1 | none | none |
| font-style-set-typeface | stable | 0 | procedure | 2 | none | none |
| font-style-set? | stable | 0 | procedure | 1 | none | none |
| font-style-slant | stable | 0 | procedure | 1 | none | none |
| font-style-weight | stable | 0 | procedure | 1 | none | none |
| font-style-width | stable | 0 | procedure | 1 | none | none |
| font-style? | stable | 0 | procedure | 1 | none | none |
| font-subpixel? | stable | 0 | procedure | 1 | none | none |
| font-table-tag | stable | 0 | procedure | 1 | none | none |
| font-table-tag->bytes | stable | 0 | procedure | 1 | none | none |
| font-text->glyphs | stable | 0 | procedure | 2 | none | none |
| font-typeface | stable | 0 | procedure | 1 | none | none |
| font? | stable | 0 | procedure | 1 | none | none |
| harfbuzz-available? | stable | 0 | procedure | 0 | none | none |
| harfbuzz-check! | stable | 0 | procedure | 0 | none | none |
| harfbuzz-native-library-path | stable | 0 | procedure | 0 | none | none |
| harfbuzz-native-version | stable | 0 | procedure | 0 | none | none |
| harfbuzz-package-version | stable | 0 | value | — | — | — |
| image->encoded-bytes | stable | 0 | procedure | 2 | none | #:color-space, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:png-compression, #:quality, #:webp-lossless? |
| image->image-info | stable | 0 | procedure | 1 | none | none |
| image->jpeg-bytes | stable | 0 | procedure | 1 | none | #:alpha, #:color-space, #:downsample, #:icc-description, #:icc-profile, #:quality |
| image->non-texture-image | stable | 0 | procedure | 1 | none | none |
| image->png-bytes | stable | 0 | procedure | 1 | none | #:color-space, #:compression, #:icc-description, #:icc-profile |
| image->port | stable | 0 | procedure | 3 | none | #:cancel-evt, #:close?, #:color-space, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:limit, #:png-compression, #:quality, #:webp-lossless? |
| image->raster-buffer | stable | 0 | procedure | 1 | none | #:cache?, #:info, #:row-bytes, #:sampling |
| image->raster-image | stable | 0 | procedure | 1 | none | none |
| image->rgba-bytes | stable | 0 | procedure | 1 | none | #:color-space, #:premultiplied? |
| image->webp-bytes | stable | 0 | procedure | 1 | none | #:color-space, #:icc-description, #:icc-profile, #:lossless?, #:quality |
| image-alpha-only? | stable | 0 | procedure | 1 | none | none |
| image-alpha-type | stable | 0 | procedure | 1 | none | none |
| image-apply-filter | stable | 0 | procedure | 2 | #:clip | #:clip, #:subset |
| image-color-space | stable | 0 | procedure | 1 | none | none |
| image-color-type | stable | 0 | procedure | 1 | none | none |
| image-convert-color-space | stable | 0 | procedure | 2 | none | #:source-color-space |
| image-filter? | stable | 0 | procedure | 1 | none | none |
| image-frame-from-bytes | stable | 0 | procedure | 1, 2 | none | #:color-space, #:normalize-origin? |
| image-frame-from-file | stable | 0 | procedure | 1, 2 | none | #:color-space, #:normalize-origin? |
| image-from-bytes | stable | 0 | procedure | 1 | none | none |
| image-from-file | stable | 0 | procedure | 1 | none | none |
| image-from-port | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:length, #:limit, #:normalize-origin?, #:seekable? |
| image-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| image-grid-cell-color | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-column | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-destination | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-kind | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-row | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-source | stable | 0 | procedure | 1 | none | none |
| image-grid-cell? | stable | 0 | procedure | 1 | none | none |
| image-grid-plan->jsexpr | stable | 0 | procedure | 1 | none | none |
| image-height | stable | 0 | procedure | 1 | none | none |
| image-info-alpha-type | stable | 0 | procedure | 1 | none | none |
| image-info-byte-order | stable | 0 | procedure | 1 | none | none |
| image-info-bytes-per-pixel | stable | 0 | procedure | 1 | none | none |
| image-info-channel-bits | stable | 0 | procedure | 1 | none | none |
| image-info-color-space | stable | 0 | procedure | 1 | none | none |
| image-info-color-type | stable | 0 | procedure | 1 | none | none |
| image-info-height | stable | 0 | procedure | 1 | none | none |
| image-info-min-row-bytes | stable | 0 | procedure | 1 | none | none |
| image-info-sample-type | stable | 0 | procedure | 1 | none | none |
| image-info-storage-layout | stable | 0 | procedure | 1 | none | #:row-bytes |
| image-info-supports? | stable | 0 | procedure | 2 | none | none |
| image-info-width | stable | 0 | procedure | 1 | none | none |
| image-info-with-dimensions | stable | 0 | procedure | 3 | none | none |
| image-info? | stable | 0 | procedure | 1 | none | none |
| image-lattice-bounds | stable | 0 | procedure | 1 | none | none |
| image-lattice-cell-types | stable | 0 | procedure | 1 | none | none |
| image-lattice-colors | stable | 0 | procedure | 1 | none | none |
| image-lattice-plan | stable | 0 | procedure | 7 | none | none |
| image-lattice-x-divisions | stable | 0 | procedure | 1 | none | none |
| image-lattice-y-divisions | stable | 0 | procedure | 1 | none | none |
| image-lattice? | stable | 0 | procedure | 1 | none | none |
| image-lazy-generated? | stable | 0 | procedure | 1 | none | none |
| image-nine-plan | stable | 0 | procedure | 7 | none | none |
| image-original-encoded-bytes | stable | 0 | procedure | 1 | none | none |
| image-pixels-available? | stable | 0 | procedure | 1 | none | none |
| image-read-pixmap! | stable | 0 | procedure | 2 | none | #:cache?, #:source-x, #:source-y |
| image-scale-pixmap! | stable | 0 | procedure | 2 | none | #:cache?, #:sampling |
| image-subset | stable | 0 | procedure | 5 | none | none |
| image-texture-backed? | stable | 0 | procedure | 1 | none | none |
| image-unique-id | stable | 0 | procedure | 1 | none | none |
| image-valid? | stable | 0 | procedure | 1 | none | none |
| image-width | stable | 0 | procedure | 1 | none | none |
| image-write-stream! | stable | 0 | procedure | 3 | none | #:color-space, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:png-compression, #:quality, #:webp-lossless? |
| image? | stable | 0 | procedure | 1 | none | none |
| in-path-segments | stable | 0 | procedure | 1 | none | #:force-closed?, #:mode |
| in-region-clipped-rectangles | stable | 0 | procedure | 2 | none | none |
| in-region-rectangles | stable | 0 | procedure | 1 | none | none |
| in-region-spans | stable | 0 | procedure | 4 | none | none |
| incremental-progress-initialized-rows | stable | 0 | procedure | 1 | none | none |
| incremental-progress-result | stable | 0 | procedure | 1 | none | none |
| incremental-progress-state | stable | 0 | procedure | 1 | none | none |
| incremental-progress? | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot->raster-buffer | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-bytes | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-info | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-progress | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot-row-bytes | stable | 0 | procedure | 1 | none | none |
| incremental-snapshot? | stable | 0 | procedure | 1 | none | none |
| input-stream->bytes | stable | 0 | procedure | 1 | none | none |
| input-stream-at-end? | stable | 0 | procedure | 1 | none | none |
| input-stream-duplicate | stable | 0 | procedure | 1 | none | none |
| input-stream-fork | stable | 0 | procedure | 1 | none | none |
| input-stream-length | stable | 0 | procedure | 1 | none | none |
| input-stream-move! | stable | 0 | procedure | 2 | none | none |
| input-stream-peek-bytes | stable | 0 | procedure | 2 | none | none |
| input-stream-position | stable | 0 | procedure | 1 | none | none |
| input-stream-read-bytes | stable | 0 | procedure | 2 | none | none |
| input-stream-rewind! | stable | 0 | procedure | 1 | none | none |
| input-stream-seek! | stable | 0 | procedure | 2 | none | none |
| input-stream-skip! | stable | 0 | procedure | 2 | none | none |
| integer-pixel-formats | stable | 0 | value | — | — | — |
| layer-options-bounds | stable | 0 | procedure | 1 | none | none |
| layer-options-f16? | stable | 0 | procedure | 1 | none | none |
| layer-options-flags | stable | 0 | procedure | 1 | none | none |
| layer-options-initialize-with-previous? | stable | 0 | procedure | 1 | none | none |
| layer-options-preserve-lcd-text? | stable | 0 | procedure | 1 | none | none |
| layer-options? | stable | 0 | procedure | 1 | none | none |
| layout-break-opportunity-index | stable | 0 | procedure | 1 | none | none |
| layout-break-opportunity-insert | stable | 0 | procedure | 1 | none | none |
| layout-break-opportunity? | stable | 0 | procedure | 1 | none | none |
| layout-mixed-text | stable | 0 | procedure | 3 | none | #:align, #:break-provider, #:direction, #:features, #:language, #:line-height, #:width |
| layout-text | stable | 0 | procedure | 2 | none | #:align, #:break-provider, #:direction, #:features, #:language, #:line-height, #:script, #:width |
| live-streams-available? | stable | 0 | procedure | 0 | none | none |
| live-streams-check! | stable | 0 | procedure | 0 | none | none |
| make-1d-path-effect | stable | 0 | procedure | 2, 3 | none | #:style |
| make-2d-line-path-effect | stable | 0 | procedure | 2 | none | none |
| make-2d-path-effect | stable | 0 | procedure | 2 | none | none |
| make-arithmetic-blender | stable | 0 | procedure | 4 | none | #:enforce-premul? |
| make-arithmetic-image-filter | stable | 0 | procedure | 6 | none | #:crop, #:enforce-premul? |
| make-atlas-transform | stable | 0 | procedure | 2 | none | #:anchor, #:rotation, #:scale |
| make-blend-color-filter | stable | 0 | procedure | 2 | none | none |
| make-blend-image-filter | stable | 0 | procedure | 3 | none | #:crop |
| make-blend-mode-blender | stable | 0 | procedure | 1 | none | none |
| make-blend-shader | stable | 0 | procedure | 3 | none | none |
| make-blender-image-filter | stable | 0 | procedure | 3 | none | #:crop |
| make-blender-shader | stable | 0 | procedure | 3 | none | none |
| make-blur-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input, #:tile-mode |
| make-blur-mask-filter | stable | 0 | procedure | 1 | none | #:respect-ctm?, #:style |
| make-clip-mask-filter | stable | 0 | procedure | 2 | none | none |
| make-codec-incremental | stable | 0 | procedure | 0 | none | #:alpha-type, #:color-space, #:color-type, #:limit, #:row-bytes |
| make-color-filter-image-filter | stable | 0 | procedure | 1 | none | #:crop, #:input |
| make-color-matrix-filter | stable | 0 | procedure | 1 | none | none |
| make-color-shader | stable | 0 | procedure | 1 | none | none |
| make-color4f | stable | 0 | procedure | 3, 4 | none | none |
| make-color4f-shader | stable | 0 | procedure | 1 | #:color-space | #:color-space |
| make-compose-color-filter | stable | 0 | procedure | 2 | none | none |
| make-compose-image-filter | stable | 0 | procedure | 2 | none | #:crop |
| make-compose-path-effect | stable | 0 | procedure | 2 | none | none |
| make-corner-path-effect | stable | 0 | procedure | 1 | none | none |
| make-crop-image-filter | stable | 0 | procedure | 1 | none | #:input |
| make-cubic-patch | stable | 0 | procedure | 1 | none | #:colors, #:texture-coordinates |
| make-dash-path-effect | stable | 0 | procedure | 1, 2 | none | none |
| make-dilate-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input |
| make-discrete-path-effect | stable | 0 | procedure | 2, 3 | none | none |
| make-displacement-map-image-filter | stable | 0 | procedure | 5 | none | #:crop |
| make-distant-lit-diffuse-image-filter | stable | 0 | procedure | 2 | none | #:coefficient, #:crop, #:input, #:surface-scale |
| make-distant-lit-specular-image-filter | stable | 0 | procedure | 2 | none | #:coefficient, #:crop, #:input, #:shininess, #:surface-scale |
| make-drop-shadow-image-filter | stable | 0 | procedure | 5 | none | #:crop, #:input |
| make-drop-shadow-only-image-filter | stable | 0 | procedure | 5 | none | #:crop, #:input |
| make-empty-font-style-set | stable | 0 | procedure | 0 | none | none |
| make-empty-rounded-rect | stable | 0 | procedure | 0 | none | none |
| make-empty-shader | stable | 0 | procedure | 0 | none | none |
| make-erode-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input |
| make-file-input-stream | stable | 0 | procedure | 1 | none | #:limit |
| make-file-output-stream | stable | 0 | procedure | 1 | none | #:exists, #:limit |
| make-font | stable | 0 | procedure | 0, 1 | none | #:baseline-snap?, #:edging, #:embedded-bitmaps?, #:embolden?, #:force-auto-hinting?, #:hinting, #:linear-metrics?, #:scale-x, #:size, #:skew-x, #:subpixel? |
| make-font-manager | stable | 0 | procedure | 0 | none | none |
| make-font-style | stable | 0 | procedure | 0 | none | #:slant, #:weight, #:width |
| make-fractal-noise-shader | stable | 0 | procedure | 3, 4 | none | #:tile-size |
| make-gamma-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-high-contrast-color-filter | stable | 0 | procedure | 0 | none | #:contrast, #:grayscale?, #:invert-style |
| make-hsla-matrix-filter | stable | 0 | procedure | 1 | none | none |
| make-image-info | stable | 0 | procedure | 2 | none | #:alpha-type, #:color-space, #:color-type |
| make-image-lattice | stable | 0 | procedure | 2 | none | #:bounds, #:cell-types, #:colors |
| make-image-shader | stable | 0 | procedure | 1 | none | #:matrix, #:sampling, #:tile-x, #:tile-y |
| make-image-source-filter | stable | 0 | procedure | 1 | none | #:crop, #:destination, #:sampling, #:source |
| make-layer-options | stable | 0 | procedure | 0 | none | #:bounds, #:f16?, #:initialize-with-previous?, #:preserve-lcd-text? |
| make-layout-break-opportunity | stable | 0 | procedure | 1, 2 | none | none |
| make-lerp-color-filter | stable | 0 | procedure | 3 | none | none |
| make-lighting-color-filter | stable | 0 | procedure | 2 | none | none |
| make-linear-gradient-color4f-shader | stable | 0 | procedure | 5 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| make-linear-gradient-shader | stable | 0 | procedure | 5 | none | #:matrix, #:positions, #:tile-mode |
| make-linear-srgb-color-space | stable | 0 | procedure | 0 | none | none |
| make-linear-to-srgb-gamma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-luma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-magnifier-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input, #:inset, #:sampling |
| make-matrix | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6 | none | none |
| make-matrix-convolution-image-filter | stable | 0 | procedure | 3 | none | #:bias, #:convolve-alpha?, #:crop, #:gain, #:input, #:offset, #:tile-mode |
| make-matrix-transform-image-filter | stable | 0 | procedure | 1 | none | #:crop, #:input, #:sampling |
| make-matrix3 | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | none | none |
| make-matrix4 | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 | none | none |
| make-memory-input-stream | stable | 0 | procedure | 1 | none | #:limit |
| make-memory-output-stream | stable | 0 | procedure | 0 | none | #:limit |
| make-merge-image-filter | stable | 0 | procedure | 1 | none | #:crop |
| make-nine-patch-rounded-rect | stable | 0 | procedure | 8 | none | none |
| make-offset-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input |
| make-output-page | stable | 0 | procedure | 3 | none | #:background, #:clip?, #:margins, #:unit |
| make-paint | stable | 0 | procedure | 0 | none | #:antialias?, #:blend-mode, #:cap, #:color, #:color-filter, #:image-filter, #:join, #:mask-filter, #:miter-limit, #:path-effect, #:shader, #:stroke-width, #:style |
| make-paint/color4f | stable | 0 | procedure | 1 | #:color-space | #:antialias?, #:color-space, #:stroke-width, #:style |
| make-path | stable | 0 | procedure | 0, 1 | none | #:fill-rule |
| make-path-measure | stable | 0 | procedure | 1 | none | #:force-closed?, #:res-scale |
| make-pdf-document | stable | 0 | procedure | 0 | none | #:author, #:creation-date, #:creator, #:encoding-quality, #:keywords, #:modified-date, #:pdfa?, #:producer, #:raster-dpi, #:subject, #:title |
| make-picture-image-filter | stable | 0 | procedure | 1 | none | #:crop, #:target |
| make-picture-recorder | stable | 0 | procedure | 0 | none | none |
| make-picture-shader | stable | 0 | procedure | 1 | none | #:local-matrix, #:sampling, #:tile-rect, #:tile-x, #:tile-y |
| make-point-lit-diffuse-image-filter | stable | 0 | procedure | 2 | none | #:coefficient, #:crop, #:input, #:surface-scale |
| make-point-lit-specular-image-filter | stable | 0 | procedure | 2 | none | #:coefficient, #:crop, #:input, #:shininess, #:surface-scale |
| make-positioned-text-blob | stable | 0 | procedure | 3 | none | none |
| make-radial-gradient-color4f-shader | stable | 0 | procedure | 4 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| make-radial-gradient-shader | stable | 0 | procedure | 4 | none | #:matrix, #:positions, #:tile-mode |
| make-raster-buffer | stable | 0 | procedure | 2 | none | #:color-space, #:row-bytes |
| make-raster-buffer-from-info | stable | 0 | procedure | 1 | none | #:row-bytes |
| make-raw-image-shader | stable | 0 | procedure | 1 | none | #:matrix, #:sampling, #:tile-x, #:tile-y |
| make-region | stable | 0 | procedure | 0, 1 | none | none |
| make-rgb-color-space | stable | 0 | procedure | 2 | none | none |
| make-rounded-rect | stable | 0 | procedure | 4 | none | #:radii |
| make-runtime-effect | stable | 0 | procedure | 1 | none | #:kind |
| make-shader-image-filter | stable | 0 | procedure | 1 | none | #:crop, #:dither? |
| make-shader-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-shaper | stable | 0 | procedure | 1 | none | none |
| make-spot-lit-diffuse-image-filter | stable | 0 | procedure | 3 | none | #:coefficient, #:crop, #:cutoff-angle, #:exponent, #:input, #:surface-scale |
| make-spot-lit-specular-image-filter | stable | 0 | procedure | 3 | none | #:coefficient, #:crop, #:cutoff-angle, #:exponent, #:input, #:shininess, #:surface-scale |
| make-srgb-color-space | stable | 0 | procedure | 0 | none | none |
| make-srgb-to-linear-gamma-color-filter | stable | 0 | procedure | 0 | none | none |
| make-sum-path-effect | stable | 0 | procedure | 2 | none | none |
| make-surface | stable | 0 | procedure | 2 | none | #:background, #:color-space, #:surface-properties |
| make-surface-from-info | stable | 0 | procedure | 1 | none | #:background, #:row-bytes, #:surface-properties |
| make-surface-properties | stable | 0 | procedure | 0 | none | #:always-dither?, #:device-independent-fonts?, #:dynamic-msaa?, #:pixel-geometry |
| make-svg-document | stable | 0 | procedure | 2 | none | #:description, #:id-prefix, #:title |
| make-sweep-gradient-color4f-shader | stable | 0 | procedure | 3 | #:color-space | #:color-space, #:end-angle, #:matrix, #:positions, #:start-angle, #:tile-mode |
| make-sweep-gradient-shader | stable | 0 | procedure | 3 | none | #:end-angle, #:matrix, #:positions, #:start-angle, #:tile-mode |
| make-table-argb-color-filter | stable | 0 | procedure | 0 | none | #:alpha, #:blue, #:green, #:red |
| make-table-color-filter | stable | 0 | procedure | 1 | none | none |
| make-table-mask-filter | stable | 0 | procedure | 1 | none | none |
| make-text-blob-builder | stable | 0 | procedure | 0 | none | none |
| make-tile-image-filter | stable | 0 | procedure | 2 | none | #:crop, #:input |
| make-transfer-function | stable | 0 | procedure | 7 | none | none |
| make-trim-path-effect | stable | 0 | procedure | 2 | none | #:mode |
| make-turbulence-shader | stable | 0 | procedure | 3, 4 | none | #:tile-size |
| make-two-point-conical-gradient-color4f-shader | stable | 0 | procedure | 7 | #:color-space | #:color-space, #:matrix, #:positions, #:tile-mode |
| make-two-point-conical-gradient-shader | stable | 0 | procedure | 7 | none | #:matrix, #:positions, #:tile-mode |
| make-typeface | stable | 0 | procedure | 0 | none | none |
| make-vertices | stable | 0 | procedure | 2 | none | #:colors, #:indices, #:texture-coordinates |
| mask-filter? | stable | 0 | procedure | 1 | none | none |
| matrix->matrix3 | stable | 0 | procedure | 1 | none | none |
| matrix->matrix4 | stable | 0 | procedure | 1 | none | none |
| matrix->vector | stable | 0 | procedure | 1 | none | none |
| matrix-compose | stable | 0 | procedure | 0+ | none | none |
| matrix-identity | stable | 0 | value | — | — | — |
| matrix-invert | stable | 0 | procedure | 1 | none | none |
| matrix-map-point | stable | 0 | procedure | 3 | none | none |
| matrix-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix-map-vector | stable | 0 | procedure | 3 | none | none |
| matrix-rotate-degrees | stable | 0 | procedure | 1 | none | none |
| matrix-rotate-radians | stable | 0 | procedure | 1 | none | none |
| matrix-scale | stable | 0 | procedure | 1, 2 | none | none |
| matrix-skew | stable | 0 | procedure | 2 | none | none |
| matrix-translate | stable | 0 | procedure | 2 | none | none |
| matrix-x0 | stable | 0 | procedure | 1 | none | none |
| matrix-xx | stable | 0 | procedure | 1 | none | none |
| matrix-xy | stable | 0 | procedure | 1 | none | none |
| matrix-y0 | stable | 0 | procedure | 1 | none | none |
| matrix-yx | stable | 0 | procedure | 1 | none | none |
| matrix-yy | stable | 0 | procedure | 1 | none | none |
| matrix3->matrix | stable | 0 | procedure | 1 | none | none |
| matrix3->matrix4 | stable | 0 | procedure | 1 | none | none |
| matrix3->vector | stable | 0 | procedure | 1 | none | none |
| matrix3-affine? | stable | 0 | procedure | 1 | none | none |
| matrix3-compose | stable | 0 | procedure | 0+ | none | none |
| matrix3-identity | stable | 0 | value | — | — | — |
| matrix3-invert | stable | 0 | procedure | 1 | none | none |
| matrix3-map-homogeneous | stable | 0 | procedure | 3, 4 | none | none |
| matrix3-map-point | stable | 0 | procedure | 3 | none | none |
| matrix3-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix3-perspective | stable | 0 | procedure | 2 | none | none |
| matrix3-ref | stable | 0 | procedure | 3 | none | none |
| matrix3-transpose | stable | 0 | procedure | 1 | none | none |
| matrix3? | stable | 0 | procedure | 1 | none | none |
| matrix4->matrix | stable | 0 | procedure | 1 | none | none |
| matrix4->matrix3 | stable | 0 | procedure | 1 | none | none |
| matrix4->vector | stable | 0 | procedure | 1 | none | none |
| matrix4-affine-2d? | stable | 0 | procedure | 1 | none | none |
| matrix4-compose | stable | 0 | procedure | 0+ | none | none |
| matrix4-identity | stable | 0 | value | — | — | — |
| matrix4-invert | stable | 0 | procedure | 1 | none | none |
| matrix4-map-homogeneous | stable | 0 | procedure | 3, 4, 5 | none | none |
| matrix4-map-point | stable | 0 | procedure | 3, 4 | none | none |
| matrix4-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix4-perspective | stable | 0 | procedure | 1 | none | none |
| matrix4-project-xy | stable | 0 | procedure | 1 | none | none |
| matrix4-ref | stable | 0 | procedure | 3 | none | none |
| matrix4-rotate-x-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-rotate-y-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-rotate-z-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-scale | stable | 0 | procedure | 1, 2, 3 | none | none |
| matrix4-translate | stable | 0 | procedure | 2, 3 | none | none |
| matrix4-transpose | stable | 0 | procedure | 1 | none | none |
| matrix4? | stable | 0 | procedure | 1 | none | none |
| matrix? | stable | 0 | procedure | 1 | none | none |
| measure-simple-text | stable | 0 | procedure | 2 | none | #:paint |
| memory-statistic-kind | stable | 0 | procedure | 1 | none | none |
| memory-statistic-name | stable | 0 | procedure | 1 | none | none |
| memory-statistic-units | stable | 0 | procedure | 1 | none | none |
| memory-statistic-value | stable | 0 | procedure | 1 | none | none |
| memory-statistic-value-name | stable | 0 | procedure | 1 | none | none |
| memory-statistic? | stable | 0 | procedure | 1 | none | none |
| memory-statistics->jsexpr | stable | 0 | procedure | 1 | none | none |
| memory-statistics-detailed? | stable | 0 | procedure | 1 | none | none |
| memory-statistics-dropped-count | stable | 0 | procedure | 1 | none | none |
| memory-statistics-dump-wrapped? | stable | 0 | procedure | 1 | none | none |
| memory-statistics-entries | stable | 0 | procedure | 1 | none | none |
| memory-statistics-scope | stable | 0 | procedure | 1 | none | none |
| memory-statistics-string-bytes | stable | 0 | procedure | 1 | none | none |
| memory-statistics-truncated? | stable | 0 | procedure | 1 | none | none |
| memory-statistics? | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-height | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-line-count | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-line-height | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-lines | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-text | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout-width | stable | 0 | procedure | 1 | none | none |
| mixed-text-layout? | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-baseline | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-direction | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-origin-x | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-runs | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-source-map | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-source-range | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-text | stable | 0 | procedure | 1 | none | none |
| mixed-text-line-width | stable | 0 | procedure | 1 | none | none |
| mixed-text-line? | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-direction | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-family | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-level | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-origin-x | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-script | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-shaped-run | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-source-map | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-source-range | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-text | stable | 0 | procedure | 1 | none | none |
| mixed-text-run-width | stable | 0 | procedure | 1 | none | none |
| mixed-text-run? | stable | 0 | procedure | 1 | none | none |
| named-transfer-function | stable | 0 | procedure | 1 | none | none |
| named-xyz-d50 | stable | 0 | procedure | 1 | none | none |
| native-package-version | stable | 0 | value | — | — | — |
| output->bytes | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| output->bytes/audit | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| output->port | stable | 0 | procedure | 3 | none | #:cancel-evt, #:close?, #:description, #:encoding-quality, #:id-prefix, #:limit, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| output-audit-event-details | stable | 0 | procedure | 1 | none | none |
| output-audit-event-feature | stable | 0 | procedure | 1 | none | none |
| output-audit-event-operation | stable | 0 | procedure | 1 | none | none |
| output-audit-event-page | stable | 0 | procedure | 1 | none | none |
| output-audit-event-reason | stable | 0 | procedure | 1 | none | none |
| output-audit-event-scope | stable | 0 | procedure | 1 | none | none |
| output-audit-event-status | stable | 0 | procedure | 1 | none | none |
| output-audit-event? | stable | 0 | procedure | 1 | none | none |
| output-audit-report->jsexpr | stable | 0 | procedure | 1 | none | none |
| output-audit-report-backend | stable | 0 | procedure | 1 | none | none |
| output-audit-report-blocking? | stable | 0 | procedure | 1 | none | none |
| output-audit-report-events | stable | 0 | procedure | 1 | none | none |
| output-audit-report-mode | stable | 0 | procedure | 1 | none | none |
| output-audit-report-pages | stable | 0 | procedure | 1 | none | none |
| output-audit-report-vector-only? | stable | 0 | procedure | 1 | none | none |
| output-audit-report? | stable | 0 | procedure | 1 | none | none |
| output-backends | stable | 0 | value | — | — | — |
| output-capability-backend | stable | 0 | procedure | 1 | none | none |
| output-capability-feature | stable | 0 | procedure | 1 | none | none |
| output-capability-for | stable | 0 | procedure | 2 | none | none |
| output-capability-reason | stable | 0 | procedure | 1 | none | none |
| output-capability-status | stable | 0 | procedure | 1 | none | none |
| output-capability? | stable | 0 | procedure | 1 | none | none |
| output-feature-names | stable | 0 | value | — | — | — |
| output-group-report->jsexpr | stable | 0 | procedure | 1 | none | none |
| output-group-report-backend | stable | 0 | procedure | 1 | none | none |
| output-group-report-bounds | stable | 0 | procedure | 1 | none | none |
| output-group-report-children | stable | 0 | procedure | 1 | none | none |
| output-group-report-execution | stable | 0 | procedure | 1 | none | none |
| output-group-report-features | stable | 0 | procedure | 1 | none | none |
| output-group-report-label | stable | 0 | procedure | 1 | none | none |
| output-group-report-padded-bounds | stable | 0 | procedure | 1 | none | none |
| output-group-report-pixel-size | stable | 0 | procedure | 1 | none | none |
| output-group-report-policy | stable | 0 | procedure | 1 | none | none |
| output-group-report-reason | stable | 0 | procedure | 1 | none | none |
| output-group-report-scale | stable | 0 | procedure | 1 | none | none |
| output-group-report-strategy | stable | 0 | procedure | 1 | none | none |
| output-group-report? | stable | 0 | procedure | 1 | none | none |
| output-page->image | stable | 0 | procedure | 1 | none | #:color-space, #:dpi, #:text-mode |
| output-page-background | stable | 0 | procedure | 1 | none | none |
| output-page-clip? | stable | 0 | procedure | 1 | none | none |
| output-page-content-size | stable | 0 | procedure | 1 | none | none |
| output-page-height | stable | 0 | procedure | 1 | none | none |
| output-page-margins | stable | 0 | procedure | 1 | none | none |
| output-page-size-in-points | stable | 0 | procedure | 1 | none | none |
| output-page-unit | stable | 0 | procedure | 1 | none | none |
| output-page-width | stable | 0 | procedure | 1 | none | none |
| output-page? | stable | 0 | procedure | 1 | none | none |
| output-raster-executor? | stable | 0 | procedure | 1 | none | none |
| output-stream->bytes | stable | 0 | procedure | 1 | none | none |
| output-stream-bytes-written | stable | 0 | procedure | 1 | none | none |
| output-stream-detach-input! | stable | 0 | procedure | 1 | none | none |
| output-stream-flush! | stable | 0 | procedure | 1 | none | none |
| output-stream-write-bytes! | stable | 0 | procedure | 2, 3, 4 | none | none |
| output-stream-write-port/buffered | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close? |
| output-write-stream! | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| paint->fill-path | stable | 0 | procedure | 2 | none | #:cull, #:matrix |
| paint-antialias? | stable | 0 | procedure | 1 | none | none |
| paint-blend-mode-or-src-over | stable | 0 | procedure | 1 | none | none |
| paint-blender | stable | 0 | procedure | 1 | none | none |
| paint-cap | stable | 0 | procedure | 1 | none | none |
| paint-color | stable | 0 | procedure | 1 | none | none |
| paint-color-filter | stable | 0 | procedure | 1 | none | none |
| paint-color4f | stable | 0 | procedure | 1 | none | none |
| paint-copy | stable | 0 | procedure | 1 | none | none |
| paint-dither? | stable | 0 | procedure | 1 | none | none |
| paint-image-filter | stable | 0 | procedure | 1 | none | none |
| paint-join | stable | 0 | procedure | 1 | none | none |
| paint-mask-filter | stable | 0 | procedure | 1 | none | none |
| paint-miter-limit | stable | 0 | procedure | 1 | none | none |
| paint-path-effect | stable | 0 | procedure | 1 | none | none |
| paint-reset! | stable | 0 | procedure | 1 | none | none |
| paint-set-antialias! | stable | 0 | procedure | 2 | none | none |
| paint-set-blend-mode! | stable | 0 | procedure | 2 | none | none |
| paint-set-blender! | stable | 0 | procedure | 2 | none | none |
| paint-set-cap! | stable | 0 | procedure | 2 | none | none |
| paint-set-color! | stable | 0 | procedure | 2 | none | none |
| paint-set-color-filter! | stable | 0 | procedure | 2 | none | none |
| paint-set-color4f! | stable | 0 | procedure | 2 | #:color-space | #:color-space |
| paint-set-dither! | stable | 0 | procedure | 2 | none | none |
| paint-set-image-filter! | stable | 0 | procedure | 2 | none | none |
| paint-set-join! | stable | 0 | procedure | 2 | none | none |
| paint-set-mask-filter! | stable | 0 | procedure | 2 | none | none |
| paint-set-miter-limit! | stable | 0 | procedure | 2 | none | none |
| paint-set-path-effect! | stable | 0 | procedure | 2 | none | none |
| paint-set-shader! | stable | 0 | procedure | 2 | none | none |
| paint-set-stroke-width! | stable | 0 | procedure | 2 | none | none |
| paint-set-style! | stable | 0 | procedure | 2 | none | none |
| paint-shader | stable | 0 | procedure | 1 | none | none |
| paint-stroke-width | stable | 0 | procedure | 1 | none | none |
| paint-style | stable | 0 | procedure | 1 | none | none |
| paint? | stable | 0 | procedure | 1 | none | none |
| path->commands | stable | 0 | procedure | 1 | none | none |
| path->region | stable | 0 | procedure | 2 | none | none |
| path->svg-path | stable | 0 | procedure | 1 | none | none |
| path-add-arc! | stable | 0 | procedure | 7 | none | none |
| path-add-circle! | stable | 0 | procedure | 4 | none | #:direction |
| path-add-oval! | stable | 0 | procedure | 5 | none | #:direction |
| path-add-path! | stable | 0 | procedure | 2 | none | #:dx, #:dy, #:mode |
| path-add-polygon! | stable | 0 | procedure | 2 | none | #:closed? |
| path-add-rect! | stable | 0 | procedure | 5 | none | #:direction |
| path-add-rect-start! | stable | 0 | procedure | 6 | none | #:direction |
| path-add-reversed-path! | stable | 0 | procedure | 2 | none | none |
| path-add-rounded-rect! | stable | 0 | procedure | 2, 7 | none | #:direction, #:start-index |
| path-add-transformed! | stable | 0 | procedure | 3 | none | #:mode |
| path-arc-to! | stable | 0 | procedure | 6 | none | #:direction, #:large? |
| path-arc-to-oval! | stable | 0 | procedure | 7 | none | #:force-move? |
| path-as-line | stable | 0 | procedure | 1 | none | none |
| path-as-oval | stable | 0 | procedure | 1 | none | none |
| path-as-rectangle | stable | 0 | procedure | 1 | none | none |
| path-as-rounded-rect | stable | 0 | procedure | 1 | none | none |
| path-as-winding | stable | 0 | procedure | 1 | none | none |
| path-bounds | stable | 0 | procedure | 1 | none | none |
| path-close! | stable | 0 | procedure | 1 | none | none |
| path-combine | stable | 0 | procedure | 1 | none | none |
| path-conic-to! | stable | 0 | procedure | 6 | none | none |
| path-contains? | stable | 0 | procedure | 3 | none | none |
| path-contour-closed? | stable | 0 | procedure | 1 | none | none |
| path-contour-segments | stable | 0 | procedure | 1 | none | none |
| path-contour? | stable | 0 | procedure | 1 | none | none |
| path-contours | stable | 0 | procedure | 1 | none | #:force-closed?, #:mode |
| path-convex? | stable | 0 | procedure | 1 | none | none |
| path-copy | stable | 0 | procedure | 1 | none | none |
| path-cubic-to! | stable | 0 | procedure | 7 | none | none |
| path-difference | stable | 0 | procedure | 2 | none | none |
| path-effect? | stable | 0 | procedure | 1 | none | none |
| path-fill-rule | stable | 0 | procedure | 1 | none | none |
| path-intersect | stable | 0 | procedure | 2 | none | none |
| path-last-point | stable | 0 | procedure | 1 | none | none |
| path-line-to! | stable | 0 | procedure | 3 | none | none |
| path-measure-closed? | stable | 0 | procedure | 1 | none | none |
| path-measure-length | stable | 0 | procedure | 1 | none | none |
| path-measure-matrix | stable | 0 | procedure | 2 | none | #:mode |
| path-measure-next-contour! | stable | 0 | procedure | 1 | none | none |
| path-measure-position+tangent | stable | 0 | procedure | 2 | none | none |
| path-measure-segment | stable | 0 | procedure | 3 | none | none |
| path-measure-set-path! | stable | 0 | procedure | 2 | none | #:force-closed? |
| path-measure? | stable | 0 | procedure | 1 | none | none |
| path-move-to! | stable | 0 | procedure | 3 | none | none |
| path-op | stable | 0 | procedure | 3 | none | none |
| path-point-count | stable | 0 | procedure | 1 | none | none |
| path-point-ref | stable | 0 | procedure | 2 | none | none |
| path-points | stable | 0 | procedure | 1 | none | none |
| path-quad-to! | stable | 0 | procedure | 5 | none | none |
| path-rarc-to! | stable | 0 | procedure | 6 | none | #:direction, #:large? |
| path-rconic-to! | stable | 0 | procedure | 6 | none | none |
| path-rcubic-to! | stable | 0 | procedure | 7 | none | none |
| path-rectangle-bounds | stable | 0 | procedure | 1 | none | none |
| path-rectangle-closed? | stable | 0 | procedure | 1 | none | none |
| path-rectangle-direction | stable | 0 | procedure | 1 | none | none |
| path-rectangle? | stable | 0 | procedure | 1 | none | none |
| path-reset! | stable | 0 | procedure | 1 | none | none |
| path-reverse-difference | stable | 0 | procedure | 2 | none | none |
| path-rewind! | stable | 0 | procedure | 1 | none | none |
| path-rline-to! | stable | 0 | procedure | 3 | none | none |
| path-rmove-to! | stable | 0 | procedure | 3 | none | none |
| path-rquad-to! | stable | 0 | procedure | 5 | none | none |
| path-segment-closing-line? | stable | 0 | procedure | 1 | none | none |
| path-segment-conic-weight | stable | 0 | procedure | 1 | none | none |
| path-segment-kinds | stable | 0 | procedure | 1 | none | none |
| path-segment-points | stable | 0 | procedure | 1 | none | none |
| path-segment-verb | stable | 0 | procedure | 1 | none | none |
| path-segment? | stable | 0 | procedure | 1 | none | none |
| path-segments | stable | 0 | procedure | 1 | none | #:force-closed?, #:mode |
| path-set-fill-rule! | stable | 0 | procedure | 2 | none | none |
| path-simplify | stable | 0 | procedure | 1 | none | none |
| path-tangent-arc-to! | stable | 0 | procedure | 6 | none | none |
| path-tight-bounds | stable | 0 | procedure | 1 | none | none |
| path-transform | stable | 0 | procedure | 2 | none | none |
| path-transform! | stable | 0 | procedure | 2 | none | none |
| path-union | stable | 0 | procedure | 2 | none | none |
| path-verbs | stable | 0 | procedure | 1 | none | none |
| path-xor | stable | 0 | procedure | 2 | none | none |
| pdf-document->bytes | stable | 0 | procedure | 1 | none | none |
| pdf-document-abort! | stable | 0 | procedure | 1 | none | none |
| pdf-document-begin-page! | stable | 0 | procedure | 3 | none | none |
| pdf-document-end-page! | stable | 0 | procedure | 1 | none | none |
| pdf-document-finish! | stable | 0 | procedure | 1 | none | none |
| pdf-document-page-count | stable | 0 | procedure | 1 | none | none |
| pdf-document-state | stable | 0 | procedure | 1 | none | none |
| pdf-document? | stable | 0 | procedure | 1 | none | none |
| picture->bytes | stable | 0 | procedure | 1 | none | none |
| picture->drawable | stable | 0 | procedure | 1 | none | none |
| picture->image | stable | 0 | procedure | 3 | none | #:background |
| picture->port | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close?, #:limit |
| picture-approximate-bytes-used | stable | 0 | procedure | 1 | none | none |
| picture-approximate-op-count | stable | 0 | procedure | 1 | none | #:nested? |
| picture-cull-bounds | stable | 0 | procedure | 1 | none | none |
| picture-from-bytes | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| picture-from-file | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| picture-from-port | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:height, #:length, #:limit, #:seekable?, #:trusted?, #:width |
| picture-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:height, #:limit, #:trusted?, #:width |
| picture-from-stream | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| picture-height | stable | 0 | procedure | 1 | none | none |
| picture-recorder-begin-recording! | stable | 0 | procedure | 5 | none | #:spatial-index |
| picture-recorder-finish-recording! | stable | 0 | procedure | 1 | none | none |
| picture-recorder-recording? | stable | 0 | procedure | 1 | none | none |
| picture-recorder? | stable | 0 | procedure | 1 | none | none |
| picture-unique-id | stable | 0 | procedure | 1 | none | none |
| picture-width | stable | 0 | procedure | 1 | none | none |
| picture-write-stream! | stable | 0 | procedure | 2 | none | none |
| picture? | stable | 0 | procedure | 1 | none | none |
| pixel-formats | stable | 0 | value | — | — | — |
| pixmap->rgba-bytes | stable | 0 | procedure | 1 | none | #:premultiplied? |
| pixmap->storage-bytes | stable | 0 | procedure | 1 | none | none |
| pixmap-alphaf | stable | 0 | procedure | 3 | none | none |
| pixmap-color4f | stable | 0 | procedure | 3 | none | #:color-space |
| pixmap-convert! | stable | 0 | procedure | 2 | none | none |
| pixmap-fill! | stable | 0 | procedure | 2 | none | #:color-space |
| pixmap-fill-color4f! | stable | 0 | procedure | 2 | none | #:color-space |
| pixmap-height | stable | 0 | procedure | 1 | none | none |
| pixmap-image-info | stable | 0 | procedure | 1 | none | none |
| pixmap-opaque? | stable | 0 | procedure | 1 | none | none |
| pixmap-pixel | stable | 0 | procedure | 3 | none | #:color-space |
| pixmap-row-bytes | stable | 0 | procedure | 1 | none | none |
| pixmap-sample | stable | 0 | procedure | 3 | none | none |
| pixmap-scale! | stable | 0 | procedure | 2 | none | #:sampling |
| pixmap-set-color4f! | stable | 0 | procedure | 4 | none | #:color-space |
| pixmap-set-pixel! | stable | 0 | procedure | 4 | none | #:color-space |
| pixmap-set-sample! | stable | 0 | procedure | 4 | none | none |
| pixmap-subset | stable | 0 | procedure | 5 | none | none |
| pixmap-width | stable | 0 | procedure | 1 | none | none |
| pixmap-writable? | stable | 0 | procedure | 1 | none | none |
| pixmap-write-rgba! | stable | 0 | procedure | 2 | none | #:premultiplied?, #:row-bytes |
| pixmap-write-storage! | stable | 0 | procedure | 2 | none | #:row-bytes |
| pixmap? | stable | 0 | procedure | 1 | none | none |
| positioned-glyphs->path | stable | 0 | procedure | 3 | none | #:missing-outline |
| primaries->xyz-d50 | stable | 0 | procedure | 4 | none | none |
| raster-buffer->image | stable | 0 | procedure | 1 | none | none |
| raster-buffer->rgba-bytes | stable | 0 | procedure | 1 | none | #:premultiplied? |
| raster-buffer->storage-bytes | stable | 0 | procedure | 1 | none | none |
| raster-buffer-byte-size | stable | 0 | procedure | 1 | none | none |
| raster-buffer-convert | stable | 0 | procedure | 2 | none | #:row-bytes |
| raster-buffer-copy | stable | 0 | procedure | 1 | none | #:row-bytes |
| raster-buffer-extract-alpha | stable | 0 | procedure | 1 | none | none |
| raster-buffer-height | stable | 0 | procedure | 1 | none | none |
| raster-buffer-image-info | stable | 0 | procedure | 1 | none | none |
| raster-buffer-opaque? | stable | 0 | procedure | 1 | none | none |
| raster-buffer-row-bytes | stable | 0 | procedure | 1 | none | none |
| raster-buffer-width | stable | 0 | procedure | 1 | none | none |
| raster-buffer-write-rgba! | stable | 0 | procedure | 2 | none | #:premultiplied?, #:row-bytes |
| raster-buffer-write-storage! | stable | 0 | procedure | 2 | none | none |
| raster-buffer? | stable | 0 | procedure | 1 | none | none |
| region->path | stable | 0 | procedure | 1 | none | none |
| region-bounds | stable | 0 | procedure | 1 | none | none |
| region-clear! | stable | 0 | procedure | 1 | none | none |
| region-clipped-rectangles | stable | 0 | procedure | 2 | none | none |
| region-complex? | stable | 0 | procedure | 1 | none | none |
| region-contains-point? | stable | 0 | procedure | 3 | none | none |
| region-contains-rect? | stable | 0 | procedure | 2 | none | none |
| region-contains-region? | stable | 0 | procedure | 2 | none | none |
| region-copy | stable | 0 | procedure | 1 | none | none |
| region-difference | stable | 0 | procedure | 2 | none | none |
| region-empty? | stable | 0 | procedure | 1 | none | none |
| region-intersect | stable | 0 | procedure | 2 | none | none |
| region-intersects-rect? | stable | 0 | procedure | 2 | none | none |
| region-intersects? | stable | 0 | procedure | 2 | none | none |
| region-op | stable | 0 | procedure | 3 | none | none |
| region-op-rect | stable | 0 | procedure | 3 | none | none |
| region-quick-contains-rect? | stable | 0 | procedure | 2 | none | none |
| region-quick-reject-rect? | stable | 0 | procedure | 2 | none | none |
| region-quick-reject? | stable | 0 | procedure | 2 | none | none |
| region-rect? | stable | 0 | procedure | 1 | none | none |
| region-rectangles | stable | 0 | procedure | 1 | none | none |
| region-reverse-difference | stable | 0 | procedure | 2 | none | none |
| region-set-rect! | stable | 0 | procedure | 2 | none | none |
| region-spans | stable | 0 | procedure | 4 | none | none |
| region-translate | stable | 0 | procedure | 3 | none | none |
| region-union | stable | 0 | procedure | 2 | none | none |
| region-xor | stable | 0 | procedure | 2 | none | none |
| region? | stable | 0 | procedure | 1 | none | none |
| rgb | stable | 0 | procedure | 3 | none | none |
| rgba | stable | 0 | procedure | 4 | none | none |
| rgba-alpha | stable | 0 | procedure | 1 | none | none |
| rgba-blue | stable | 0 | procedure | 1 | none | none |
| rgba-bytes->image | stable | 0 | procedure | 3 | none | #:color-space, #:premultiplied? |
| rgba-green | stable | 0 | procedure | 1 | none | none |
| rgba-red | stable | 0 | procedure | 1 | none | none |
| rgba? | stable | 0 | procedure | 1 | none | none |
| rounded-rect-bounds | stable | 0 | procedure | 1 | none | none |
| rounded-rect-inset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-normalize | stable | 0 | procedure | 1 | none | none |
| rounded-rect-offset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-outset | stable | 0 | procedure | 3 | none | none |
| rounded-rect-radii | stable | 0 | procedure | 1 | none | none |
| rounded-rect-transform | stable | 0 | procedure | 2 | none | none |
| rounded-rect-type | stable | 0 | procedure | 1 | none | none |
| rounded-rect? | stable | 0 | procedure | 1 | none | none |
| runtime-child-index | stable | 0 | procedure | 1 | none | none |
| runtime-child-kind | stable | 0 | procedure | 1 | none | none |
| runtime-child-name | stable | 0 | procedure | 1 | none | none |
| runtime-child? | stable | 0 | procedure | 1 | none | none |
| runtime-effect->blender | stable | 0 | procedure | 1 | none | #:children, #:uniforms |
| runtime-effect->color-filter | stable | 0 | procedure | 1 | none | #:children, #:uniforms |
| runtime-effect->shader | stable | 0 | procedure | 1 | none | #:children, #:local-matrix, #:uniforms |
| runtime-effect-children | stable | 0 | procedure | 1 | none | none |
| runtime-effect-kind | stable | 0 | procedure | 1 | none | none |
| runtime-effect-source | stable | 0 | procedure | 1 | none | none |
| runtime-effect-uniform-byte-size | stable | 0 | procedure | 1 | none | none |
| runtime-effect-uniform-bytes | stable | 0 | procedure | 2 | none | none |
| runtime-effect-uniforms | stable | 0 | procedure | 1 | none | none |
| runtime-effect? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-array? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-byte-size | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-color? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-count | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-half-precision? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-name | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-offset | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-type | stable | 0 | procedure | 1 | none | none |
| runtime-uniform? | stable | 0 | procedure | 1 | none | none |
| save-image | stable | 0 | procedure | 3 | none | #:color-space, #:exists, #:icc-description, #:icc-profile, #:jpeg-alpha, #:jpeg-downsample, #:png-compression, #:quality, #:webp-lossless? |
| save-output | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:exists, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| save-output/audit | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:exists, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| save-pdf | stable | 0 | procedure | 2 | none | #:exists |
| save-picture | stable | 0 | procedure | 2 | none | #:exists |
| save-png | stable | 0 | procedure | 2 | none | #:color-space, #:compression, #:exists, #:icc-description, #:icc-profile |
| save-svg | stable | 0 | procedure | 2 | none | #:exists |
| scanline-batch->raster-buffer | stable | 0 | procedure | 1 | none | none |
| scanline-batch-bytes | stable | 0 | procedure | 1 | none | none |
| scanline-batch-complete? | stable | 0 | procedure | 1 | none | none |
| scanline-batch-decoded-count | stable | 0 | procedure | 1 | none | none |
| scanline-batch-first-row | stable | 0 | procedure | 1 | none | none |
| scanline-batch-info | stable | 0 | procedure | 1 | none | none |
| scanline-batch-requested-count | stable | 0 | procedure | 1 | none | none |
| scanline-batch-row-bytes | stable | 0 | procedure | 1 | none | none |
| scanline-batch? | stable | 0 | procedure | 1 | none | none |
| shader-with-color-filter | stable | 0 | procedure | 2 | none | none |
| shader-with-local-matrix | stable | 0 | procedure | 2 | none | none |
| shader? | stable | 0 | procedure | 1 | none | none |
| shape-text | stable | 0 | procedure | 2 | none | #:direction, #:features, #:language, #:script |
| shaped-run->path | stable | 0 | procedure | 1 | none | #:missing-outline |
| shaped-run->text-blob | stable | 0 | procedure | 1 | none | none |
| shaped-run->text-blob/on-path | stable | 0 | procedure | 2 | none | #:contour, #:force-closed?, #:normal-offset, #:start-offset |
| shaped-run-advance-x | stable | 0 | procedure | 1 | none | none |
| shaped-run-advance-y | stable | 0 | procedure | 1 | none | none |
| shaped-run-clusters | stable | 0 | procedure | 1 | none | none |
| shaped-run-direction | stable | 0 | procedure | 1 | none | none |
| shaped-run-glyph-count | stable | 0 | procedure | 1 | none | none |
| shaped-run-glyphs | stable | 0 | procedure | 1 | none | none |
| shaped-run-positions | stable | 0 | procedure | 1 | none | none |
| shaped-run-text | stable | 0 | procedure | 1 | none | none |
| shaped-run? | stable | 0 | procedure | 1 | none | none |
| shaper? | stable | 0 | procedure | 1 | none | none |
| simple-text-bounds | stable | 0 | procedure | 2 | none | #:paint |
| simple-text-path | stable | 0 | procedure | 2, 3, 4 | none | #:missing-outline |
| skia-available? | stable | 0 | procedure | 0 | none | none |
| skia-cache-statistics | stable | 0 | procedure | 0 | none | none |
| skia-check! | stable | 0 | procedure | 0 | none | none |
| skia-close! | stable | 0 | procedure | 1 | none | none |
| skia-closed? | stable | 0 | procedure | 1 | none | none |
| skia-font-cache-count-limit | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-count-used | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-limit | stable | 0 | procedure | 0 | none | none |
| skia-font-cache-used | stable | 0 | procedure | 0 | none | none |
| skia-initialize! | stable | 0 | procedure | 0 | none | none |
| skia-input-stream? | stable | 0 | procedure | 1 | none | none |
| skia-memory-statistics | stable | 0 | procedure | 0 | none | #:byte-limit, #:detailed?, #:dump-wrapped?, #:max-entries, #:string-limit |
| skia-native-library-path | stable | 0 | procedure | 0 | none | none |
| skia-native-version | stable | 0 | procedure | 0 | none | none |
| skia-output-stream? | stable | 0 | procedure | 1 | none | none |
| skia-path? | stable | 0 | procedure | 1 | none | none |
| skia-purge-all-caches! | stable | 0 | procedure | 0 | none | none |
| skia-purge-font-cache! | stable | 0 | procedure | 0 | none | none |
| skia-purge-resource-cache! | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-limit | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-single-allocation-limit | stable | 0 | procedure | 0 | none | none |
| skia-resource-cache-used | stable | 0 | procedure | 0 | none | none |
| skia-resource? | stable | 0 | procedure | 1 | none | none |
| skia-set-font-cache-count-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-font-cache-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-resource-cache-limit! | stable | 0 | procedure | 1 | none | none |
| skia-set-resource-cache-single-allocation-limit! | stable | 0 | procedure | 1 | none | none |
| struct:rgba | stable | 0 | value | — | — | — |
| surface->png-bytes | stable | 0 | procedure | 1 | none | #:color-space, #:compression, #:icc-description, #:icc-profile |
| surface->rgba-bytes | stable | 0 | procedure | 1 | none | #:color-space, #:premultiplied? |
| surface-backend | stable | 0 | procedure | 1 | none | none |
| surface-canvas | stable | 0 | procedure | 1 | none | none |
| surface-color-space | stable | 0 | procedure | 1 | none | none |
| surface-height | stable | 0 | procedure | 1 | none | none |
| surface-pixel | stable | 0 | procedure | 3 | none | none |
| surface-properties->jsexpr | stable | 0 | procedure | 1 | none | none |
| surface-properties-always-dither? | stable | 0 | procedure | 1 | none | none |
| surface-properties-device-independent-fonts? | stable | 0 | procedure | 1 | none | none |
| surface-properties-dynamic-msaa? | stable | 0 | procedure | 1 | none | none |
| surface-properties-flags | stable | 0 | procedure | 1 | none | none |
| surface-properties-of | stable | 0 | procedure | 1 | none | none |
| surface-properties-pixel-geometry | stable | 0 | procedure | 1 | none | none |
| surface-properties? | stable | 0 | procedure | 1 | none | none |
| surface-snapshot | stable | 0 | procedure | 1 | none | none |
| surface-width | stable | 0 | procedure | 1 | none | none |
| surface? | stable | 0 | procedure | 1 | none | none |
| svg-destination-id | stable | 0 | procedure | 1 | none | #:id-prefix |
| svg-document->bytes | stable | 0 | procedure | 1 | none | none |
| svg-document->string | stable | 0 | procedure | 1 | none | none |
| svg-document-abort! | stable | 0 | procedure | 1 | none | none |
| svg-document-canvas | stable | 0 | procedure | 1 | none | none |
| svg-document-finish! | stable | 0 | procedure | 1 | none | none |
| svg-document-height | stable | 0 | procedure | 1 | none | none |
| svg-document-state | stable | 0 | procedure | 1 | none | none |
| svg-document-width | stable | 0 | procedure | 1 | none | none |
| svg-document? | stable | 0 | procedure | 1 | none | none |
| svg-path->path | stable | 0 | procedure | 1 | none | #:fill-rule |
| text-blob->path | stable | 0 | procedure | 1 | none | #:missing-outline |
| text-blob-bounds | stable | 0 | procedure | 1 | none | none |
| text-blob-builder-add-horizontal-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text, #:y |
| text-blob-builder-add-positioned-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text |
| text-blob-builder-add-run! | stable | 0 | procedure | 3 | none | #:clusters, #:origin, #:text |
| text-blob-builder-add-shaped-run! | stable | 0 | procedure | 2 | none | #:origin |
| text-blob-builder-add-transformed-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text |
| text-blob-builder-finish! | stable | 0 | procedure | 1 | none | none |
| text-blob-builder-run-count | stable | 0 | procedure | 1 | none | none |
| text-blob-builder? | stable | 0 | procedure | 1 | none | none |
| text-blob-intercepts | stable | 0 | procedure | 3 | none | #:paint |
| text-blob-run-count | stable | 0 | procedure | 1 | none | none |
| text-blob-run-font | stable | 0 | procedure | 2 | none | none |
| text-blob-runs | stable | 0 | procedure | 1 | none | none |
| text-blob-unique-id | stable | 0 | procedure | 1 | none | none |
| text-blob? | stable | 0 | procedure | 1 | none | none |
| text-layout-height | stable | 0 | procedure | 1 | none | none |
| text-layout-line-baseline | stable | 0 | procedure | 1 | none | none |
| text-layout-line-count | stable | 0 | procedure | 1 | none | none |
| text-layout-line-direction | stable | 0 | procedure | 1 | none | none |
| text-layout-line-height | stable | 0 | procedure | 1 | none | none |
| text-layout-line-origin-x | stable | 0 | procedure | 1 | none | none |
| text-layout-line-run | stable | 0 | procedure | 1 | none | none |
| text-layout-line-source-map | stable | 0 | procedure | 1 | none | none |
| text-layout-line-source-range | stable | 0 | procedure | 1 | none | none |
| text-layout-line-text | stable | 0 | procedure | 1 | none | none |
| text-layout-line-width | stable | 0 | procedure | 1 | none | none |
| text-layout-line? | stable | 0 | procedure | 1 | none | none |
| text-layout-lines | stable | 0 | procedure | 1 | none | none |
| text-layout-text | stable | 0 | procedure | 1 | none | none |
| text-layout-width | stable | 0 | procedure | 1 | none | none |
| text-layout? | stable | 0 | procedure | 1 | none | none |
| text-run-info-clusters | stable | 0 | procedure | 1 | none | none |
| text-run-info-glyphs | stable | 0 | procedure | 1 | none | none |
| text-run-info-positioning | stable | 0 | procedure | 1 | none | none |
| text-run-info-positions | stable | 0 | procedure | 1 | none | none |
| text-run-info-transforms | stable | 0 | procedure | 1 | none | none |
| text-run-info-utf8 | stable | 0 | procedure | 1 | none | none |
| text-run-info? | stable | 0 | procedure | 1 | none | none |
| transfer-function-coefficients | stable | 0 | procedure | 1 | none | none |
| transfer-function-evaluate | stable | 0 | procedure | 2 | none | none |
| transfer-function-invert | stable | 0 | procedure | 1 | none | none |
| transfer-function? | stable | 0 | procedure | 1 | none | none |
| typeface->font-bytes | stable | 0 | procedure | 1 | none | none |
| typeface-family-name | stable | 0 | procedure | 1 | none | none |
| typeface-fixed-pitch? | stable | 0 | procedure | 1 | none | none |
| typeface-from-bytes | stable | 0 | procedure | 1 | none | #:index |
| typeface-from-family | stable | 0 | procedure | 1 | none | #:slant, #:weight, #:width |
| typeface-from-file | stable | 0 | procedure | 1 | none | #:index |
| typeface-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:index, #:limit |
| typeface-from-stream | stable | 0 | procedure | 1 | none | #:index |
| typeface-glyph-count | stable | 0 | procedure | 1 | none | none |
| typeface-kerning-pair-adjustments | stable | 0 | procedure | 2 | none | none |
| typeface-postscript-name | stable | 0 | procedure | 1 | none | none |
| typeface-slant | stable | 0 | procedure | 1 | none | none |
| typeface-style | stable | 0 | procedure | 1 | none | none |
| typeface-table-bytes | stable | 0 | procedure | 2 | none | #:end, #:start |
| typeface-table-size | stable | 0 | procedure | 2 | none | none |
| typeface-table-tags | stable | 0 | procedure | 1 | none | none |
| typeface-units-per-em | stable | 0 | procedure | 1 | none | none |
| typeface-weight | stable | 0 | procedure | 1 | none | none |
| typeface-width | stable | 0 | procedure | 1 | none | none |
| typeface? | stable | 0 | procedure | 1 | none | none |
| unit->points | stable | 0 | procedure | 1, 2 | none | none |
| vector->matrix | stable | 0 | procedure | 1 | none | none |
| vector->matrix3 | stable | 0 | procedure | 1 | none | none |
| vector->matrix4 | stable | 0 | procedure | 1 | none | none |
| vertices-colors | stable | 0 | procedure | 1 | none | none |
| vertices-count | stable | 0 | procedure | 1 | none | none |
| vertices-indices | stable | 0 | procedure | 1 | none | none |
| vertices-mode | stable | 0 | procedure | 1 | none | none |
| vertices-positions | stable | 0 | procedure | 1 | none | none |
| vertices-texture-coordinates | stable | 0 | procedure | 1 | none | none |
| vertices? | stable | 0 | procedure | 1 | none | none |
| with-canvas-layer | stable | 0 | syntax | — | — | — |
| with-canvas-matrix | stable | 0 | syntax | — | — | — |
| with-canvas-state | stable | 0 | syntax | — | — | — |
| with-output-label | stable | 0 | syntax | — | — | — |
| with-pdf-page | stable | 0 | syntax | — | — | — |
| with-skia | stable | 0 | syntax | — | — | — |
| xyz-d50-concat | stable | 0 | procedure | 2 | none | none |
| xyz-d50-invert | stable | 0 | procedure | 1 | none | none |
### matrix.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-matrix | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6 | none | none |
| matrix->vector | stable | 0 | procedure | 1 | none | none |
| matrix-compose | stable | 0 | procedure | 0+ | none | none |
| matrix-identity | stable | 0 | value | — | — | — |
| matrix-invert | stable | 0 | procedure | 1 | none | none |
| matrix-map-point | stable | 0 | procedure | 3 | none | none |
| matrix-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix-map-vector | stable | 0 | procedure | 3 | none | none |
| matrix-rotate-degrees | stable | 0 | procedure | 1 | none | none |
| matrix-rotate-radians | stable | 0 | procedure | 1 | none | none |
| matrix-scale | stable | 0 | procedure | 1, 2 | none | none |
| matrix-skew | stable | 0 | procedure | 2 | none | none |
| matrix-translate | stable | 0 | procedure | 2 | none | none |
| matrix-x0 | stable | 0 | procedure | 1 | none | none |
| matrix-xx | stable | 0 | procedure | 1 | none | none |
| matrix-xy | stable | 0 | procedure | 1 | none | none |
| matrix-y0 | stable | 0 | procedure | 1 | none | none |
| matrix-yx | stable | 0 | procedure | 1 | none | none |
| matrix-yy | stable | 0 | procedure | 1 | none | none |
| matrix? | stable | 0 | procedure | 1 | none | none |
| vector->matrix | stable | 0 | procedure | 1 | none | none |
### native-capabilities.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| native-abi-catalog | stable | 0 | procedure | 0 | none | none |
| native-abi-profiles | stable | 0 | procedure | 0 | none | none |
| native-package-version | stable | 0 | value | — | — | — |
| skia-native-capabilities | stable | 0 | procedure | 0 | none | none |
| skia-native-symbol-inventory | stable | 0 | procedure | 1 | none | none |
### output-audit.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| analyze-output-page | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| call-with-output-label | stable | 0 | procedure | 2 | none | none |
| current-output-audit-event-limit | stable | 0 | parameter | 0, 1 | none | none |
| exn:fail:output-audit-event | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-audit? | stable | 0 | procedure | 1 | none | none |
| output->bytes/audit | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| output-audit-event-details | stable | 0 | procedure | 1 | none | none |
| output-audit-event-feature | stable | 0 | procedure | 1 | none | none |
| output-audit-event-operation | stable | 0 | procedure | 1 | none | none |
| output-audit-event-page | stable | 0 | procedure | 1 | none | none |
| output-audit-event-reason | stable | 0 | procedure | 1 | none | none |
| output-audit-event-scope | stable | 0 | procedure | 1 | none | none |
| output-audit-event-status | stable | 0 | procedure | 1 | none | none |
| output-audit-event? | stable | 0 | procedure | 1 | none | none |
| output-audit-report->jsexpr | stable | 0 | procedure | 1 | none | none |
| output-audit-report-backend | stable | 0 | procedure | 1 | none | none |
| output-audit-report-blocking? | stable | 0 | procedure | 1 | none | none |
| output-audit-report-events | stable | 0 | procedure | 1 | none | none |
| output-audit-report-mode | stable | 0 | procedure | 1 | none | none |
| output-audit-report-pages | stable | 0 | procedure | 1 | none | none |
| output-audit-report-vector-only? | stable | 0 | procedure | 1 | none | none |
| output-audit-report? | stable | 0 | procedure | 1 | none | none |
| output-backends | stable | 0 | value | — | — | — |
| output-capability-backend | stable | 0 | procedure | 1 | none | none |
| output-capability-feature | stable | 0 | procedure | 1 | none | none |
| output-capability-for | stable | 0 | procedure | 2 | none | none |
| output-capability-reason | stable | 0 | procedure | 1 | none | none |
| output-capability-status | stable | 0 | procedure | 1 | none | none |
| output-capability? | stable | 0 | procedure | 1 | none | none |
| output-feature-names | stable | 0 | value | — | — | — |
| save-output/audit | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:exists, #:id-prefix, #:pdfa?, #:policy, #:raster-dpi, #:text-mode, #:title |
| with-output-label | stable | 0 | syntax | — | — | — |
### output-groups.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| draw-output-group! | stable | 0 | procedure | 6 | none | #:color-space, #:label, #:padding, #:policy, #:raster-executor, #:scale |
| exn:fail:output-group-report | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-group? | stable | 0 | procedure | 1 | none | none |
| output-group-report->jsexpr | stable | 0 | procedure | 1 | none | none |
| output-group-report-backend | stable | 0 | procedure | 1 | none | none |
| output-group-report-bounds | stable | 0 | procedure | 1 | none | none |
| output-group-report-children | stable | 0 | procedure | 1 | none | none |
| output-group-report-execution | stable | 0 | procedure | 1 | none | none |
| output-group-report-features | stable | 0 | procedure | 1 | none | none |
| output-group-report-label | stable | 0 | procedure | 1 | none | none |
| output-group-report-padded-bounds | stable | 0 | procedure | 1 | none | none |
| output-group-report-pixel-size | stable | 0 | procedure | 1 | none | none |
| output-group-report-policy | stable | 0 | procedure | 1 | none | none |
| output-group-report-reason | stable | 0 | procedure | 1 | none | none |
| output-group-report-scale | stable | 0 | procedure | 1 | none | none |
| output-group-report-strategy | stable | 0 | procedure | 1 | none | none |
| output-group-report? | stable | 0 | procedure | 1 | none | none |
| output-raster-executor? | stable | 0 | procedure | 1 | none | none |
### output-policy.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| exn:fail:output-audit-event | stable | 0 | procedure | 1 | none | none |
| exn:fail:output-audit? | stable | 0 | procedure | 1 | none | none |
| output-audit-event-details | stable | 0 | procedure | 1 | none | none |
| output-audit-event-feature | stable | 0 | procedure | 1 | none | none |
| output-audit-event-operation | stable | 0 | procedure | 1 | none | none |
| output-audit-event-page | stable | 0 | procedure | 1 | none | none |
| output-audit-event-reason | stable | 0 | procedure | 1 | none | none |
| output-audit-event-scope | stable | 0 | procedure | 1 | none | none |
| output-audit-event-status | stable | 0 | procedure | 1 | none | none |
| output-audit-event? | stable | 0 | procedure | 1 | none | none |
| output-audit-report->jsexpr | stable | 0 | procedure | 1 | none | none |
| output-audit-report-backend | stable | 0 | procedure | 1 | none | none |
| output-audit-report-blocking? | stable | 0 | procedure | 1 | none | none |
| output-audit-report-events | stable | 0 | procedure | 1 | none | none |
| output-audit-report-mode | stable | 0 | procedure | 1 | none | none |
| output-audit-report-pages | stable | 0 | procedure | 1 | none | none |
| output-audit-report-vector-only? | stable | 0 | procedure | 1 | none | none |
| output-audit-report? | stable | 0 | procedure | 1 | none | none |
| output-backends | stable | 0 | value | — | — | — |
| output-capability-backend | stable | 0 | procedure | 1 | none | none |
| output-capability-feature | stable | 0 | procedure | 1 | none | none |
| output-capability-for | stable | 0 | procedure | 2 | none | none |
| output-capability-reason | stable | 0 | procedure | 1 | none | none |
| output-capability-status | stable | 0 | procedure | 1 | none | none |
| output-capability? | stable | 0 | procedure | 1 | none | none |
| output-feature-names | stable | 0 | value | — | — | — |
### output.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| draw-output-page! | stable | 0 | procedure | 2 | none | #:raster-dpi, #:text-mode |
| make-output-page | stable | 0 | procedure | 3 | none | #:background, #:clip?, #:margins, #:unit |
| output->bytes | stable | 0 | procedure | 2 | none | #:description, #:encoding-quality, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| output-page->image | stable | 0 | procedure | 1 | none | #:color-space, #:dpi, #:text-mode |
| output-page-background | stable | 0 | procedure | 1 | none | none |
| output-page-clip? | stable | 0 | procedure | 1 | none | none |
| output-page-content-size | stable | 0 | procedure | 1 | none | none |
| output-page-height | stable | 0 | procedure | 1 | none | none |
| output-page-margins | stable | 0 | procedure | 1 | none | none |
| output-page-size-in-points | stable | 0 | procedure | 1 | none | none |
| output-page-unit | stable | 0 | procedure | 1 | none | none |
| output-page-width | stable | 0 | procedure | 1 | none | none |
| output-page? | stable | 0 | procedure | 1 | none | none |
| save-output | stable | 0 | procedure | 3 | none | #:description, #:encoding-quality, #:exists, #:id-prefix, #:pdfa?, #:raster-dpi, #:text-mode, #:title |
| unit->points | stable | 0 | procedure | 1, 2 | none | none |
### pict.rkt

Experimental opt-in CPU snapshot bridge to ordinary Racket pict values; backing-scale, sRGB, byte-limit, and explicit GPU-transfer boundaries remain mandatory.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| image->pict | experimental | 0 | procedure | 1 | none | #:backing-scale |
| picture->pict | experimental | 0 | procedure | 1 | none | #:bounds, #:raster-scale |
| surface->pict | experimental | 0 | procedure | 1 | none | #:backing-scale |
### pictures.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-picture-shader | stable | 0 | procedure | 1 | none | #:local-matrix, #:sampling, #:tile-rect, #:tile-x, #:tile-y |
| picture->bytes | stable | 0 | procedure | 1 | none | none |
| picture-approximate-bytes-used | stable | 0 | procedure | 1 | none | none |
| picture-approximate-op-count | stable | 0 | procedure | 1 | none | #:nested? |
| picture-cull-bounds | stable | 0 | procedure | 1 | none | none |
| picture-from-bytes | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| picture-from-file | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| picture-unique-id | stable | 0 | procedure | 1 | none | none |
| save-picture | stable | 0 | procedure | 2 | none | #:exists |
### portable-drawing.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| draw-atlas/portable! | stable | 0 | procedure | 4 | none | #:alpha, #:sampling |
| draw-image-lattice/portable! | stable | 0 | procedure | 7 | none | #:alpha, #:sampling |
| draw-image-nine/portable! | stable | 0 | procedure | 7 | none | #:alpha, #:sampling |
| draw-markers! | stable | 0 | procedure | 4 | none | #:shape |
| image-grid-cell-color | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-column | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-destination | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-kind | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-row | stable | 0 | procedure | 1 | none | none |
| image-grid-cell-source | stable | 0 | procedure | 1 | none | none |
| image-grid-cell? | stable | 0 | procedure | 1 | none | none |
| image-grid-plan->jsexpr | stable | 0 | procedure | 1 | none | none |
| image-lattice-plan | stable | 0 | procedure | 7 | none | none |
| image-nine-plan | stable | 0 | procedure | 7 | none | none |
### projective-matrix.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-matrix3 | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | none | none |
| make-matrix4 | stable | 0 | procedure | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 | none | none |
| matrix->matrix3 | stable | 0 | procedure | 1 | none | none |
| matrix->matrix4 | stable | 0 | procedure | 1 | none | none |
| matrix3->matrix | stable | 0 | procedure | 1 | none | none |
| matrix3->matrix4 | stable | 0 | procedure | 1 | none | none |
| matrix3->vector | stable | 0 | procedure | 1 | none | none |
| matrix3-affine? | stable | 0 | procedure | 1 | none | none |
| matrix3-compose | stable | 0 | procedure | 0+ | none | none |
| matrix3-identity | stable | 0 | value | — | — | — |
| matrix3-invert | stable | 0 | procedure | 1 | none | none |
| matrix3-map-homogeneous | stable | 0 | procedure | 3, 4 | none | none |
| matrix3-map-point | stable | 0 | procedure | 3 | none | none |
| matrix3-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix3-perspective | stable | 0 | procedure | 2 | none | none |
| matrix3-ref | stable | 0 | procedure | 3 | none | none |
| matrix3-transpose | stable | 0 | procedure | 1 | none | none |
| matrix3? | stable | 0 | procedure | 1 | none | none |
| matrix4->matrix | stable | 0 | procedure | 1 | none | none |
| matrix4->matrix3 | stable | 0 | procedure | 1 | none | none |
| matrix4->vector | stable | 0 | procedure | 1 | none | none |
| matrix4-affine-2d? | stable | 0 | procedure | 1 | none | none |
| matrix4-compose | stable | 0 | procedure | 0+ | none | none |
| matrix4-identity | stable | 0 | value | — | — | — |
| matrix4-invert | stable | 0 | procedure | 1 | none | none |
| matrix4-map-homogeneous | stable | 0 | procedure | 3, 4, 5 | none | none |
| matrix4-map-point | stable | 0 | procedure | 3, 4 | none | none |
| matrix4-map-rect | stable | 0 | procedure | 5 | none | none |
| matrix4-perspective | stable | 0 | procedure | 1 | none | none |
| matrix4-project-xy | stable | 0 | procedure | 1 | none | none |
| matrix4-ref | stable | 0 | procedure | 3 | none | none |
| matrix4-rotate-x-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-rotate-y-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-rotate-z-degrees | stable | 0 | procedure | 1 | none | none |
| matrix4-scale | stable | 0 | procedure | 1, 2, 3 | none | none |
| matrix4-translate | stable | 0 | procedure | 2, 3 | none | none |
| matrix4-transpose | stable | 0 | procedure | 1 | none | none |
| matrix4? | stable | 0 | procedure | 1 | none | none |
| vector->matrix3 | stable | 0 | procedure | 1 | none | none |
| vector->matrix4 | stable | 0 | procedure | 1 | none | none |
### racket-draw.rkt

Stable opt-in copied Racket Draw boundary. Bitmap density/mask policies and path representability limits remain explicit; shared bitmap exports retain their established stable classification.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| bitmap->image | stable | 0 | procedure | 1 | none | #:mask, #:resolution |
| color%->rgba | stable | 0 | procedure | 1 | none | none |
| dc-path->skia-path | stable | 0 | procedure | 1 | none | #:fill-style |
| image->bitmap | stable | 0 | procedure | 1 | none | none |
| rgba->color% | stable | 0 | procedure | 1 | none | none |
| skia-path->dc-path | stable | 0 | procedure | 1 | none | #:conic-subdivisions |
| surface->bitmap | stable | 0 | procedure | 1 | none | none |
### raster-buffers.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-raster-buffer-canvas | stable | 0 | procedure | 2 | none | #:surface-properties |
| call-with-raster-buffer-pixmap | stable | 0 | procedure | 2 | none | #:writable? |
| color-space->descriptor | stable | 0 | procedure | 1 | none | none |
| descriptor->color-space | stable | 0 | procedure | 1 | none | none |
| image->image-info | stable | 0 | procedure | 1 | none | none |
| make-raster-buffer | stable | 0 | procedure | 2 | none | #:color-space, #:row-bytes |
| make-raster-buffer-from-info | stable | 0 | procedure | 1 | none | #:row-bytes |
| make-surface-from-info | stable | 0 | procedure | 1 | none | #:background, #:row-bytes, #:surface-properties |
| pixmap->rgba-bytes | stable | 0 | procedure | 1 | none | #:premultiplied? |
| pixmap->storage-bytes | stable | 0 | procedure | 1 | none | none |
| pixmap-alphaf | stable | 0 | procedure | 3 | none | none |
| pixmap-color4f | stable | 0 | procedure | 3 | none | #:color-space |
| pixmap-convert! | stable | 0 | procedure | 2 | none | none |
| pixmap-fill! | stable | 0 | procedure | 2 | none | #:color-space |
| pixmap-fill-color4f! | stable | 0 | procedure | 2 | none | #:color-space |
| pixmap-height | stable | 0 | procedure | 1 | none | none |
| pixmap-image-info | stable | 0 | procedure | 1 | none | none |
| pixmap-opaque? | stable | 0 | procedure | 1 | none | none |
| pixmap-pixel | stable | 0 | procedure | 3 | none | #:color-space |
| pixmap-row-bytes | stable | 0 | procedure | 1 | none | none |
| pixmap-sample | stable | 0 | procedure | 3 | none | none |
| pixmap-scale! | stable | 0 | procedure | 2 | none | #:sampling |
| pixmap-set-color4f! | stable | 0 | procedure | 4 | none | #:color-space |
| pixmap-set-pixel! | stable | 0 | procedure | 4 | none | #:color-space |
| pixmap-set-sample! | stable | 0 | procedure | 4 | none | none |
| pixmap-subset | stable | 0 | procedure | 5 | none | none |
| pixmap-width | stable | 0 | procedure | 1 | none | none |
| pixmap-writable? | stable | 0 | procedure | 1 | none | none |
| pixmap-write-rgba! | stable | 0 | procedure | 2 | none | #:premultiplied?, #:row-bytes |
| pixmap-write-storage! | stable | 0 | procedure | 2 | none | #:row-bytes |
| pixmap? | stable | 0 | procedure | 1 | none | none |
| raster-buffer->image | stable | 0 | procedure | 1 | none | none |
| raster-buffer->rgba-bytes | stable | 0 | procedure | 1 | none | #:premultiplied? |
| raster-buffer->storage-bytes | stable | 0 | procedure | 1 | none | none |
| raster-buffer-byte-size | stable | 0 | procedure | 1 | none | none |
| raster-buffer-convert | stable | 0 | procedure | 2 | none | #:row-bytes |
| raster-buffer-copy | stable | 0 | procedure | 1 | none | #:row-bytes |
| raster-buffer-extract-alpha | stable | 0 | procedure | 1 | none | none |
| raster-buffer-height | stable | 0 | procedure | 1 | none | none |
| raster-buffer-image-info | stable | 0 | procedure | 1 | none | none |
| raster-buffer-opaque? | stable | 0 | procedure | 1 | none | none |
| raster-buffer-row-bytes | stable | 0 | procedure | 1 | none | none |
| raster-buffer-width | stable | 0 | procedure | 1 | none | none |
| raster-buffer-write-rgba! | stable | 0 | procedure | 2 | none | #:premultiplied?, #:row-bytes |
| raster-buffer-write-storage! | stable | 0 | procedure | 2 | none | none |
| raster-buffer? | stable | 0 | procedure | 1 | none | none |
### runtime-effects.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| blender? | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-diagnostics | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-kind | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl-source | stable | 0 | procedure | 1 | none | none |
| exn:fail:skia-sksl? | stable | 0 | procedure | 1 | none | none |
| make-blend-mode-blender | stable | 0 | procedure | 1 | none | none |
| make-runtime-effect | stable | 0 | procedure | 1 | none | #:kind |
| paint-blender | stable | 0 | procedure | 1 | none | none |
| paint-set-blender! | stable | 0 | procedure | 2 | none | none |
| runtime-child-index | stable | 0 | procedure | 1 | none | none |
| runtime-child-kind | stable | 0 | procedure | 1 | none | none |
| runtime-child-name | stable | 0 | procedure | 1 | none | none |
| runtime-child? | stable | 0 | procedure | 1 | none | none |
| runtime-effect->blender | stable | 0 | procedure | 1 | none | #:children, #:uniforms |
| runtime-effect->color-filter | stable | 0 | procedure | 1 | none | #:children, #:uniforms |
| runtime-effect->shader | stable | 0 | procedure | 1 | none | #:children, #:local-matrix, #:uniforms |
| runtime-effect-children | stable | 0 | procedure | 1 | none | none |
| runtime-effect-kind | stable | 0 | procedure | 1 | none | none |
| runtime-effect-source | stable | 0 | procedure | 1 | none | none |
| runtime-effect-uniform-byte-size | stable | 0 | procedure | 1 | none | none |
| runtime-effect-uniform-bytes | stable | 0 | procedure | 2 | none | none |
| runtime-effect-uniforms | stable | 0 | procedure | 1 | none | none |
| runtime-effect? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-array? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-byte-size | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-color? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-count | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-half-precision? | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-name | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-offset | stable | 0 | procedure | 1 | none | none |
| runtime-uniform-type | stable | 0 | procedure | 1 | none | none |
| runtime-uniform? | stable | 0 | procedure | 1 | none | none |
### specialized-canvases.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-nodraw-canvas | stable | 0 | procedure | 3 | none | none |
| call-with-nway-canvas | stable | 0 | procedure | 2 | none | none |
| call-with-overdraw-canvas | stable | 0 | procedure | 2 | none | none |
### stream-inputs.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| codec-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| codec-from-stream | stable | 0 | procedure | 1 | none | none |
| image-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| picture-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:height, #:limit, #:trusted?, #:width |
| picture-from-stream | stable | 0 | procedure | 1 | none | #:height, #:trusted?, #:width |
| typeface-from-port/buffered | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:index, #:limit |
| typeface-from-stream | stable | 0 | procedure | 1 | none | #:index |
### streams.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| buffered-port->input-stream | stable | 0 | procedure | 1 | none | #:cancel-evt, #:close?, #:limit |
| input-stream->bytes | stable | 0 | procedure | 1 | none | none |
| input-stream-at-end? | stable | 0 | procedure | 1 | none | none |
| input-stream-duplicate | stable | 0 | procedure | 1 | none | none |
| input-stream-fork | stable | 0 | procedure | 1 | none | none |
| input-stream-length | stable | 0 | procedure | 1 | none | none |
| input-stream-move! | stable | 0 | procedure | 2 | none | none |
| input-stream-peek-bytes | stable | 0 | procedure | 2 | none | none |
| input-stream-position | stable | 0 | procedure | 1 | none | none |
| input-stream-read-bytes | stable | 0 | procedure | 2 | none | none |
| input-stream-rewind! | stable | 0 | procedure | 1 | none | none |
| input-stream-seek! | stable | 0 | procedure | 2 | none | none |
| input-stream-skip! | stable | 0 | procedure | 2 | none | none |
| make-file-input-stream | stable | 0 | procedure | 1 | none | #:limit |
| make-memory-input-stream | stable | 0 | procedure | 1 | none | #:limit |
| make-memory-output-stream | stable | 0 | procedure | 0 | none | #:limit |
| output-stream->bytes | stable | 0 | procedure | 1 | none | none |
| output-stream-bytes-written | stable | 0 | procedure | 1 | none | none |
| output-stream-detach-input! | stable | 0 | procedure | 1 | none | none |
| output-stream-write-bytes! | stable | 0 | procedure | 2, 3, 4 | none | none |
| output-stream-write-port/buffered | stable | 0 | procedure | 2 | none | #:cancel-evt, #:close? |
| skia-input-stream? | stable | 0 | procedure | 1 | none | none |
| skia-output-stream? | stable | 0 | procedure | 1 | none | none |
### surface-properties.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-surface-properties | stable | 0 | procedure | 0 | none | #:always-dither?, #:device-independent-fonts?, #:dynamic-msaa?, #:pixel-geometry |
| surface-properties->jsexpr | stable | 0 | procedure | 1 | none | none |
| surface-properties-always-dither? | stable | 0 | procedure | 1 | none | none |
| surface-properties-device-independent-fonts? | stable | 0 | procedure | 1 | none | none |
| surface-properties-dynamic-msaa? | stable | 0 | procedure | 1 | none | none |
| surface-properties-flags | stable | 0 | procedure | 1 | none | none |
| surface-properties-pixel-geometry | stable | 0 | procedure | 1 | none | none |
| surface-properties? | stable | 0 | procedure | 1 | none | none |
### text-blobs.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| draw-shaped-run/on-path! | stable | 0 | procedure | 4 | none | #:contour, #:force-closed?, #:normal-offset, #:start-offset |
| make-text-blob-builder | stable | 0 | procedure | 0 | none | none |
| positioned-glyphs->path | stable | 0 | procedure | 3 | none | #:missing-outline |
| shaped-run->text-blob/on-path | stable | 0 | procedure | 2 | none | #:contour, #:force-closed?, #:normal-offset, #:start-offset |
| text-blob-builder-add-horizontal-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text, #:y |
| text-blob-builder-add-positioned-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text |
| text-blob-builder-add-run! | stable | 0 | procedure | 3 | none | #:clusters, #:origin, #:text |
| text-blob-builder-add-shaped-run! | stable | 0 | procedure | 2 | none | #:origin |
| text-blob-builder-add-transformed-run! | stable | 0 | procedure | 4 | none | #:clusters, #:text |
| text-blob-builder-finish! | stable | 0 | procedure | 1 | none | none |
| text-blob-builder-run-count | stable | 0 | procedure | 1 | none | none |
| text-blob-builder? | stable | 0 | procedure | 1 | none | none |
| text-blob-intercepts | stable | 0 | procedure | 3 | none | #:paint |
| text-blob-run-count | stable | 0 | procedure | 1 | none | none |
| text-blob-run-font | stable | 0 | procedure | 2 | none | none |
| text-blob-runs | stable | 0 | procedure | 1 | none | none |
| text-run-info-clusters | stable | 0 | procedure | 1 | none | none |
| text-run-info-glyphs | stable | 0 | procedure | 1 | none | none |
| text-run-info-positioning | stable | 0 | procedure | 1 | none | none |
| text-run-info-positions | stable | 0 | procedure | 1 | none | none |
| text-run-info-transforms | stable | 0 | procedure | 1 | none | none |
| text-run-info-utf8 | stable | 0 | procedure | 1 | none | none |
| text-run-info? | stable | 0 | procedure | 1 | none | none |
### typefaces.rkt

Stable export/call-boundary target for the 0.78 API. Feature-specific ownership, failure and backend limits still apply.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| font-manager-style-set | stable | 0 | procedure | 2 | none | none |
| font-manager-style-set-ref | stable | 0 | procedure | 2 | none | none |
| font-manager-typeface-from-bytes | stable | 0 | procedure | 2 | none | #:index |
| font-style-entry-index | stable | 0 | procedure | 1 | none | none |
| font-style-entry-name | stable | 0 | procedure | 1 | none | none |
| font-style-entry-style | stable | 0 | procedure | 1 | none | none |
| font-style-entry? | stable | 0 | procedure | 1 | none | none |
| font-style-set-count | stable | 0 | procedure | 1 | none | none |
| font-style-set-match | stable | 0 | procedure | 1, 2 | none | none |
| font-style-set-ref | stable | 0 | procedure | 2 | none | none |
| font-style-set-styles | stable | 0 | procedure | 1 | none | none |
| font-style-set-typeface | stable | 0 | procedure | 2 | none | none |
| font-style-set? | stable | 0 | procedure | 1 | none | none |
| font-style-slant | stable | 0 | procedure | 1 | none | none |
| font-style-weight | stable | 0 | procedure | 1 | none | none |
| font-style-width | stable | 0 | procedure | 1 | none | none |
| font-style? | stable | 0 | procedure | 1 | none | none |
| font-table-tag | stable | 0 | procedure | 1 | none | none |
| font-table-tag->bytes | stable | 0 | procedure | 1 | none | none |
| make-empty-font-style-set | stable | 0 | procedure | 0 | none | none |
| make-font-style | stable | 0 | procedure | 0 | none | #:slant, #:weight, #:width |
| typeface->font-bytes | stable | 0 | procedure | 1 | none | none |
| typeface-fixed-pitch? | stable | 0 | procedure | 1 | none | none |
| typeface-from-bytes | stable | 0 | procedure | 1 | none | #:index |
| typeface-glyph-count | stable | 0 | procedure | 1 | none | none |
| typeface-kerning-pair-adjustments | stable | 0 | procedure | 2 | none | none |
| typeface-postscript-name | stable | 0 | procedure | 1 | none | none |
| typeface-style | stable | 0 | procedure | 1 | none | none |
| typeface-table-bytes | stable | 0 | procedure | 2 | none | #:end, #:start |
| typeface-table-size | stable | 0 | procedure | 2 | none | none |
| typeface-table-tags | stable | 0 | procedure | 1 | none | none |
| typeface-units-per-em | stable | 0 | procedure | 1 | none | none |
### unsafe/gpu-d3d12.rkt

Unsafe external-resource entry point: caller-supplied native object validity and lifetime remain caller obligations.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-d3d12-device | experimental | 0 | procedure | 2 | none | none |
| make-d3d12-external-texture | experimental | 0 | procedure | 2 | #:incoming-state, #:outgoing-state, #:producer-fence, #:producer-value | #:color-space, #:incoming-state, #:outgoing-state, #:premultiplied?, #:producer-fence, #:producer-value, #:timeout-ms |
### unsafe/gpu-metal.rkt

Unsafe external-resource entry point: caller-supplied native object validity and lifetime remain caller obligations.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| call-with-gpu-metal-device | experimental | 0 | procedure | 2 | none | none |
| make-metal-external-texture | experimental | 0 | procedure | 2 | #:producer-command-buffer | #:color-space, #:premultiplied?, #:producer-command-buffer, #:timeout-ms |

## Gui exports

### canvas.rkt

Experimental GUI integration: owner/eventspace and callback-scoped lifetimes remain mandatory; import requires a graphical session.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| skia-canvas% | experimental | 0 | class | — | — | — |
| skia-canvas? | experimental | 0 | procedure | 1 | none | none |
### gpu-canvas.rkt

Experimental GUI integration: owner/eventspace and callback-scoped lifetimes remain mandatory; import requires a graphical session.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| skia-canvas-on-gpu% | experimental | 0 | class | — | — | — |
| skia-canvas-on-gpu? | experimental | 0 | procedure | 1 | none | none |
| skia-window-on-gpu% | experimental | 0 | class | — | — | — |
### gpu-gui.rkt

Experimental GUI integration: owner/eventspace and callback-scoped lifetimes remain mandatory; import requires a graphical session.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| gpu-canvas% | experimental | 0 | class | — | — | — |
| gpu-window% | experimental | 0 | class | — | — | — |
### gpu-racket-gl.rkt

Experimental GUI integration: owner/eventspace and callback-scoped lifetimes remain mandatory; import requires a graphical session.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-racket-gl-provider | experimental | 0 | procedure | 1 | none | none |
### render-canvas.rkt

Experimental GUI integration: owner/eventspace and callback-scoped lifetimes remain mandatory; import requires a graphical session.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| make-skia-render-canvas | experimental | 0 | procedure | 1 | none | #:adapter, #:adapter-index, #:backend, #:background, #:min-height, #:min-width, #:on-error, #:paint-callback, #:renderer, #:smoothing, #:style, #:sync-interval |
| skia-render-canvas<%> | experimental | 0 | interface | — | — | — |
| skia-render-canvas? | experimental | 0 | procedure | 1 | none | none |
| skia-render-window% | experimental | 0 | class | — | — | — |

## Native exports

### unsafe/gpu.rkt

Direct GPU FFI. Callers own the context and must check backend availability before use.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| GR-SURFACE-ORIGIN-BOTTOM-LEFT | experimental | 0 | value | — | — | — |
| GR-SURFACE-ORIGIN-TOP-LEFT | experimental | 0 | value | — | — | — |
| _gr-d3d-backend-context | experimental | 0 | value | — | — | — |
| _gr-d3d-texture-info | experimental | 0 | value | — | — | — |
| _gr-gl-framebuffer-info | experimental | 0 | value | — | — | — |
| gr-gl-framebuffer-info-format | experimental | 0 | procedure | 1 | none | none |
| gr-gl-framebuffer-info-id | experimental | 0 | procedure | 1 | none | none |
| gr-gl-framebuffer-info-protected? | experimental | 0 | procedure | 1 | none | none |
| gr_backendrendertarget_delete | experimental | 0 | procedure | 0+ | none | none |
| gr_backendrendertarget_new_direct3d | experimental | 0 | procedure | 0+ | none | none |
| gr_backendrendertarget_new_gl | experimental | 0 | procedure | 0+ | none | none |
| gr_backendrendertarget_new_metal | experimental | 0 | procedure | 0+ | none | none |
| gr_direct_context_flush | experimental | 0 | procedure | 0+ | none | none |
| gr_direct_context_make_direct3d | experimental | 0 | procedure | 0+ | none | none |
| gr_direct_context_make_gl | experimental | 0 | procedure | 0+ | none | none |
| gr_direct_context_make_metal | experimental | 0 | procedure | 0+ | none | none |
| gr_direct_context_submit | experimental | 0 | procedure | 0+ | none | none |
| gr_glinterface_assemble_gl_interface | experimental | 0 | procedure | 0+ | none | none |
| gr_glinterface_create_native_interface | experimental | 0 | procedure | 0+ | none | none |
| gr_glinterface_unref | experimental | 0 | procedure | 0+ | none | none |
| make-gr-d3d-backend-context | experimental | 0 | procedure | 5 | none | none |
| make-gr-d3d-texture-info | experimental | 0 | procedure | 8 | none | none |
| make-gr-gl-framebuffer-info | experimental | 0 | procedure | 3 | none | none |
| sk_surface_new_backend_render_target | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_new_render_target | experimental | 0 | procedure | 0+ | none | none |
| skia-gpu-procedure | experimental | 0 | procedure | 1 | none | none |
### unsafe/harfbuzz.rkt

Direct HarfBuzz FFI. Callers own the buffers, fonts and other native resources they create.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| _hb-feature | experimental | 0 | value | — | — | — |
| _hb-feature-pointer | experimental | 0 | value | — | — | — |
| _hb-feature-pointer/null | experimental | 0 | value | — | — | — |
| _hb-glyph-info | experimental | 0 | value | — | — | — |
| _hb-glyph-info-pointer | experimental | 0 | value | — | — | — |
| _hb-glyph-info-pointer/null | experimental | 0 | value | — | — | — |
| _hb-glyph-position | experimental | 0 | value | — | — | — |
| _hb-glyph-position-pointer | experimental | 0 | value | — | — | — |
| _hb-glyph-position-pointer/null | experimental | 0 | value | — | — | — |
| harfbuzz-native-library | experimental | 0 | procedure | 0 | none | none |
| hb-direction-ltr | experimental | 0 | value | — | — | — |
| hb-direction-rtl | experimental | 0 | value | — | — | — |
| hb-feature | experimental | 0 | syntax | — | — | — |
| hb-feature->list | experimental | 0 | procedure | 1 | none | none |
| hb-feature->list* | experimental | 0 | procedure | 1 | none | none |
| hb-feature-end | experimental | 0 | procedure | 1 | none | none |
| hb-feature-end-type | experimental | 0 | value | — | — | — |
| hb-feature-feature-tag | experimental | 0 | procedure | 1 | none | none |
| hb-feature-feature-tag-type | experimental | 0 | value | — | — | — |
| hb-feature-start | experimental | 0 | procedure | 1 | none | none |
| hb-feature-start-type | experimental | 0 | value | — | — | — |
| hb-feature-tag | experimental | 0 | value | — | — | — |
| hb-feature-value | experimental | 0 | procedure | 1 | none | none |
| hb-feature-value-type | experimental | 0 | value | — | — | — |
| hb-feature? | experimental | 0 | procedure | 1 | none | none |
| hb-font-size-scale | experimental | 0 | value | — | — | — |
| hb-glyph-info | experimental | 0 | syntax | — | — | — |
| hb-glyph-info->list | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info->list* | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-cluster | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-cluster-type | experimental | 0 | value | — | — | — |
| hb-glyph-info-codepoint | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-codepoint-type | experimental | 0 | value | — | — | — |
| hb-glyph-info-mask | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-mask-type | experimental | 0 | value | — | — | — |
| hb-glyph-info-tag | experimental | 0 | value | — | — | — |
| hb-glyph-info-var1 | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-var1-type | experimental | 0 | value | — | — | — |
| hb-glyph-info-var2 | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-info-var2-type | experimental | 0 | value | — | — | — |
| hb-glyph-info? | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position | experimental | 0 | syntax | — | — | — |
| hb-glyph-position->list | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position->list* | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-tag | experimental | 0 | value | — | — | — |
| hb-glyph-position-var | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-var-type | experimental | 0 | value | — | — | — |
| hb-glyph-position-x-advance | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-x-advance-type | experimental | 0 | value | — | — | — |
| hb-glyph-position-x-offset | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-x-offset-type | experimental | 0 | value | — | — | — |
| hb-glyph-position-y-advance | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-y-advance-type | experimental | 0 | value | — | — | — |
| hb-glyph-position-y-offset | experimental | 0 | procedure | 1 | none | none |
| hb-glyph-position-y-offset-type | experimental | 0 | value | — | — | — |
| hb-glyph-position? | experimental | 0 | procedure | 1 | none | none |
| hb-memory-mode-duplicate | experimental | 0 | value | — | — | — |
| hb_blob_create | experimental | 0 | procedure | 5 | none | none |
| hb_blob_destroy | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_add_utf32 | experimental | 0 | procedure | 5 | none | none |
| hb_buffer_add_utf8 | experimental | 0 | procedure | 5 | none | none |
| hb_buffer_create | experimental | 0 | procedure | 0 | none | none |
| hb_buffer_destroy | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_get_direction | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_get_glyph_infos | experimental | 0 | procedure | 2 | none | none |
| hb_buffer_get_glyph_positions | experimental | 0 | procedure | 2 | none | none |
| hb_buffer_get_length | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_guess_segment_properties | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_reset | experimental | 0 | procedure | 1 | none | none |
| hb_buffer_set_direction | experimental | 0 | procedure | 2 | none | none |
| hb_buffer_set_language | experimental | 0 | procedure | 2 | none | none |
| hb_buffer_set_script | experimental | 0 | procedure | 2 | none | none |
| hb_direction_from_string | experimental | 0 | procedure | 2 | none | none |
| hb_face_create | experimental | 0 | procedure | 2 | none | none |
| hb_face_destroy | experimental | 0 | procedure | 1 | none | none |
| hb_face_get_upem | experimental | 0 | procedure | 1 | none | none |
| hb_face_set_upem | experimental | 0 | procedure | 2 | none | none |
| hb_feature_from_string | experimental | 0 | procedure | 3 | none | none |
| hb_font_create | experimental | 0 | procedure | 1 | none | none |
| hb_font_destroy | experimental | 0 | procedure | 1 | none | none |
| hb_font_set_scale | experimental | 0 | procedure | 3 | none | none |
| hb_language_from_string | experimental | 0 | procedure | 2 | none | none |
| hb_ot_font_set_funcs | experimental | 0 | procedure | 1 | none | none |
| hb_script_from_string | experimental | 0 | procedure | 2 | none | none |
| hb_shape | experimental | 0 | procedure | 4 | none | none |
| hb_unicode_funcs_get_default | experimental | 0 | procedure | 0 | none | none |
| hb_unicode_script | experimental | 0 | procedure | 2 | none | none |
| hb_version | experimental | 0 | procedure | 3 | none | none |
| list*->hb-feature | experimental | 0 | procedure | 1 | none | none |
| list*->hb-glyph-info | experimental | 0 | procedure | 1 | none | none |
| list*->hb-glyph-position | experimental | 0 | procedure | 1 | none | none |
| list->hb-feature | experimental | 0 | procedure | 1 | none | none |
| list->hb-glyph-info | experimental | 0 | procedure | 1 | none | none |
| list->hb-glyph-position | experimental | 0 | procedure | 1 | none | none |
| make-hb-feature | experimental | 0 | procedure | 4 | none | none |
| make-hb-glyph-info | experimental | 0 | procedure | 5 | none | none |
| make-hb-glyph-position | experimental | 0 | procedure | 5 | none | none |
| set-hb-feature-end! | experimental | 0 | procedure | 2 | none | none |
| set-hb-feature-feature-tag! | experimental | 0 | procedure | 2 | none | none |
| set-hb-feature-start! | experimental | 0 | procedure | 2 | none | none |
| set-hb-feature-value! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-info-cluster! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-info-codepoint! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-info-mask! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-info-var1! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-info-var2! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-position-var! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-position-x-advance! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-position-x-offset! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-position-y-advance! | experimental | 0 | procedure | 2 | none | none |
| set-hb-glyph-position-y-offset! | experimental | 0 | procedure | 2 | none | none |
| wrap-hb-feature-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-hb-glyph-info-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-hb-glyph-position-type | experimental | 0 | procedure | 0+ | none | none |
### unsafe/native.rkt

Direct Skia FFI. Callers must supply valid pointers and manage native lifetimes.

| Export | Stability | Phase / space | Kind | Positional arguments | Required keywords | Accepted keywords |
|---|---|---|---|---|---|---|
| SK-ALPHA-TYPE-OPAQUE | experimental | 0 | value | — | — | — |
| SK-ALPHA-TYPE-PREMUL | experimental | 0 | value | — | — | — |
| SK-ALPHA-TYPE-UNKNOWN | experimental | 0 | value | — | — | — |
| SK-ALPHA-TYPE-UNPREMUL | experimental | 0 | value | — | — | — |
| SK-BLEND-CLEAR | experimental | 0 | value | — | — | — |
| SK-BLEND-COLOR | experimental | 0 | value | — | — | — |
| SK-BLEND-COLOR-BURN | experimental | 0 | value | — | — | — |
| SK-BLEND-COLOR-DODGE | experimental | 0 | value | — | — | — |
| SK-BLEND-DARKEN | experimental | 0 | value | — | — | — |
| SK-BLEND-DIFFERENCE | experimental | 0 | value | — | — | — |
| SK-BLEND-DST | experimental | 0 | value | — | — | — |
| SK-BLEND-DST-ATOP | experimental | 0 | value | — | — | — |
| SK-BLEND-DST-IN | experimental | 0 | value | — | — | — |
| SK-BLEND-DST-OUT | experimental | 0 | value | — | — | — |
| SK-BLEND-DST-OVER | experimental | 0 | value | — | — | — |
| SK-BLEND-EXCLUSION | experimental | 0 | value | — | — | — |
| SK-BLEND-HARD-LIGHT | experimental | 0 | value | — | — | — |
| SK-BLEND-HUE | experimental | 0 | value | — | — | — |
| SK-BLEND-LIGHTEN | experimental | 0 | value | — | — | — |
| SK-BLEND-LUMINOSITY | experimental | 0 | value | — | — | — |
| SK-BLEND-MODULATE | experimental | 0 | value | — | — | — |
| SK-BLEND-MULTIPLY | experimental | 0 | value | — | — | — |
| SK-BLEND-OVERLAY | experimental | 0 | value | — | — | — |
| SK-BLEND-PLUS | experimental | 0 | value | — | — | — |
| SK-BLEND-SATURATION | experimental | 0 | value | — | — | — |
| SK-BLEND-SCREEN | experimental | 0 | value | — | — | — |
| SK-BLEND-SOFT-LIGHT | experimental | 0 | value | — | — | — |
| SK-BLEND-SRC | experimental | 0 | value | — | — | — |
| SK-BLEND-SRC-ATOP | experimental | 0 | value | — | — | — |
| SK-BLEND-SRC-IN | experimental | 0 | value | — | — | — |
| SK-BLEND-SRC-OUT | experimental | 0 | value | — | — | — |
| SK-BLEND-SRC-OVER | experimental | 0 | value | — | — | — |
| SK-BLEND-XOR | experimental | 0 | value | — | — | — |
| SK-CAP-BUTT | experimental | 0 | value | — | — | — |
| SK-CAP-ROUND | experimental | 0 | value | — | — | — |
| SK-CAP-SQUARE | experimental | 0 | value | — | — | — |
| SK-CLIP-DIFFERENCE | experimental | 0 | value | — | — | — |
| SK-CLIP-INTERSECT | experimental | 0 | value | — | — | — |
| SK-COLOR-TYPE-ALPHA-8 | experimental | 0 | value | — | — | — |
| SK-COLOR-TYPE-BGRA-8888 | experimental | 0 | value | — | — | — |
| SK-COLOR-TYPE-RGBA-8888 | experimental | 0 | value | — | — | — |
| SK-COLOR-TYPE-UNKNOWN | experimental | 0 | value | — | — | — |
| SK-EDGING-ALIAS | experimental | 0 | value | — | — | — |
| SK-EDGING-ANTIALIAS | experimental | 0 | value | — | — | — |
| SK-EDGING-SUBPIXEL | experimental | 0 | value | — | — | — |
| SK-FILL-EVEN-ODD | experimental | 0 | value | — | — | — |
| SK-FILL-INVERSE-EVEN-ODD | experimental | 0 | value | — | — | — |
| SK-FILL-INVERSE-WINDING | experimental | 0 | value | — | — | — |
| SK-FILL-WINDING | experimental | 0 | value | — | — | — |
| SK-FONT-SLANT-ITALIC | experimental | 0 | value | — | — | — |
| SK-FONT-SLANT-OBLIQUE | experimental | 0 | value | — | — | — |
| SK-FONT-SLANT-UPRIGHT | experimental | 0 | value | — | — | — |
| SK-HINTING-FULL | experimental | 0 | value | — | — | — |
| SK-HINTING-NONE | experimental | 0 | value | — | — | — |
| SK-HINTING-NORMAL | experimental | 0 | value | — | — | — |
| SK-HINTING-SLIGHT | experimental | 0 | value | — | — | — |
| SK-JOIN-BEVEL | experimental | 0 | value | — | — | — |
| SK-JOIN-MITER | experimental | 0 | value | — | — | — |
| SK-JOIN-ROUND | experimental | 0 | value | — | — | — |
| SK-STYLE-FILL | experimental | 0 | value | — | — | — |
| SK-STYLE-STROKE | experimental | 0 | value | — | — | — |
| SK-STYLE-STROKE-AND-FILL | experimental | 0 | value | — | — | — |
| SK-TEXT-ENCODING-GLYPH-ID | experimental | 0 | value | — | — | — |
| SK-TEXT-ENCODING-UTF16 | experimental | 0 | value | — | — | — |
| SK-TEXT-ENCODING-UTF32 | experimental | 0 | value | — | — | — |
| SK-TEXT-ENCODING-UTF8 | experimental | 0 | value | — | — | — |
| SK-TILE-CLAMP | experimental | 0 | value | — | — | — |
| SK-TILE-DECAL | experimental | 0 | value | — | — | — |
| SK-TILE-MIRROR | experimental | 0 | value | — | — | — |
| SK-TILE-REPEAT | experimental | 0 | value | — | — | — |
| _sk-codec-frame-info | experimental | 0 | value | — | — | — |
| _sk-codec-frame-info-pointer | experimental | 0 | value | — | — | — |
| _sk-codec-frame-info-pointer/null | experimental | 0 | value | — | — | — |
| _sk-codec-options | experimental | 0 | value | — | — | — |
| _sk-codec-options-pointer | experimental | 0 | value | — | — | — |
| _sk-codec-options-pointer/null | experimental | 0 | value | — | — | — |
| _sk-color4f | experimental | 0 | value | — | — | — |
| _sk-color4f-pointer | experimental | 0 | value | — | — | — |
| _sk-color4f-pointer/null | experimental | 0 | value | — | — | — |
| _sk-font-metrics | experimental | 0 | value | — | — | — |
| _sk-font-metrics-pointer | experimental | 0 | value | — | — | — |
| _sk-font-metrics-pointer/null | experimental | 0 | value | — | — | — |
| _sk-image-info | experimental | 0 | value | — | — | — |
| _sk-image-info-pointer | experimental | 0 | value | — | — | — |
| _sk-image-info-pointer/null | experimental | 0 | value | — | — | — |
| _sk-ipoint | experimental | 0 | value | — | — | — |
| _sk-ipoint-pointer | experimental | 0 | value | — | — | — |
| _sk-ipoint-pointer/null | experimental | 0 | value | — | — | — |
| _sk-irect | experimental | 0 | value | — | — | — |
| _sk-irect-pointer | experimental | 0 | value | — | — | — |
| _sk-irect-pointer/null | experimental | 0 | value | — | — | — |
| _sk-isize | experimental | 0 | value | — | — | — |
| _sk-isize-pointer | experimental | 0 | value | — | — | — |
| _sk-isize-pointer/null | experimental | 0 | value | — | — | — |
| _sk-jpeg-options | experimental | 0 | value | — | — | — |
| _sk-jpeg-options-pointer | experimental | 0 | value | — | — | — |
| _sk-jpeg-options-pointer/null | experimental | 0 | value | — | — | — |
| _sk-lattice | experimental | 0 | value | — | — | — |
| _sk-lattice-pointer | experimental | 0 | value | — | — | — |
| _sk-lattice-pointer/null | experimental | 0 | value | — | — | — |
| _sk-m44 | experimental | 0 | value | — | — | — |
| _sk-m44-pointer | experimental | 0 | value | — | — | — |
| _sk-m44-pointer/null | experimental | 0 | value | — | — | — |
| _sk-matrix | experimental | 0 | value | — | — | — |
| _sk-matrix-pointer | experimental | 0 | value | — | — | — |
| _sk-matrix-pointer/null | experimental | 0 | value | — | — | — |
| _sk-pdf-datetime | experimental | 0 | value | — | — | — |
| _sk-pdf-datetime-pointer | experimental | 0 | value | — | — | — |
| _sk-pdf-datetime-pointer/null | experimental | 0 | value | — | — | — |
| _sk-pdf-metadata | experimental | 0 | value | — | — | — |
| _sk-pdf-metadata-pointer | experimental | 0 | value | — | — | — |
| _sk-pdf-metadata-pointer/null | experimental | 0 | value | — | — | — |
| _sk-png-options | experimental | 0 | value | — | — | — |
| _sk-png-options-pointer | experimental | 0 | value | — | — | — |
| _sk-png-options-pointer/null | experimental | 0 | value | — | — | — |
| _sk-point | experimental | 0 | value | — | — | — |
| _sk-point-pointer | experimental | 0 | value | — | — | — |
| _sk-point-pointer/null | experimental | 0 | value | — | — | — |
| _sk-point3 | experimental | 0 | value | — | — | — |
| _sk-point3-pointer | experimental | 0 | value | — | — | — |
| _sk-point3-pointer/null | experimental | 0 | value | — | — | — |
| _sk-primaries | experimental | 0 | value | — | — | — |
| _sk-primaries-pointer | experimental | 0 | value | — | — | — |
| _sk-primaries-pointer/null | experimental | 0 | value | — | — | — |
| _sk-rect | experimental | 0 | value | — | — | — |
| _sk-rect-pointer | experimental | 0 | value | — | — | — |
| _sk-rect-pointer/null | experimental | 0 | value | — | — | — |
| _sk-rsxform | experimental | 0 | value | — | — | — |
| _sk-rsxform-pointer | experimental | 0 | value | — | — | — |
| _sk-rsxform-pointer/null | experimental | 0 | value | — | — | — |
| _sk-runtime-child | experimental | 0 | value | — | — | — |
| _sk-runtime-child-pointer | experimental | 0 | value | — | — | — |
| _sk-runtime-child-pointer/null | experimental | 0 | value | — | — | — |
| _sk-runtime-uniform | experimental | 0 | value | — | — | — |
| _sk-runtime-uniform-pointer | experimental | 0 | value | — | — | — |
| _sk-runtime-uniform-pointer/null | experimental | 0 | value | — | — | — |
| _sk-sampling | experimental | 0 | value | — | — | — |
| _sk-sampling-pointer | experimental | 0 | value | — | — | — |
| _sk-sampling-pointer/null | experimental | 0 | value | — | — | — |
| _sk-textblob-runbuffer | experimental | 0 | value | — | — | — |
| _sk-textblob-runbuffer-pointer | experimental | 0 | value | — | — | — |
| _sk-textblob-runbuffer-pointer/null | experimental | 0 | value | — | — | — |
| _sk-transfer | experimental | 0 | value | — | — | — |
| _sk-transfer-pointer | experimental | 0 | value | — | — | — |
| _sk-transfer-pointer/null | experimental | 0 | value | — | — | — |
| _sk-webp-options | experimental | 0 | value | — | — | — |
| _sk-webp-options-pointer | experimental | 0 | value | — | — | — |
| _sk-webp-options-pointer/null | experimental | 0 | value | — | — | — |
| _sk-xyz | experimental | 0 | value | — | — | — |
| _sk-xyz-pointer | experimental | 0 | value | — | — | — |
| _sk-xyz-pointer/null | experimental | 0 | value | — | — | — |
| alpha-premul | experimental | 0 | value | — | — | — |
| alpha-unpremul | experimental | 0 | value | — | — | — |
| font-metric-strikeout-position-valid | experimental | 0 | value | — | — | — |
| font-metric-strikeout-thickness-valid | experimental | 0 | value | — | — | — |
| font-metric-underline-position-valid | experimental | 0 | value | — | — | — |
| font-metric-underline-thickness-valid | experimental | 0 | value | — | — | — |
| list*->sk-codec-frame-info | experimental | 0 | procedure | 1 | none | none |
| list*->sk-codec-options | experimental | 0 | procedure | 1 | none | none |
| list*->sk-color4f | experimental | 0 | procedure | 1 | none | none |
| list*->sk-font-metrics | experimental | 0 | procedure | 1 | none | none |
| list*->sk-image-info | experimental | 0 | procedure | 1 | none | none |
| list*->sk-ipoint | experimental | 0 | procedure | 1 | none | none |
| list*->sk-irect | experimental | 0 | procedure | 1 | none | none |
| list*->sk-isize | experimental | 0 | procedure | 1 | none | none |
| list*->sk-jpeg-options | experimental | 0 | procedure | 1 | none | none |
| list*->sk-lattice | experimental | 0 | procedure | 1 | none | none |
| list*->sk-m44 | experimental | 0 | procedure | 1 | none | none |
| list*->sk-matrix | experimental | 0 | procedure | 1 | none | none |
| list*->sk-pdf-datetime | experimental | 0 | procedure | 1 | none | none |
| list*->sk-pdf-metadata | experimental | 0 | procedure | 1 | none | none |
| list*->sk-png-options | experimental | 0 | procedure | 1 | none | none |
| list*->sk-point | experimental | 0 | procedure | 1 | none | none |
| list*->sk-point3 | experimental | 0 | procedure | 1 | none | none |
| list*->sk-primaries | experimental | 0 | procedure | 1 | none | none |
| list*->sk-rect | experimental | 0 | procedure | 1 | none | none |
| list*->sk-rsxform | experimental | 0 | procedure | 1 | none | none |
| list*->sk-runtime-child | experimental | 0 | procedure | 1 | none | none |
| list*->sk-runtime-uniform | experimental | 0 | procedure | 1 | none | none |
| list*->sk-sampling | experimental | 0 | procedure | 1 | none | none |
| list*->sk-textblob-runbuffer | experimental | 0 | procedure | 1 | none | none |
| list*->sk-transfer | experimental | 0 | procedure | 1 | none | none |
| list*->sk-webp-options | experimental | 0 | procedure | 1 | none | none |
| list*->sk-xyz | experimental | 0 | procedure | 1 | none | none |
| list->sk-codec-frame-info | experimental | 0 | procedure | 1 | none | none |
| list->sk-codec-options | experimental | 0 | procedure | 1 | none | none |
| list->sk-color4f | experimental | 0 | procedure | 1 | none | none |
| list->sk-font-metrics | experimental | 0 | procedure | 1 | none | none |
| list->sk-image-info | experimental | 0 | procedure | 1 | none | none |
| list->sk-ipoint | experimental | 0 | procedure | 1 | none | none |
| list->sk-irect | experimental | 0 | procedure | 1 | none | none |
| list->sk-isize | experimental | 0 | procedure | 1 | none | none |
| list->sk-jpeg-options | experimental | 0 | procedure | 1 | none | none |
| list->sk-lattice | experimental | 0 | procedure | 1 | none | none |
| list->sk-m44 | experimental | 0 | procedure | 1 | none | none |
| list->sk-matrix | experimental | 0 | procedure | 1 | none | none |
| list->sk-pdf-datetime | experimental | 0 | procedure | 1 | none | none |
| list->sk-pdf-metadata | experimental | 0 | procedure | 1 | none | none |
| list->sk-png-options | experimental | 0 | procedure | 1 | none | none |
| list->sk-point | experimental | 0 | procedure | 1 | none | none |
| list->sk-point3 | experimental | 0 | procedure | 1 | none | none |
| list->sk-primaries | experimental | 0 | procedure | 1 | none | none |
| list->sk-rect | experimental | 0 | procedure | 1 | none | none |
| list->sk-rsxform | experimental | 0 | procedure | 1 | none | none |
| list->sk-runtime-child | experimental | 0 | procedure | 1 | none | none |
| list->sk-runtime-uniform | experimental | 0 | procedure | 1 | none | none |
| list->sk-sampling | experimental | 0 | procedure | 1 | none | none |
| list->sk-textblob-runbuffer | experimental | 0 | procedure | 1 | none | none |
| list->sk-transfer | experimental | 0 | procedure | 1 | none | none |
| list->sk-webp-options | experimental | 0 | procedure | 1 | none | none |
| list->sk-xyz | experimental | 0 | procedure | 1 | none | none |
| make-sk-codec-frame-info | experimental | 0 | procedure | 8 | none | none |
| make-sk-codec-options | experimental | 0 | procedure | 4 | none | none |
| make-sk-color4f | experimental | 0 | procedure | 4 | none | none |
| make-sk-font-metrics | experimental | 0 | procedure | 16 | none | none |
| make-sk-image-info | experimental | 0 | procedure | 5 | none | none |
| make-sk-ipoint | experimental | 0 | procedure | 2 | none | none |
| make-sk-irect | experimental | 0 | procedure | 4 | none | none |
| make-sk-isize | experimental | 0 | procedure | 2 | none | none |
| make-sk-jpeg-options | experimental | 0 | procedure | 6 | none | none |
| make-sk-lattice | experimental | 0 | procedure | 7 | none | none |
| make-sk-m44 | experimental | 0 | procedure | 16 | none | none |
| make-sk-matrix | experimental | 0 | procedure | 9 | none | none |
| make-sk-pdf-datetime | experimental | 0 | procedure | 8 | none | none |
| make-sk-pdf-metadata | experimental | 0 | procedure | 11 | none | none |
| make-sk-png-options | experimental | 0 | procedure | 5 | none | none |
| make-sk-point | experimental | 0 | procedure | 2 | none | none |
| make-sk-point3 | experimental | 0 | procedure | 3 | none | none |
| make-sk-primaries | experimental | 0 | procedure | 8 | none | none |
| make-sk-rect | experimental | 0 | procedure | 4 | none | none |
| make-sk-rsxform | experimental | 0 | procedure | 4 | none | none |
| make-sk-runtime-child | experimental | 0 | procedure | 4 | none | none |
| make-sk-runtime-uniform | experimental | 0 | procedure | 6 | none | none |
| make-sk-sampling | experimental | 0 | procedure | 6 | none | none |
| make-sk-textblob-runbuffer | experimental | 0 | procedure | 4 | none | none |
| make-sk-transfer | experimental | 0 | procedure | 7 | none | none |
| make-sk-webp-options | experimental | 0 | procedure | 4 | none | none |
| make-sk-xyz | experimental | 0 | procedure | 9 | none | none |
| png-all-filters | experimental | 0 | value | — | — | — |
| rgba-8888 | experimental | 0 | value | — | — | — |
| set-sk-codec-frame-info-alpha-type! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-blend! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-disposal-method! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-duration! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-frame-rect! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-fully-received! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-has-alpha-within-bounds! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-frame-info-required-frame! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-options-frame-index! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-options-prior-frame! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-options-subset! | experimental | 0 | procedure | 2 | none | none |
| set-sk-codec-options-zero-initialized! | experimental | 0 | procedure | 2 | none | none |
| set-sk-color4f-a! | experimental | 0 | procedure | 2 | none | none |
| set-sk-color4f-b! | experimental | 0 | procedure | 2 | none | none |
| set-sk-color4f-g! | experimental | 0 | procedure | 2 | none | none |
| set-sk-color4f-r! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-ascent! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-avg-char-width! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-bottom! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-cap-height! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-descent! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-flags! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-leading! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-max-char-width! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-strikeout-position! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-strikeout-thickness! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-top! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-underline-position! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-underline-thickness! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-x-height! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-x-max! | experimental | 0 | procedure | 2 | none | none |
| set-sk-font-metrics-x-min! | experimental | 0 | procedure | 2 | none | none |
| set-sk-image-info-alpha-type! | experimental | 0 | procedure | 2 | none | none |
| set-sk-image-info-color-type! | experimental | 0 | procedure | 2 | none | none |
| set-sk-image-info-colorspace! | experimental | 0 | procedure | 2 | none | none |
| set-sk-image-info-height! | experimental | 0 | procedure | 2 | none | none |
| set-sk-image-info-width! | experimental | 0 | procedure | 2 | none | none |
| set-sk-ipoint-x! | experimental | 0 | procedure | 2 | none | none |
| set-sk-ipoint-y! | experimental | 0 | procedure | 2 | none | none |
| set-sk-irect-bottom! | experimental | 0 | procedure | 2 | none | none |
| set-sk-irect-left! | experimental | 0 | procedure | 2 | none | none |
| set-sk-irect-right! | experimental | 0 | procedure | 2 | none | none |
| set-sk-irect-top! | experimental | 0 | procedure | 2 | none | none |
| set-sk-isize-height! | experimental | 0 | procedure | 2 | none | none |
| set-sk-isize-width! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-alpha-option! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-downsample! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-icc-description! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-icc-profile! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-quality! | experimental | 0 | procedure | 2 | none | none |
| set-sk-jpeg-options-xmp-metadata! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-bounds! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-colors! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-rect-types! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-x-count! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-x-divs! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-y-count! | experimental | 0 | procedure | 2 | none | none |
| set-sk-lattice-y-divs! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c0r0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c0r1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c0r2! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c0r3! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c1r0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c1r1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c1r2! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c1r3! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c2r0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c2r1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c2r2! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c2r3! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c3r0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c3r1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c3r2! | experimental | 0 | procedure | 2 | none | none |
| set-sk-m44-c3r3! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-p0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-p1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-p2! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-x0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-xx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-xy! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-y0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-yx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-matrix-yy! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-day! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-hour! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-minute! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-month! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-second! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-weekday! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-year! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-datetime-zone-minutes! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-author! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-creation! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-creator! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-encoding-quality! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-keywords! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-modified! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-pdfa?! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-producer! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-raster-dpi! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-subject! | experimental | 0 | procedure | 2 | none | none |
| set-sk-pdf-metadata-title! | experimental | 0 | procedure | 2 | none | none |
| set-sk-png-options-comments! | experimental | 0 | procedure | 2 | none | none |
| set-sk-png-options-filter-flags! | experimental | 0 | procedure | 2 | none | none |
| set-sk-png-options-icc-description! | experimental | 0 | procedure | 2 | none | none |
| set-sk-png-options-icc-profile! | experimental | 0 | procedure | 2 | none | none |
| set-sk-png-options-zlib-level! | experimental | 0 | procedure | 2 | none | none |
| set-sk-point-x! | experimental | 0 | procedure | 2 | none | none |
| set-sk-point-y! | experimental | 0 | procedure | 2 | none | none |
| set-sk-point3-x! | experimental | 0 | procedure | 2 | none | none |
| set-sk-point3-y! | experimental | 0 | procedure | 2 | none | none |
| set-sk-point3-z! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-bx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-by! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-gx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-gy! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-rx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-ry! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-wx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-primaries-wy! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rect-bottom! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rect-left! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rect-right! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rect-top! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rsxform-scos! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rsxform-ssin! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rsxform-tx! | experimental | 0 | procedure | 2 | none | none |
| set-sk-rsxform-ty! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-child-index! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-child-name-word0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-child-name-word1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-child-type! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-count! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-flags! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-name-word0! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-name-word1! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-offset! | experimental | 0 | procedure | 2 | none | none |
| set-sk-runtime-uniform-type! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-cubic-b! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-cubic-c! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-filter! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-max-aniso! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-mipmap! | experimental | 0 | procedure | 2 | none | none |
| set-sk-sampling-use-cubic! | experimental | 0 | procedure | 2 | none | none |
| set-sk-textblob-runbuffer-clusters! | experimental | 0 | procedure | 2 | none | none |
| set-sk-textblob-runbuffer-glyphs! | experimental | 0 | procedure | 2 | none | none |
| set-sk-textblob-runbuffer-pos! | experimental | 0 | procedure | 2 | none | none |
| set-sk-textblob-runbuffer-utf8text! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-a! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-b! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-c! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-d! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-e! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-f! | experimental | 0 | procedure | 2 | none | none |
| set-sk-transfer-g! | experimental | 0 | procedure | 2 | none | none |
| set-sk-webp-options-compression! | experimental | 0 | procedure | 2 | none | none |
| set-sk-webp-options-icc-description! | experimental | 0 | procedure | 2 | none | none |
| set-sk-webp-options-icc-profile! | experimental | 0 | procedure | 2 | none | none |
| set-sk-webp-options-quality! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m00! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m01! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m02! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m10! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m11! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m12! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m20! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m21! | experimental | 0 | procedure | 2 | none | none |
| set-sk-xyz-m22! | experimental | 0 | procedure | 2 | none | none |
| sk-codec-frame-info | experimental | 0 | syntax | — | — | — |
| sk-codec-frame-info->list | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info->list* | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-alpha-type | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-alpha-type-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-blend | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-blend-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-disposal-method | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-disposal-method-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-duration | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-duration-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-frame-rect | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-frame-rect-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-fully-received | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-fully-received-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-has-alpha-within-bounds | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-has-alpha-within-bounds-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-required-frame | experimental | 0 | procedure | 1 | none | none |
| sk-codec-frame-info-required-frame-type | experimental | 0 | value | — | — | — |
| sk-codec-frame-info-tag | experimental | 0 | value | — | — | — |
| sk-codec-frame-info? | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options | experimental | 0 | syntax | — | — | — |
| sk-codec-options->list | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options->list* | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options-frame-index | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options-frame-index-type | experimental | 0 | value | — | — | — |
| sk-codec-options-prior-frame | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options-prior-frame-type | experimental | 0 | value | — | — | — |
| sk-codec-options-subset | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options-subset-type | experimental | 0 | value | — | — | — |
| sk-codec-options-tag | experimental | 0 | value | — | — | — |
| sk-codec-options-zero-initialized | experimental | 0 | procedure | 1 | none | none |
| sk-codec-options-zero-initialized-type | experimental | 0 | value | — | — | — |
| sk-codec-options? | experimental | 0 | procedure | 1 | none | none |
| sk-color4f | experimental | 0 | syntax | — | — | — |
| sk-color4f->list | experimental | 0 | procedure | 1 | none | none |
| sk-color4f->list* | experimental | 0 | procedure | 1 | none | none |
| sk-color4f-a | experimental | 0 | procedure | 1 | none | none |
| sk-color4f-a-type | experimental | 0 | value | — | — | — |
| sk-color4f-b | experimental | 0 | procedure | 1 | none | none |
| sk-color4f-b-type | experimental | 0 | value | — | — | — |
| sk-color4f-g | experimental | 0 | procedure | 1 | none | none |
| sk-color4f-g-type | experimental | 0 | value | — | — | — |
| sk-color4f-r | experimental | 0 | procedure | 1 | none | none |
| sk-color4f-r-type | experimental | 0 | value | — | — | — |
| sk-color4f-tag | experimental | 0 | value | — | — | — |
| sk-color4f? | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics | experimental | 0 | syntax | — | — | — |
| sk-font-metrics->list | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics->list* | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-ascent | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-ascent-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-avg-char-width | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-avg-char-width-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-bottom | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-bottom-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-cap-height | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-cap-height-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-descent | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-descent-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-flags | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-flags-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-leading | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-leading-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-max-char-width | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-max-char-width-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-strikeout-position | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-strikeout-position-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-strikeout-thickness | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-strikeout-thickness-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-tag | experimental | 0 | value | — | — | — |
| sk-font-metrics-top | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-top-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-underline-position | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-underline-position-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-underline-thickness | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-underline-thickness-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-x-height | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-x-height-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-x-max | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-x-max-type | experimental | 0 | value | — | — | — |
| sk-font-metrics-x-min | experimental | 0 | procedure | 1 | none | none |
| sk-font-metrics-x-min-type | experimental | 0 | value | — | — | — |
| sk-font-metrics? | experimental | 0 | procedure | 1 | none | none |
| sk-image-info | experimental | 0 | syntax | — | — | — |
| sk-image-info->list | experimental | 0 | procedure | 1 | none | none |
| sk-image-info->list* | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-alpha-type | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-alpha-type-type | experimental | 0 | value | — | — | — |
| sk-image-info-color-type | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-color-type-type | experimental | 0 | value | — | — | — |
| sk-image-info-colorspace | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-colorspace-type | experimental | 0 | value | — | — | — |
| sk-image-info-height | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-height-type | experimental | 0 | value | — | — | — |
| sk-image-info-tag | experimental | 0 | value | — | — | — |
| sk-image-info-width | experimental | 0 | procedure | 1 | none | none |
| sk-image-info-width-type | experimental | 0 | value | — | — | — |
| sk-image-info? | experimental | 0 | procedure | 1 | none | none |
| sk-ipoint | experimental | 0 | syntax | — | — | — |
| sk-ipoint->list | experimental | 0 | procedure | 1 | none | none |
| sk-ipoint->list* | experimental | 0 | procedure | 1 | none | none |
| sk-ipoint-tag | experimental | 0 | value | — | — | — |
| sk-ipoint-x | experimental | 0 | procedure | 1 | none | none |
| sk-ipoint-x-type | experimental | 0 | value | — | — | — |
| sk-ipoint-y | experimental | 0 | procedure | 1 | none | none |
| sk-ipoint-y-type | experimental | 0 | value | — | — | — |
| sk-ipoint? | experimental | 0 | procedure | 1 | none | none |
| sk-irect | experimental | 0 | syntax | — | — | — |
| sk-irect->list | experimental | 0 | procedure | 1 | none | none |
| sk-irect->list* | experimental | 0 | procedure | 1 | none | none |
| sk-irect-bottom | experimental | 0 | procedure | 1 | none | none |
| sk-irect-bottom-type | experimental | 0 | value | — | — | — |
| sk-irect-left | experimental | 0 | procedure | 1 | none | none |
| sk-irect-left-type | experimental | 0 | value | — | — | — |
| sk-irect-right | experimental | 0 | procedure | 1 | none | none |
| sk-irect-right-type | experimental | 0 | value | — | — | — |
| sk-irect-tag | experimental | 0 | value | — | — | — |
| sk-irect-top | experimental | 0 | procedure | 1 | none | none |
| sk-irect-top-type | experimental | 0 | value | — | — | — |
| sk-irect? | experimental | 0 | procedure | 1 | none | none |
| sk-isize | experimental | 0 | syntax | — | — | — |
| sk-isize->list | experimental | 0 | procedure | 1 | none | none |
| sk-isize->list* | experimental | 0 | procedure | 1 | none | none |
| sk-isize-height | experimental | 0 | procedure | 1 | none | none |
| sk-isize-height-type | experimental | 0 | value | — | — | — |
| sk-isize-tag | experimental | 0 | value | — | — | — |
| sk-isize-width | experimental | 0 | procedure | 1 | none | none |
| sk-isize-width-type | experimental | 0 | value | — | — | — |
| sk-isize? | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options | experimental | 0 | syntax | — | — | — |
| sk-jpeg-options->list | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options->list* | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-alpha-option | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-alpha-option-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options-downsample | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-downsample-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options-icc-description | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-icc-description-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options-icc-profile | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-icc-profile-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options-quality | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-quality-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options-tag | experimental | 0 | value | — | — | — |
| sk-jpeg-options-xmp-metadata | experimental | 0 | procedure | 1 | none | none |
| sk-jpeg-options-xmp-metadata-type | experimental | 0 | value | — | — | — |
| sk-jpeg-options? | experimental | 0 | procedure | 1 | none | none |
| sk-lattice | experimental | 0 | syntax | — | — | — |
| sk-lattice->list | experimental | 0 | procedure | 1 | none | none |
| sk-lattice->list* | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-bounds | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-bounds-type | experimental | 0 | value | — | — | — |
| sk-lattice-colors | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-colors-type | experimental | 0 | value | — | — | — |
| sk-lattice-rect-types | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-rect-types-type | experimental | 0 | value | — | — | — |
| sk-lattice-tag | experimental | 0 | value | — | — | — |
| sk-lattice-x-count | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-x-count-type | experimental | 0 | value | — | — | — |
| sk-lattice-x-divs | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-x-divs-type | experimental | 0 | value | — | — | — |
| sk-lattice-y-count | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-y-count-type | experimental | 0 | value | — | — | — |
| sk-lattice-y-divs | experimental | 0 | procedure | 1 | none | none |
| sk-lattice-y-divs-type | experimental | 0 | value | — | — | — |
| sk-lattice? | experimental | 0 | procedure | 1 | none | none |
| sk-m44 | experimental | 0 | syntax | — | — | — |
| sk-m44->list | experimental | 0 | procedure | 1 | none | none |
| sk-m44->list* | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c0r0 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c0r0-type | experimental | 0 | value | — | — | — |
| sk-m44-c0r1 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c0r1-type | experimental | 0 | value | — | — | — |
| sk-m44-c0r2 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c0r2-type | experimental | 0 | value | — | — | — |
| sk-m44-c0r3 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c0r3-type | experimental | 0 | value | — | — | — |
| sk-m44-c1r0 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c1r0-type | experimental | 0 | value | — | — | — |
| sk-m44-c1r1 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c1r1-type | experimental | 0 | value | — | — | — |
| sk-m44-c1r2 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c1r2-type | experimental | 0 | value | — | — | — |
| sk-m44-c1r3 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c1r3-type | experimental | 0 | value | — | — | — |
| sk-m44-c2r0 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c2r0-type | experimental | 0 | value | — | — | — |
| sk-m44-c2r1 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c2r1-type | experimental | 0 | value | — | — | — |
| sk-m44-c2r2 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c2r2-type | experimental | 0 | value | — | — | — |
| sk-m44-c2r3 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c2r3-type | experimental | 0 | value | — | — | — |
| sk-m44-c3r0 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c3r0-type | experimental | 0 | value | — | — | — |
| sk-m44-c3r1 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c3r1-type | experimental | 0 | value | — | — | — |
| sk-m44-c3r2 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c3r2-type | experimental | 0 | value | — | — | — |
| sk-m44-c3r3 | experimental | 0 | procedure | 1 | none | none |
| sk-m44-c3r3-type | experimental | 0 | value | — | — | — |
| sk-m44-tag | experimental | 0 | value | — | — | — |
| sk-m44? | experimental | 0 | procedure | 1 | none | none |
| sk-matrix | experimental | 0 | syntax | — | — | — |
| sk-matrix->list | experimental | 0 | procedure | 1 | none | none |
| sk-matrix->list* | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-p0 | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-p0-type | experimental | 0 | value | — | — | — |
| sk-matrix-p1 | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-p1-type | experimental | 0 | value | — | — | — |
| sk-matrix-p2 | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-p2-type | experimental | 0 | value | — | — | — |
| sk-matrix-tag | experimental | 0 | value | — | — | — |
| sk-matrix-x0 | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-x0-type | experimental | 0 | value | — | — | — |
| sk-matrix-xx | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-xx-type | experimental | 0 | value | — | — | — |
| sk-matrix-xy | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-xy-type | experimental | 0 | value | — | — | — |
| sk-matrix-y0 | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-y0-type | experimental | 0 | value | — | — | — |
| sk-matrix-yx | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-yx-type | experimental | 0 | value | — | — | — |
| sk-matrix-yy | experimental | 0 | procedure | 1 | none | none |
| sk-matrix-yy-type | experimental | 0 | value | — | — | — |
| sk-matrix? | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime | experimental | 0 | syntax | — | — | — |
| sk-pdf-datetime->list | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime->list* | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-day | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-day-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-hour | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-hour-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-minute | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-minute-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-month | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-month-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-second | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-second-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-tag | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-weekday | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-weekday-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-year | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-year-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime-zone-minutes | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-datetime-zone-minutes-type | experimental | 0 | value | — | — | — |
| sk-pdf-datetime? | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata | experimental | 0 | syntax | — | — | — |
| sk-pdf-metadata->list | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata->list* | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-author | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-author-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-creation | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-creation-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-creator | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-creator-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-encoding-quality | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-encoding-quality-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-keywords | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-keywords-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-modified | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-modified-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-pdfa? | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-pdfa?-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-producer | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-producer-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-raster-dpi | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-raster-dpi-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-subject | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-subject-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-tag | experimental | 0 | value | — | — | — |
| sk-pdf-metadata-title | experimental | 0 | procedure | 1 | none | none |
| sk-pdf-metadata-title-type | experimental | 0 | value | — | — | — |
| sk-pdf-metadata? | experimental | 0 | procedure | 1 | none | none |
| sk-png-options | experimental | 0 | syntax | — | — | — |
| sk-png-options->list | experimental | 0 | procedure | 1 | none | none |
| sk-png-options->list* | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-comments | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-comments-type | experimental | 0 | value | — | — | — |
| sk-png-options-filter-flags | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-filter-flags-type | experimental | 0 | value | — | — | — |
| sk-png-options-icc-description | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-icc-description-type | experimental | 0 | value | — | — | — |
| sk-png-options-icc-profile | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-icc-profile-type | experimental | 0 | value | — | — | — |
| sk-png-options-tag | experimental | 0 | value | — | — | — |
| sk-png-options-zlib-level | experimental | 0 | procedure | 1 | none | none |
| sk-png-options-zlib-level-type | experimental | 0 | value | — | — | — |
| sk-png-options? | experimental | 0 | procedure | 1 | none | none |
| sk-point | experimental | 0 | syntax | — | — | — |
| sk-point->list | experimental | 0 | procedure | 1 | none | none |
| sk-point->list* | experimental | 0 | procedure | 1 | none | none |
| sk-point-tag | experimental | 0 | value | — | — | — |
| sk-point-x | experimental | 0 | procedure | 1 | none | none |
| sk-point-x-type | experimental | 0 | value | — | — | — |
| sk-point-y | experimental | 0 | procedure | 1 | none | none |
| sk-point-y-type | experimental | 0 | value | — | — | — |
| sk-point3 | experimental | 0 | syntax | — | — | — |
| sk-point3->list | experimental | 0 | procedure | 1 | none | none |
| sk-point3->list* | experimental | 0 | procedure | 1 | none | none |
| sk-point3-tag | experimental | 0 | value | — | — | — |
| sk-point3-x | experimental | 0 | procedure | 1 | none | none |
| sk-point3-x-type | experimental | 0 | value | — | — | — |
| sk-point3-y | experimental | 0 | procedure | 1 | none | none |
| sk-point3-y-type | experimental | 0 | value | — | — | — |
| sk-point3-z | experimental | 0 | procedure | 1 | none | none |
| sk-point3-z-type | experimental | 0 | value | — | — | — |
| sk-point3? | experimental | 0 | procedure | 1 | none | none |
| sk-point? | experimental | 0 | procedure | 1 | none | none |
| sk-primaries | experimental | 0 | syntax | — | — | — |
| sk-primaries->list | experimental | 0 | procedure | 1 | none | none |
| sk-primaries->list* | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-bx | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-bx-type | experimental | 0 | value | — | — | — |
| sk-primaries-by | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-by-type | experimental | 0 | value | — | — | — |
| sk-primaries-gx | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-gx-type | experimental | 0 | value | — | — | — |
| sk-primaries-gy | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-gy-type | experimental | 0 | value | — | — | — |
| sk-primaries-rx | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-rx-type | experimental | 0 | value | — | — | — |
| sk-primaries-ry | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-ry-type | experimental | 0 | value | — | — | — |
| sk-primaries-tag | experimental | 0 | value | — | — | — |
| sk-primaries-wx | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-wx-type | experimental | 0 | value | — | — | — |
| sk-primaries-wy | experimental | 0 | procedure | 1 | none | none |
| sk-primaries-wy-type | experimental | 0 | value | — | — | — |
| sk-primaries? | experimental | 0 | procedure | 1 | none | none |
| sk-rect | experimental | 0 | syntax | — | — | — |
| sk-rect->list | experimental | 0 | procedure | 1 | none | none |
| sk-rect->list* | experimental | 0 | procedure | 1 | none | none |
| sk-rect-bottom | experimental | 0 | procedure | 1 | none | none |
| sk-rect-bottom-type | experimental | 0 | value | — | — | — |
| sk-rect-left | experimental | 0 | procedure | 1 | none | none |
| sk-rect-left-type | experimental | 0 | value | — | — | — |
| sk-rect-right | experimental | 0 | procedure | 1 | none | none |
| sk-rect-right-type | experimental | 0 | value | — | — | — |
| sk-rect-tag | experimental | 0 | value | — | — | — |
| sk-rect-top | experimental | 0 | procedure | 1 | none | none |
| sk-rect-top-type | experimental | 0 | value | — | — | — |
| sk-rect? | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform | experimental | 0 | syntax | — | — | — |
| sk-rsxform->list | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform->list* | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform-scos | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform-scos-type | experimental | 0 | value | — | — | — |
| sk-rsxform-ssin | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform-ssin-type | experimental | 0 | value | — | — | — |
| sk-rsxform-tag | experimental | 0 | value | — | — | — |
| sk-rsxform-tx | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform-tx-type | experimental | 0 | value | — | — | — |
| sk-rsxform-ty | experimental | 0 | procedure | 1 | none | none |
| sk-rsxform-ty-type | experimental | 0 | value | — | — | — |
| sk-rsxform? | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child | experimental | 0 | syntax | — | — | — |
| sk-runtime-child->list | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child->list* | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child-index | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child-index-type | experimental | 0 | value | — | — | — |
| sk-runtime-child-name-word0 | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child-name-word0-type | experimental | 0 | value | — | — | — |
| sk-runtime-child-name-word1 | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child-name-word1-type | experimental | 0 | value | — | — | — |
| sk-runtime-child-tag | experimental | 0 | value | — | — | — |
| sk-runtime-child-type | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-child-type-type | experimental | 0 | value | — | — | — |
| sk-runtime-child? | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform | experimental | 0 | syntax | — | — | — |
| sk-runtime-uniform->list | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform->list* | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-count | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-count-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-flags | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-flags-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-name-word0 | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-name-word0-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-name-word1 | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-name-word1-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-offset | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-offset-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-tag | experimental | 0 | value | — | — | — |
| sk-runtime-uniform-type | experimental | 0 | procedure | 1 | none | none |
| sk-runtime-uniform-type-type | experimental | 0 | value | — | — | — |
| sk-runtime-uniform? | experimental | 0 | procedure | 1 | none | none |
| sk-sampling | experimental | 0 | syntax | — | — | — |
| sk-sampling->list | experimental | 0 | procedure | 1 | none | none |
| sk-sampling->list* | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-cubic-b | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-cubic-b-type | experimental | 0 | value | — | — | — |
| sk-sampling-cubic-c | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-cubic-c-type | experimental | 0 | value | — | — | — |
| sk-sampling-filter | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-filter-type | experimental | 0 | value | — | — | — |
| sk-sampling-max-aniso | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-max-aniso-type | experimental | 0 | value | — | — | — |
| sk-sampling-mipmap | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-mipmap-type | experimental | 0 | value | — | — | — |
| sk-sampling-tag | experimental | 0 | value | — | — | — |
| sk-sampling-use-cubic | experimental | 0 | procedure | 1 | none | none |
| sk-sampling-use-cubic-type | experimental | 0 | value | — | — | — |
| sk-sampling? | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer | experimental | 0 | syntax | — | — | — |
| sk-textblob-runbuffer->list | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer->list* | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer-clusters | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer-clusters-type | experimental | 0 | value | — | — | — |
| sk-textblob-runbuffer-glyphs | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer-glyphs-type | experimental | 0 | value | — | — | — |
| sk-textblob-runbuffer-pos | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer-pos-type | experimental | 0 | value | — | — | — |
| sk-textblob-runbuffer-tag | experimental | 0 | value | — | — | — |
| sk-textblob-runbuffer-utf8text | experimental | 0 | procedure | 1 | none | none |
| sk-textblob-runbuffer-utf8text-type | experimental | 0 | value | — | — | — |
| sk-textblob-runbuffer? | experimental | 0 | procedure | 1 | none | none |
| sk-transfer | experimental | 0 | syntax | — | — | — |
| sk-transfer->list | experimental | 0 | procedure | 1 | none | none |
| sk-transfer->list* | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-a | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-a-type | experimental | 0 | value | — | — | — |
| sk-transfer-b | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-b-type | experimental | 0 | value | — | — | — |
| sk-transfer-c | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-c-type | experimental | 0 | value | — | — | — |
| sk-transfer-d | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-d-type | experimental | 0 | value | — | — | — |
| sk-transfer-e | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-e-type | experimental | 0 | value | — | — | — |
| sk-transfer-f | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-f-type | experimental | 0 | value | — | — | — |
| sk-transfer-g | experimental | 0 | procedure | 1 | none | none |
| sk-transfer-g-type | experimental | 0 | value | — | — | — |
| sk-transfer-tag | experimental | 0 | value | — | — | — |
| sk-transfer? | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options | experimental | 0 | syntax | — | — | — |
| sk-webp-options->list | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options->list* | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options-compression | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options-compression-type | experimental | 0 | value | — | — | — |
| sk-webp-options-icc-description | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options-icc-description-type | experimental | 0 | value | — | — | — |
| sk-webp-options-icc-profile | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options-icc-profile-type | experimental | 0 | value | — | — | — |
| sk-webp-options-quality | experimental | 0 | procedure | 1 | none | none |
| sk-webp-options-quality-type | experimental | 0 | value | — | — | — |
| sk-webp-options-tag | experimental | 0 | value | — | — | — |
| sk-webp-options? | experimental | 0 | procedure | 1 | none | none |
| sk-xyz | experimental | 0 | syntax | — | — | — |
| sk-xyz->list | experimental | 0 | procedure | 1 | none | none |
| sk-xyz->list* | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m00 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m00-type | experimental | 0 | value | — | — | — |
| sk-xyz-m01 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m01-type | experimental | 0 | value | — | — | — |
| sk-xyz-m02 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m02-type | experimental | 0 | value | — | — | — |
| sk-xyz-m10 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m10-type | experimental | 0 | value | — | — | — |
| sk-xyz-m11 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m11-type | experimental | 0 | value | — | — | — |
| sk-xyz-m12 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m12-type | experimental | 0 | value | — | — | — |
| sk-xyz-m20 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m20-type | experimental | 0 | value | — | — | — |
| sk-xyz-m21 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m21-type | experimental | 0 | value | — | — | — |
| sk-xyz-m22 | experimental | 0 | procedure | 1 | none | none |
| sk-xyz-m22-type | experimental | 0 | value | — | — | — |
| sk-xyz-tag | experimental | 0 | value | — | — | — |
| sk-xyz? | experimental | 0 | procedure | 1 | none | none |
| sk_blender_new_arithmetic | experimental | 0 | procedure | 0+ | none | none |
| sk_blender_new_mode | experimental | 0 | procedure | 0+ | none | none |
| sk_blender_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_clear | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_clear_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_clip_path_with_operation | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_clip_rect_with_operation | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_clip_region | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_concat | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_discard | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_arc | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_atlas | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_circle | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_color | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_drawable | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_drrect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_image | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_image_lattice | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_image_nine | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_image_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_line | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_link_destination_annotation | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_named_destination_annotation | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_oval | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_paint | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_patch | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_path | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_picture | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_point | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_points | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_region | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_round_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_rrect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_simple_text | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_text_blob | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_url_annotation | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_draw_vertices | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_get_device_clip_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_get_local_clip_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_get_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_get_save_count | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_is_clip_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_is_clip_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_quick_reject | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_reset_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_restore | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_restore_to_count | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_rotate_degrees | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_rotate_radians | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_save | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_save_layer | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_save_layer_rec | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_scale | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_set_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_skew | experimental | 0 | procedure | 0+ | none | none |
| sk_canvas_translate | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_encoded_format | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_frame_count | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_frame_info_for_index | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_info | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_origin | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_repetition_count | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_scaled_dimensions | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_scanline_order | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_scanlines | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_get_valid_subset | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_incremental_decode | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_new_from_data | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_new_from_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_next_scanline | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_output_scanline | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_skip_scanlines | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_start_incremental_decode | experimental | 0 | procedure | 0+ | none | none |
| sk_codec_start_scanline_decode | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_color_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_compose | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_high_contrast | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_hsla_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_lerp | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_lighting | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_linear_to_srgb_gamma | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_luma_color | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_mode | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_srgb_to_linear_gamma | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_table | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_new_table_argb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorfilter_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_equals | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_gamma_close_to_srgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_gamma_is_linear | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_icc_profile_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_icc_profile_new | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_icc_profile_parse | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_is_numerical_transfer_fn | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_is_srgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_make_linear_gamma | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_make_srgb_gamma | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_new_icc | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_new_rgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_new_srgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_new_srgb_linear | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_primaries_to_xyzd50 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_ref | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_to_xyzd50 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_transfer_fn_invert | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_transfer_fn_named_2dot2 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_transfer_fn_named_linear | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_transfer_fn_named_rec2020 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_transfer_fn_named_srgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_concat | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_invert | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_named_adobe_rgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_named_display_p3 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_named_rec2020 | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_named_srgb | experimental | 0 | procedure | 0+ | none | none |
| sk_colorspace_xyz_named_xyz | experimental | 0 | procedure | 0+ | none | none |
| sk_data_get_data | experimental | 0 | procedure | 0+ | none | none |
| sk_data_get_size | experimental | 0 | procedure | 0+ | none | none |
| sk_data_new_from_file | experimental | 0 | procedure | 0+ | none | none |
| sk_data_new_from_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_data_new_with_copy | experimental | 0 | procedure | 0+ | none | none |
| sk_data_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_document_abort | experimental | 0 | procedure | 0+ | none | none |
| sk_document_begin_page | experimental | 0 | procedure | 0+ | none | none |
| sk_document_close | experimental | 0 | procedure | 0+ | none | none |
| sk_document_create_pdf_from_stream_with_metadata | experimental | 0 | procedure | 0+ | none | none |
| sk_document_end_page | experimental | 0 | procedure | 0+ | none | none |
| sk_document_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_approximate_bytes_used | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_draw | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_get_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_get_generation_id | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_new_picture_snapshot | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_notify_drawing_changed | experimental | 0 | procedure | 0+ | none | none |
| sk_drawable_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_dynamicmemorywstream_copy_to | experimental | 0 | procedure | 0+ | none | none |
| sk_dynamicmemorywstream_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_dynamicmemorywstream_detach_as_data | experimental | 0 | procedure | 0+ | none | none |
| sk_dynamicmemorywstream_detach_as_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_dynamicmemorywstream_new | experimental | 0 | procedure | 0+ | none | none |
| sk_filestream_is_valid | experimental | 0 | procedure | 0+ | none | none |
| sk_filestream_new | experimental | 0 | procedure | 0+ | none | none |
| sk_filewstream_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_filewstream_is_valid | experimental | 0 | procedure | 0+ | none | none |
| sk_filewstream_new | experimental | 0 | procedure | 0+ | none | none |
| sk_font_break_text | experimental | 0 | procedure | 0+ | none | none |
| sk_font_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_edging | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_hinting | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_metrics | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_path | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_paths | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_pos | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_scale_x | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_size | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_skew_x | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_typeface | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_widths_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_font_get_xpos | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_baseline_snap | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_embedded_bitmaps | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_embolden | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_force_auto_hinting | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_linear_metrics | experimental | 0 | procedure | 0+ | none | none |
| sk_font_is_subpixel | experimental | 0 | procedure | 0+ | none | none |
| sk_font_measure_text | experimental | 0 | procedure | 0+ | none | none |
| sk_font_new_with_values | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_baseline_snap | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_edging | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_embedded_bitmaps | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_embolden | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_force_auto_hinting | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_hinting | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_linear_metrics | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_scale_x | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_size | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_skew_x | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_subpixel | experimental | 0 | procedure | 0+ | none | none |
| sk_font_set_typeface | experimental | 0 | procedure | 0+ | none | none |
| sk_font_text_to_glyphs | experimental | 0 | procedure | 0+ | none | none |
| sk_font_unichar_to_glyph | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_count_families | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_create_default | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_create_from_data | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_create_styleset | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_get_family_name | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_match_family | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_match_family_style | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_match_family_style_character | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_ref_default | experimental | 0 | procedure | 0+ | none | none |
| sk_fontmgr_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyle_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyle_get_slant | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyle_get_weight | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyle_get_width | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyle_new | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_create_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_create_typeface | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_get_count | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_get_style | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_match_style | experimental | 0 | procedure | 0+ | none | none |
| sk_fontstyleset_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_dump_memory_statistics | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_font_cache_count_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_font_cache_count_used | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_font_cache_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_font_cache_used | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_resource_cache_single_allocation_byte_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_resource_cache_total_byte_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_get_resource_cache_total_bytes_used | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_init | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_purge_all_caches | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_purge_font_cache | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_purge_resource_cache | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_set_font_cache_count_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_set_font_cache_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_set_resource_cache_single_allocation_byte_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_graphics_set_resource_cache_total_byte_limit | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_alpha_type | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_color_type | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_colorspace | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_height | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_unique_id | experimental | 0 | procedure | 0+ | none | none |
| sk_image_get_width | experimental | 0 | procedure | 0+ | none | none |
| sk_image_is_alpha_only | experimental | 0 | procedure | 0+ | none | none |
| sk_image_is_lazy_generated | experimental | 0 | procedure | 0+ | none | none |
| sk_image_is_texture_backed | experimental | 0 | procedure | 0+ | none | none |
| sk_image_is_valid | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_non_texture_image | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_raster_image | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_raw_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_subset_raster | experimental | 0 | procedure | 0+ | none | none |
| sk_image_make_with_filter_raster | experimental | 0 | procedure | 0+ | none | none |
| sk_image_new_from_encoded | experimental | 0 | procedure | 0+ | none | none |
| sk_image_new_raster | experimental | 0 | procedure | 0+ | none | none |
| sk_image_new_raster_copy | experimental | 0 | procedure | 0+ | none | none |
| sk_image_peek_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_image_read_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_image_read_pixels_into_pixmap | experimental | 0 | procedure | 0+ | none | none |
| sk_image_ref_encoded | experimental | 0 | procedure | 0+ | none | none |
| sk_image_scale_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_image_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_arithmetic | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_blend | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_blur | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_color_filter | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_compose | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_dilate | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_displacement_map_effect | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_distant_lit_diffuse | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_distant_lit_specular | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_drop_shadow | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_drop_shadow_only | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_erode | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_image | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_magnifier | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_matrix_convolution | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_matrix_transform | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_merge | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_offset | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_picture | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_picture_with_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_point_lit_diffuse | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_point_lit_specular | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_spot_lit_diffuse | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_spot_lit_specular | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_new_tile | experimental | 0 | procedure | 0+ | none | none |
| sk_imagefilter_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_jpegencoder_encode | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_new_blur_with_flags | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_new_clip | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_new_gamma | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_new_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_new_table | experimental | 0 | procedure | 0+ | none | none |
| sk_maskfilter_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_memorystream_new_with_data | experimental | 0 | procedure | 0+ | none | none |
| sk_nodraw_canvas_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_nodraw_canvas_new | experimental | 0 | procedure | 0+ | none | none |
| sk_nway_canvas_add_canvas | experimental | 0 | procedure | 0+ | none | none |
| sk_nway_canvas_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_nway_canvas_new | experimental | 0 | procedure | 0+ | none | none |
| sk_nway_canvas_remove_all | experimental | 0 | procedure | 0+ | none | none |
| sk_nway_canvas_remove_canvas | experimental | 0 | procedure | 0+ | none | none |
| sk_opbuilder_add | experimental | 0 | procedure | 0+ | none | none |
| sk_opbuilder_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_opbuilder_new | experimental | 0 | procedure | 0+ | none | none |
| sk_opbuilder_resolve | experimental | 0 | procedure | 0+ | none | none |
| sk_overdraw_canvas_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_overdraw_canvas_new | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_clone | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_blendmode | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_color | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_colorfilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_fill_path | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_imagefilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_maskfilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_path_effect | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_stroke_cap | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_stroke_join | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_stroke_miter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_stroke_width | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_get_style | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_is_antialias | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_is_dither | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_new | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_reset | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_antialias | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_blendmode | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_color | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_colorfilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_dither | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_imagefilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_maskfilter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_path_effect | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_stroke_cap | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_stroke_join | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_stroke_miter | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_stroke_width | experimental | 0 | procedure | 0+ | none | none |
| sk_paint_set_style | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_arc | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_circle | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_oval | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_path | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_path_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_path_offset | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_path_reverse | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_poly | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_rect_start | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_rounded_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_rrect | experimental | 0 | procedure | 0+ | none | none |
| sk_path_add_rrect_start | experimental | 0 | procedure | 0+ | none | none |
| sk_path_arc_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_arc_to_with_oval | experimental | 0 | procedure | 0+ | none | none |
| sk_path_arc_to_with_points | experimental | 0 | procedure | 0+ | none | none |
| sk_path_clone | experimental | 0 | procedure | 0+ | none | none |
| sk_path_close | experimental | 0 | procedure | 0+ | none | none |
| sk_path_compute_tight_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_path_conic_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_contains | experimental | 0 | procedure | 0+ | none | none |
| sk_path_convert_conic_to_quads | experimental | 0 | procedure | 0+ | none | none |
| sk_path_count_points | experimental | 0 | procedure | 0+ | none | none |
| sk_path_count_verbs | experimental | 0 | procedure | 0+ | none | none |
| sk_path_create_iter | experimental | 0 | procedure | 0+ | none | none |
| sk_path_create_rawiter | experimental | 0 | procedure | 0+ | none | none |
| sk_path_cubic_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_1d_path | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_2d_line | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_2d_path | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_compose | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_corner | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_dash | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_discrete | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_sum | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_create_trim | experimental | 0 | procedure | 0+ | none | none |
| sk_path_effect_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_path_get_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_path_get_filltype | experimental | 0 | procedure | 0+ | none | none |
| sk_path_get_last_point | experimental | 0 | procedure | 0+ | none | none |
| sk_path_get_point | experimental | 0 | procedure | 0+ | none | none |
| sk_path_get_segment_masks | experimental | 0 | procedure | 0+ | none | none |
| sk_path_is_convex | experimental | 0 | procedure | 0+ | none | none |
| sk_path_is_line | experimental | 0 | procedure | 0+ | none | none |
| sk_path_is_oval | experimental | 0 | procedure | 0+ | none | none |
| sk_path_is_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_path_is_rrect | experimental | 0 | procedure | 0+ | none | none |
| sk_path_iter_conic_weight | experimental | 0 | procedure | 0+ | none | none |
| sk_path_iter_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_path_iter_is_close_line | experimental | 0 | procedure | 0+ | none | none |
| sk_path_iter_next | experimental | 0 | procedure | 0+ | none | none |
| sk_path_line_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_move_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_new | experimental | 0 | procedure | 0+ | none | none |
| sk_path_parse_svg_string | experimental | 0 | procedure | 0+ | none | none |
| sk_path_quad_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rarc_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rawiter_conic_weight | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rawiter_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rawiter_next | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rconic_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rcubic_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_reset | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rewind | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rline_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rmove_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_rquad_to | experimental | 0 | procedure | 0+ | none | none |
| sk_path_set_filltype | experimental | 0 | procedure | 0+ | none | none |
| sk_path_to_svg_string | experimental | 0 | procedure | 0+ | none | none |
| sk_path_transform | experimental | 0 | procedure | 0+ | none | none |
| sk_path_transform_to_dest | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_get_length | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_get_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_get_pos_tan | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_get_segment | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_is_closed | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_new_with_path | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_next_contour | experimental | 0 | procedure | 0+ | none | none |
| sk_pathmeasure_set_path | experimental | 0 | procedure | 0+ | none | none |
| sk_pathop_as_winding | experimental | 0 | procedure | 0+ | none | none |
| sk_pathop_op | experimental | 0 | procedure | 0+ | none | none |
| sk_pathop_simplify | experimental | 0 | procedure | 0+ | none | none |
| sk_pathop_tight_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_approximate_bytes_used | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_approximate_op_count | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_deserialize_from_data | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_deserialize_from_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_get_cull_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_get_unique_id | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_make_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_begin_recording | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_begin_recording_with_bbh_factory | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_end_recording | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_end_recording_as_drawable | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_recorder_new | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_serialize_to_data | experimental | 0 | procedure | 0+ | none | none |
| sk_picture_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_compute_is_opaque | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_destructor | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_erase_color | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_erase_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_get_pixel_alphaf | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_get_pixel_color | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_get_pixel_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_new | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_new_with_params | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_read_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_scale_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_pixmap_set_colorspace | experimental | 0 | procedure | 0+ | none | none |
| sk_pngencoder_encode | experimental | 0 | procedure | 0+ | none | none |
| sk_region_cliperator_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_region_cliperator_done | experimental | 0 | procedure | 0+ | none | none |
| sk_region_cliperator_new | experimental | 0 | procedure | 0+ | none | none |
| sk_region_cliperator_next | experimental | 0 | procedure | 0+ | none | none |
| sk_region_cliperator_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_contains | experimental | 0 | procedure | 0+ | none | none |
| sk_region_contains_point | experimental | 0 | procedure | 0+ | none | none |
| sk_region_contains_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_region_get_boundary_path | experimental | 0 | procedure | 0+ | none | none |
| sk_region_get_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_region_intersects | experimental | 0 | procedure | 0+ | none | none |
| sk_region_intersects_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_is_complex | experimental | 0 | procedure | 0+ | none | none |
| sk_region_is_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_region_is_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_iterator_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_region_iterator_done | experimental | 0 | procedure | 0+ | none | none |
| sk_region_iterator_new | experimental | 0 | procedure | 0+ | none | none |
| sk_region_iterator_next | experimental | 0 | procedure | 0+ | none | none |
| sk_region_iterator_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_new | experimental | 0 | procedure | 0+ | none | none |
| sk_region_op | experimental | 0 | procedure | 0+ | none | none |
| sk_region_op_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_quick_contains | experimental | 0 | procedure | 0+ | none | none |
| sk_region_quick_reject | experimental | 0 | procedure | 0+ | none | none |
| sk_region_quick_reject_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_set_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_region_set_path | experimental | 0 | procedure | 0+ | none | none |
| sk_region_set_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_region_set_rects | experimental | 0 | procedure | 0+ | none | none |
| sk_region_set_region | experimental | 0 | procedure | 0+ | none | none |
| sk_region_spanerator_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_region_spanerator_new | experimental | 0 | procedure | 0+ | none | none |
| sk_region_spanerator_next | experimental | 0 | procedure | 0+ | none | none |
| sk_region_translate | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_contains | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_get_radii | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_get_rect | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_get_type | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_inset | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_is_valid | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_new | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_offset | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_outset | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_set_nine_patch | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_set_rect_radii | experimental | 0 | procedure | 0+ | none | none |
| sk_rrect_transform | experimental | 0 | procedure | 0+ | none | none |
| sk_rtree_factory_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_rtree_factory_new | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_child_from_index | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_child_name | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_children_size | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_uniform_byte_size | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_uniform_from_index | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_uniform_name | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_get_uniforms_size | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_color_filter | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_for_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_for_color_filter | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_for_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_make_shader | experimental | 0 | procedure | 0+ | none | none |
| sk_runtimeeffect_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_blend | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_blender | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_color | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_linear_gradient | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_linear_gradient_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_perlin_noise_fractal_noise | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_perlin_noise_turbulence | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_radial_gradient | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_radial_gradient_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_sweep_gradient | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_sweep_gradient_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_two_point_conical_gradient | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_new_two_point_conical_gradient_color4f | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_with_color_filter | experimental | 0 | procedure | 0+ | none | none |
| sk_shader_with_local_matrix | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_asset_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_destroy | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_duplicate | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_fork | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_get_length | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_get_position | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_has_length | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_has_position | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_is_at_end | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_move | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_peek | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_read | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_rewind | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_seek | experimental | 0 | procedure | 0+ | none | none |
| sk_stream_skip | experimental | 0 | procedure | 0+ | none | none |
| sk_string_destructor | experimental | 0 | procedure | 0+ | none | none |
| sk_string_get_c_str | experimental | 0 | procedure | 0+ | none | none |
| sk_string_get_size | experimental | 0 | procedure | 0+ | none | none |
| sk_string_new_empty | experimental | 0 | procedure | 0+ | none | none |
| sk_string_new_with_copy | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_get_canvas | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_get_props | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_new_image_snapshot | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_new_raster | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_new_raster_direct | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_peek_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_read_pixels | experimental | 0 | procedure | 0+ | none | none |
| sk_surface_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_surfaceprops_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_surfaceprops_get_flags | experimental | 0 | procedure | 0+ | none | none |
| sk_surfaceprops_get_pixel_geometry | experimental | 0 | procedure | 0+ | none | none |
| sk_surfaceprops_new | experimental | 0 | procedure | 0+ | none | none |
| sk_svgcanvas_create_with_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_text_utils_get_path | experimental | 0 | procedure | 0+ | none | none |
| sk_text_utils_get_pos_path | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_pos | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_pos_h | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_rsxform | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_text | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_text_pos | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_text_pos_h | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_alloc_run_text_rsxform | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_delete | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_make | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_builder_new | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_get_bounds | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_get_intercepts | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_get_unique_id | experimental | 0 | procedure | 0+ | none | none |
| sk_textblob_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_copy_table_data | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_count_glyphs | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_count_tables | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_create_default | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_create_from_data | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_create_from_file | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_create_from_name | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_create_from_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_family_name | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_font_slant | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_font_weight | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_font_width | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_kerning_pair_adjustments | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_post_script_name | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_table_data | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_table_size | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_table_tags | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_get_units_per_em | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_is_fixed_pitch | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_open_stream | experimental | 0 | procedure | 0+ | none | none |
| sk_typeface_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_version_get_increment | experimental | 0 | procedure | 0+ | none | none |
| sk_version_get_milestone | experimental | 0 | procedure | 0+ | none | none |
| sk_vertices_make_copy | experimental | 0 | procedure | 0+ | none | none |
| sk_vertices_unref | experimental | 0 | procedure | 0+ | none | none |
| sk_webpencoder_encode | experimental | 0 | procedure | 0+ | none | none |
| sk_wstream_bytes_written | experimental | 0 | procedure | 0+ | none | none |
| sk_wstream_flush | experimental | 0 | procedure | 0+ | none | none |
| sk_wstream_write | experimental | 0 | procedure | 0+ | none | none |
| skia-native-library | experimental | 0 | procedure | 0 | none | none |
| skia-native-procedure | experimental | 0 | procedure | 1 | none | none |
| text-encoding-utf8 | experimental | 0 | value | — | — | — |
| wrap-sk-codec-frame-info-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-codec-options-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-color4f-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-font-metrics-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-image-info-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-ipoint-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-irect-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-isize-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-jpeg-options-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-lattice-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-m44-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-matrix-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-pdf-datetime-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-pdf-metadata-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-png-options-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-point-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-point3-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-primaries-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-rect-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-rsxform-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-runtime-child-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-runtime-uniform-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-sampling-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-textblob-runbuffer-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-transfer-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-webp-options-type | experimental | 0 | procedure | 0+ | none | none |
| wrap-sk-xyz-type | experimental | 0 | procedure | 0+ | none | none |

## Updating the baseline

The validator and probe never rewrite expected snapshots. An intentional API change requires a separately reviewed baseline update, a generated-document diff, a release-review update and fresh runtime checks. Exact comparison flags additions as well as removals and changed arities/keywords.

### Reference

Racket reflection: `module->exports`, `dynamic-require`, `procedure-arity-mask`, and `procedure-keywords`. This baseline uses the actual expanded and instantiated modules, including aliases and syntax-backed constructors, rather than parsing a procedure definition to guess its signature.
