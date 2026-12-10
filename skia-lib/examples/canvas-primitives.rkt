#lang racket/base

;;;
;;; Canvas Primitives Example
;;;

;; Builds drawing pages for points, arcs, clip queries, and compositing layers.
;; This is an example-suite client of the project's drawing APIs, not library implementation.

;;;
;;; Imports and Exports
;;;

(require racket/file racket/path json "../main.rkt")

;;;
;;; Page Styling and Backend Panels
;;;

; blue : rgba?
;   Specifies the blue color used by this drawing.
(define blue (rgb 48 103 211))

; teal : rgba?
;   Specifies the teal color used by this drawing.
(define teal (rgb 14 149 142))

; orange : rgba?
;   Specifies the orange color used by this drawing.
(define orange (rgb 239 161 37))

; ink : rgba?
;   Specifies the ink color used by this drawing.
(define ink (rgb 32 52 78))

; query-trace : box?
;   Collects rendering observations for the example's generated report.
(define query-trace (box '()))

; label : canvas? string? real? real? [real?] -> void?
;   Draws a text label at the supplied baseline in local canvas coordinates.
(define (label c text x y [size 11])
  (with-skia ([f (make-font #:size size #:linear-metrics? #t #:subpixel? #t #:hinting 'none)]
              [p (make-paint #:color ink)]) (draw-simple-text! c text x y f p)))

; heading : canvas? string? string? -> void?
;   Draws the page heading and its explanatory subtitle.
(define (heading c title subtitle)
  (with-skia ([p (make-paint #:color teal)]) (draw-rect! c 0 0 34 2 p))
  (label c title 0 32 23) (label c subtitle 0 55 10))

; footer : canvas? exact-nonnegative-integer? -> void?
;   Adds the page identification beneath the example drawing.
(define (footer c n)
  (label c "RACKET / SKIA   |   CANVAS PRIMITIVES AND COMPOSITING LAYERS" 0 442 9)
  (label c (number->string n) 648 442 9))

; at : canvas? real? real? procedure? -> any/c
;   Runs a drawing callback at a translated origin and restores canvas state afterward.
(define (at c x y f)
  (with-canvas-state c (canvas-translate! c x y) (f c)))

; backend-panel : canvas? real? real? procedure? -> void?
;   Draws the backend panel comparison in the current canvas coordinate system.
(define (backend-panel c x y f)
  (if (eq? (canvas-annotation-backend c) 'svg)
      (draw-rasterized! c x y 300 112 f #:scale 2)
      (at c x y f)))

;;;
;;; Primitive Geometry
;;;

; points : canvas? -> void?
;   Draws round and square point sprites so cap-dependent geometry can be compared.
(define (points c)
  (with-skia ([p (make-paint #:color blue #:cap 'round #:stroke-width 14)]
              [q (make-paint #:color teal #:cap 'square #:stroke-width 14)])
    (draw-points! c '((20 28) (65 28) (110 28) (155 28) (200 28) (245 28)) p)
    (draw-points! c '((20 80) (65 80) (110 80) (155 80) (200 80) (245 80)) q)))

; lines : canvas? -> void?
;   Draws the lines comparison in the current canvas coordinate system.
(define (lines c)
  (with-skia ([p (make-paint #:color blue #:cap 'round #:stroke-width 5)]
              [q (make-paint #:color teal #:stroke-width 5)])
    (draw-points! c '((10 22) (80 42) (105 22) (175 42) (200 22) (270 42)) p #:mode 'lines)
    (draw-points! c '((10 96) (65 60) (130 96) (195 60) (270 96)) q #:mode 'polygon)))

; arcs : canvas? -> void?
;   Draws the arcs comparison in the current canvas coordinate system.
(define (arcs c)
  (with-skia ([p (make-paint #:color orange)]
              [q (make-paint #:color blue #:style 'stroke #:stroke-width 5 #:cap 'round)])
    (draw-arc! c 5 8 100 90 10 260 p #:use-center? #t)
    (draw-arc! c 150 8 120 90 -140 250 q)))

; rounded : canvas? -> void?
;   Draws the rounded comparison in the current canvas coordinate system.
(define (rounded c)
  (with-skia ([p (make-paint #:color teal)] [q (make-paint #:color orange)])
    (draw-rounded-rect! c (make-rounded-rect 0 12 125 88 #:radii '((0 0) (34 25) (12 12) (25 34))) p)
    (draw-double-rounded-rect! c (make-rounded-rect 155 12 130 88 #:radii 18)
                               (make-rounded-rect 170 27 100 58 #:radii 10) q)))

; geometry-page : canvas? -> void?
;   Draws the geometry page comparison in the current canvas coordinate system.
(define (geometry-page c)
  (heading c "Small primitives, explicit geometry"
    "Native points, independent line pairs, open polylines, arcs, and four-corner rounded rectangles.")
  (label c "01  Round and square point sprites" 0 86)
  (label c "02  Line pairs and an open polyline" 352 86)
  (with-output-label "point-sprites" (backend-panel c 0 99 points))
  (with-output-label "line-sets" (at c 352 99 lines))
  (label c "03  A filled sector and a stroked arc" 0 252)
  (label c "04  Asymmetric corners and a rounded frame" 352 252)
  (with-output-label "arcs" (at c 0 267 arcs))
  (with-output-label "rounded-rectangles" (at c 352 267 rounded))
  (label c "SVG: only point sprites are rasterized here (600 x 224). Other geometry remains vector."
    0 413 10)
  (footer c 1))

;;;
;;; Clip Queries
;;;

; clip-page : canvas? -> void?
;   Draws the clip page comparison in the current canvas coordinate system.
(define (clip-page c)
  (heading c "Clipping and coordinates can be queried"
    "Bounds are conservative rectangles. Quick rejection is not an exact hit-test or a paint-bounds calculation.")
  (label c "01  Rounded clip; draw-color! covers the clip" 0 86)
  (label c "02  Clip first, transform afterward" 352 86)
  (with-canvas-state c
    (canvas-translate! c 0 107)
    (canvas-clip-rounded-rect! c (make-rounded-rect 10 5 270 150 #:radii '((36 24) (12 12) (36 24)
      (12 12))) #:antialias? #t)
    (draw-color! c teal)
    (with-skia ([p (make-paint #:color blue)])
      (for ([x (in-range -40 340 42)]) (draw-rect! c x 0 18 170 p))))
  (with-canvas-state c
    (canvas-translate! c 352 107)
    (canvas-clip-rect! c 10 5 270 150)
    (define device (canvas-device-clip-bounds c))
    (canvas-translate! c 30 12)
    (define local (canvas-local-clip-bounds c))
    (define reject? (canvas-quick-reject? c 1000 1000 30 30))
    (set-box! query-trace
      (cons (hasheq 'backend (symbol->string (canvas-annotation-backend c))
                     'device (and device (vector->list device))
                     'local (and local (vector->list local)) 'far_rejected reject?) (unbox
                       query-trace)))
    (draw-color! c orange)
    (with-skia ([p (make-paint #:color blue)])
      (draw-arc! c -20 -20 210 210 0 280 p #:use-center? #t)))
  (label c "Device bounds do not move when the current transform changes." 0 295)
  (label c "Local bounds use the inverse transform and may be expanded conservatively." 0 324)
  (label c
    "Queries return immutable (x y width height) vectors, or #f when no bounds are available." 0 353
    10)
  (label c "Native device units differ: PDF uses its raster scale; SVG uses its own device grid." 0
    382 10)
  (label c "The query trace records each backend separately. No automatic culling is installed." 0
    413 10)
  (footer c 2))

;;;
;;; Compositing Layers
;;;

; pair : canvas? [real?] -> void?
;   Draws the pair comparison in the current canvas coordinate system.
(define (pair c [alpha 255])
  (with-skia ([p (make-paint #:color (rgba 48 103 211 alpha))]
              [q (make-paint #:color (rgba 239 161 37 alpha))])
    (draw-rounded-rect! c 8 10 220 90 15 15 p)
    (draw-circle! c 230 60 46 q)))

; group : canvas? -> void?
;   Draws the group comparison in the current canvas coordinate system.
(define (group c)
  (with-skia ([p (make-paint #:color (rgba 0 0 0 128))])
    (with-canvas-layer c #:paint p (pair c))))

; filtered : canvas? -> void?
;   Draws the filtered comparison in the current canvas coordinate system.
(define (filtered c)
  (with-skia ([f (make-blur-image-filter 3 3)] [p (make-paint #:image-filter f)])
    (with-canvas-layer c #:bounds '(0 0 300 112) #:paint p
      ;; Leave space for the 3-sigma blur inside the explicit SVG panel too.
      (with-canvas-state c
        (canvas-translate! c 10 5)
        (canvas-scale! c 0.9 0.9)
        (pair c)))))

; hint : canvas? -> void?
;   Draws the hint comparison in the current canvas coordinate system.
(define (hint c)
  (with-skia ([p (make-paint #:color teal)] [border (make-paint #:color ink #:style 'stroke
    #:stroke-width 1.5)])
    (with-canvas-layer c #:bounds '(90 25 90 55)
      (draw-rounded-rect! c 12 16 266 80 12 12 p))
    ;; The pinned unfiltered path can restrict content to these bounds.
    (draw-rect! c 90 25 90 55 border)))

; layer-page : canvas? -> void?
;   Draws the layer page comparison in the current canvas coordinate system.
(define (layer-page c)
  (heading c "Group opacity is not per-object opacity"
    "A layer composites on restore. Its paint applies once to the completed group, not to each primitive.")
  (label c "01  Half opacity on each object" 0 86)
  (label c "02  Half opacity on the completed group" 352 86)
  (with-output-label "per-object-opacity" (at c 0 102 (lambda (cc) (pair cc 128))))
  (with-output-label "group-opacity" (backend-panel c 352 102 group))
  (label c "03  Blur applied to a layer" 0 252)
  (label c "04  Native bounds may limit layer content" 352 252)
  (with-output-label "filtered-layer" (backend-panel c 0 267 filtered))
  (with-output-label "bounds-hint" (backend-panel c 352 267 hint))
  (label c
    "PDF receives native layers. SVG explicitly rasterizes three 600 x 224 panels; labels remain vector." 0 413 10)
  (footer c 3))

;;;
;;; Query Report Export
;;;

; write-json-file : path-string? any/c -> void?
;   Writes the report data as JSON, replacing an existing report file.
(define (write-json-file f value)
  (call-with-output-file f (lambda (o) (write-json value o) (newline o)) #:exists 'replace))

;;;
;;; Command-Line Entry Point
;;;

(module+ main

  ; args : vector?
  ;   Retains the command-line argument vector used to select output paths.
  (define args (current-command-line-arguments))
  (when (> (vector-length args) 1) (error 'canvas-primitives "expected an optional output prefix"))

  ; prefix : path-string?
  ;   Selects the destination used by this example's output.
  (define prefix (if (zero? (vector-length args)) "output/canvas-primitives-0.30" (vector-ref args
    0)))

  ; file : any/c -> string?
  ;   Appends an output suffix to the selected filename prefix.
  (define (file suffix) (string-append prefix suffix))
  (make-directory* (or (path-only (string->path prefix)) (current-directory)))

  ; registry : list?
  ;   Keeps the shared scene/page order used by the exported documents and raster references.
  (define registry (list (cons "geometry" geometry-page) (cons "clips" clip-page) (cons "layers"
    layer-page)))

  ; pages : list?
  ;   Collects output-page descriptions in document order.
  (define pages (map (lambda (entry) (make-output-page 720 500 (cdr entry) #:margins 24 #:background
    'white)) registry))

  ; report : output-audit-report?
  ;   Retains the export audit report for the generated metadata file.
  (define report (save-output/audit pages (file ".pdf") 'pdf #:policy 'error #:exists 'replace
    #:title "Canvas primitives and layers"))
  (write-json-file (file ".pdf.audit.json") (output-audit-report->jsexpr report))
  (for ([entry (in-list registry)] [p (in-list pages)])
    (define stem (string-append "." (car entry)))
    (define r (save-output/audit p (file (string-append stem ".svg")) 'svg #:policy 'error #:exists
      'replace #:id-prefix (car entry)))
    (write-json-file (file (string-append stem ".audit.json")) (output-audit-report->jsexpr r))
    (with-skia ([im (output-page->image p #:dpi 144)])
      (save-image im (file (string-append stem ".reference.png")) 'png #:exists 'replace)))
  (write-json-file (file ".queries.json") (reverse (unbox query-trace)))

  ; base : string?
  ;   Escapes the output prefix for links in the generated HTML report.
  (define base (path->string (file-name-from-path prefix)))
  (call-with-output-file (file ".review.html")
    (lambda (o)
      (display
        "<!doctype html><meta charset=\"utf-8\"><title>Canvas primitives review</title><style>body{font:16px system-ui;margin:24px;background:#edf0f4;color:#20344e}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-bottom:32px}img{width:100%;background:white}figure{margin:0}@media(max-width:850px){.pair{grid-template-columns:1fr}}</style><h1>Canvas primitives and scoped layers</h1>" o)
      (fprintf o
        "<p><a href=\"~a.pdf\">Actual PDF</a> | <a href=\"~a.pdf.audit.json\">PDF audit</a> | <a href=\"~a.queries.json\">Clip queries</a></p>" base base base)
      (display
        "<p>Left: actual SVG. Right: independent raster reference, not a PDF/SVG rasterization. Check group opacity and clip restoration as well as appearance.</p>" o)
      (for ([entry (in-list registry)])
        (define name (car entry))
        (fprintf o
          "<h2>~a</h2><p><a href=\"~a.~a.audit.json\">Audit report</a></p><div class=\"pair\"><figure><figcaption>Actual SVG</figcaption><img src=\"~a.~a.svg\"></figure><figure><figcaption>Independent raster reference</figcaption><img src=\"~a.~a.reference.png\"></figure></div>" name base name base name base name)))
    #:exists 'replace)
  (printf "Wrote ~a.pdf; 3 SVGs/references; 4 audit reports; clip-query trace; review HTML\n" prefix))
