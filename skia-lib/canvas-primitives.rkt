#lang racket/base

;;;
;;; Canvas Primitives and Layers
;;;

;; Draws points, arcs, rounded rectangles, and colors and manages canvas clips and layers.
;; This public drawing layer adds validated native primitives and scoped compositing to the core
;; canvas interface.

;;;
;;; Imports and Exports
;;;

(require ffi/unsafe racket/list racket/vector
         "color.rkt" "private/core.rkt" "private/native.rkt" "private/types.rkt"
         "private/check.rkt" "private/lifetime.rkt" "private/path-matrix.rkt"
         (submod "private/core.rkt" canvas-primitive-internals))
(provide rounded-rect? make-rounded-rect rounded-rect-bounds rounded-rect-radii
         draw-point! draw-points! draw-arc! draw-rounded-rect! draw-double-rounded-rect! draw-color!
         canvas-clip-rounded-rect! canvas-local-clip-bounds canvas-device-clip-bounds
         canvas-clip-empty? canvas-clip-rect? canvas-quick-reject?
         canvas-save-layer! call-with-canvas-layer with-canvas-layer)

;;;
;;; Rounded-Rectangle Values and Native Conversion
;;;

;; Pure immutable specifications; native normalization happens on submission.
;; No SkRRect pointer or native resource is retained by these values.
(struct rounded-rect (bounds radii) #:transparent #:constructor-name make-rounded-rect-record)
;; A rounded-rect is an immutable specification, not an allocated SkRRect.
;;  - bounds  immutable vector  Local x, y, width, and height, in that order;
;;                              extents are nonnegative drawing scalars.
;;  - radii   immutable vector  Four immutable (rx, ry) vectors, ordered top-left,
;;                              top-right, bottom-right, bottom-left; each radius
;;                              is a nonnegative drawing scalar.
;; The specification preserves requested radii. Native normalization may reduce
;; overlapping radii when the rectangle is submitted or explicitly normalized.

; sequence-list : symbol? (or/c list? vector?) [(or/c list? #f) any/c list?] -> list?
;   Normalizes ordered coordinate sequences to lists.
(define (sequence-list who v [form #f] [argument #f] [details '()])
  (cond [(list? v) v] [(vector? v) (vector->list v)]
        [else (raise-call-argument-error who "list? or vector?" v form argument details)]))

; rectangle-spec : symbol? any/c -> sk-rect?
;   Validates a four-element x/y/width/height rectangle and converts it to native edges.
(define (rectangle-spec who v)
  (define xs (sequence-list who v))
  (unless (= (length xs) 4)
    (raise-argument-error who "four-element (x y width height) list/vector" v))
  (apply rect who xs))

; rect-values : sk-rect? -> vector?
;   Copies native rectangle edges into an immutable x/y/width/height vector.
(define (rect-values r)
  (vector-immutable (sk-rect-left r) (sk-rect-top r)
                    (- (sk-rect-right r) (sk-rect-left r))
                    (- (sk-rect-bottom r) (sk-rect-top r))))

; make-rounded-rect : real? real? (and/c real? (>=/c 0)) (and/c real? (>=/c 0)) [#:radii (or/c real?
;   list? vector?)] -> rounded-rect?
;   Returns a copied specification.
(define (make-rounded-rect x y width height #:radii [radii 0])
  (define who 'make-rounded-rect)
  (define rr (rect who x y width height))
  (define rs
    (if (real? radii)
        (let ([v (nonnegative-scalar who radii)]) (make-list 4 (list v v)))
        (let ([xs (sequence-list who radii)])
          (unless (= (length xs) 4)
            (raise-argument-error who "nonnegative radius or four (rx ry) pairs: TL TR BR BL" radii))
          (for/list ([pair (in-list xs)])
            (define xy (sequence-list who pair))
            (unless (= (length xy) 2)
              (raise-argument-error who "two-element corner radius pair" pair))
            (map (lambda (v) (nonnegative-scalar who v)) xy)))))
  (make-rounded-rect-record (rect-values rr)
                            (vector->immutable-vector
                             (list->vector (map (lambda (xy) (apply vector-immutable xy)) rs)))))

; check-rounded-rect : symbol? any/c [(or/c list? #f) any/c] -> void?
;   Requires a rounded-rectangle value before native conversion.
(define (check-rounded-rect who rr [form #f] [argument #f])
  (unless (rounded-rect? rr) (raise-call-argument-error who "rounded-rect?" rr form argument)))

; call-with-rrect : symbol? rounded-rect? procedure? -> any/c
;   Lends a temporary native rounded rectangle and retains its corner-radius buffer through the
;   call.
(define (call-with-rrect who rr proc)
  (define bounds (rectangle-spec who (rounded-rect-bounds rr)))
  (define radii (malloc 32 'atomic))
  (for* ([i (in-range 4)] [j (in-range 2)])
    (ptr-set! radii _float (+ (* i 2) j) (vector-ref (vector-ref (rounded-rect-radii rr) i) j)))
  (call-with-native-temporary
   who 'rrect sk_rrect_new sk_rrect_delete
   (lambda (rp)
     (sk_rrect_set_rect_radii rp bounds radii)
     (begin0 (proc rp) (void/reference-sink radii bounds rr)))))


;;;
;;; Points and Basic Canvas Drawing
;;;

; point-modes : (hash/c symbol? exact-nonnegative-integer?)
;   Maps public point-drawing modes to their native ABI enumeration.
(define point-modes (hasheq 'points 0 'lines 1 'polygon 2))

; checked-points : symbol? any/c symbol? list? -> list?
;   Checks point shape, native coordinate ranges, pair counts, and expanded polygon buffer budgets.
(define (checked-points who points mode form)
  (define xs (sequence-list who points form 'points))
  (define n (length xs))
  (define submitted (if (eq? mode 'polygon) (* 2 (max 0 (sub1 n))) n))
  (define budget-count (max n submitted))
  (unless (and (<= budget-count #x7fffffff)
               (<= (* budget-count 8) (current-skia-byte-limit)))
    (raise-call-arguments-error who "point buffer exceeds native count or current-skia-byte-limit"
                                form 'points "count" n "submitted count" submitted
                                "required bytes" (* budget-count 8)))
  (when (and (eq? mode 'lines) (odd? n))
    (raise-call-arguments-error who "'lines requires an even point count (independent pairs)"
                                form 'points "count" n))
  (for/list ([point (in-list xs)] [i (in-naturals)])
    (define details (list "point index (0-based)" i))
    (define xy (sequence-list who point form 'points details))
    (unless (= (length xy) 2)
      (raise-call-argument-error who "two-element point list/vector" point form 'points details))
    (for/list ([value (in-list xy)] [coordinate (in-list '(x y))])
      (scalar who value form 'points (append details (list "coordinate" coordinate))))))

; draw-point! : canvas? real? real? paint? -> void?
;   Draws a point using the paint's stroke width and cap.
(define (draw-point! c x y paint)
  (define who 'draw-point!)
  (define form '(draw-point! canvas x y paint))
  (define fx (scalar who x form 'x))
  (define fy (scalar who y form 'y))
  (call-on-canvas who c (list (paint-h who paint form))
                  (lambda (cp pp) (sk_canvas_draw_point cp fx fy pp)) form))

; draw-points! : canvas? (or/c list? vector?) paint? [#:mode (or/c 'points 'lines 'polygon)] -> void?
;   Draws a list or vector of two-coordinate point lists or vectors.
(define (draw-points! c points paint #:mode [mode 'points])
  (define who 'draw-points!)
  (define form '(draw-points! canvas points paint #:mode mode))
  (define requested-mode (choice who mode point-modes form '#:mode))
  (define source (checked-points who points mode form))
  ;; Point-mode polygons are independent capped segments, not joined paths.
  ;; The pinned SVG writer joins mode-2 vertices, so submit explicit line pairs
  ;; on every backend (and in recordings) to preserve the specified semantics.
  (define xy
    (if (and (eq? mode 'polygon) (pair? source))
        (append* (for/list ([a (in-list source)] [b (in-list (cdr source))]) (list a b)))
        source))
  (define m (if (eq? mode 'polygon) 1 requested-mode))
  (define n (if (and (eq? mode 'polygon) (= (length source) 1)) 0 (length xy)))
  (call-on-canvas
   who c (list (paint-h who paint form))
   (lambda (cp pp)
     ;; A zero-sized set still validates both live, same-thread resources.
     (unless (zero? n)
       (define data (malloc (* n 8) 'atomic))
       (for ([p (in-list xy)] [i (in-naturals)])
         (ptr-set! data _float (* i 2) (car p))
         (ptr-set! data _float (add1 (* i 2)) (cadr p)))
       (sk_canvas_draw_points cp m n data pp)
       (void/reference-sink data xy)))
   form)
  (void))

; draw-arc! : canvas? real? real? (and/c real? (>=/c 0)) (and/c real? (>=/c 0)) real? real? paint?
;   [#:use-center? boolean?] -> void?
;   Draws an arc of the oval bounds.
(define (draw-arc! c x y width height start sweep paint #:use-center? [use-center? #f])
  (define who 'draw-arc!)
  (define form '(draw-arc! canvas x y width height start sweep paint #:use-center? use-center?))
  (define bounds (rect who x y width height form))
  (define a (scalar who start form 'start))
  (define b (scalar who sweep form 'sweep))
  (boolean who use-center? form '#:use-center?)
  (call-on-canvas who c (list (paint-h who paint form))
                  (lambda (cp pp) (sk_canvas_draw_arc cp bounds a b use-center? pp)) form))

; draw-rounded-rect! : canvas? rounded-rect? paint? -> void?
; draw-rounded-rect! : canvas? real? real? (and/c real? (>=/c 0)) (and/c real? (>=/c 0))
;   (and/c real? (>=/c 0)) (and/c real? (>=/c 0)) paint? -> void?
;   Draws a rounded-rectangle value or coordinates with shared horizontal and vertical corner radii.
(define draw-rounded-rect!
  (case-lambda
    [(canvas shape paint)
     (define who 'draw-rounded-rect!)
     (define form '(draw-rounded-rect! canvas shape paint))
     (check-rounded-rect who shape form 'shape)
     (call-on-canvas who canvas (list (paint-h who paint form))
       (lambda (cp pp)
         (call-with-rrect who shape (lambda (rp) (sk_canvas_draw_rrect cp rp pp)))) form)]
    [(canvas x y width height radius-x radius-y paint)
     (define who 'draw-rounded-rect!)
     (define form '(draw-rounded-rect! canvas x y width height radius-x radius-y paint))
     (define bounds (rect who x y width height form))
     (define rx (nonnegative-scalar who radius-x form 'radius-x))
     (define ry (nonnegative-scalar who radius-y form 'radius-y))
     (call-on-canvas who canvas (list (paint-h who paint form))
       (lambda (cp pp) (sk_canvas_draw_round_rect cp bounds rx ry pp)) form)]))

; draw-double-rounded-rect! : canvas? rounded-rect? rounded-rect? paint? -> void?
;   Draws the outer rounded rectangle with the inner shape removed.
(define (draw-double-rounded-rect! c outer inner paint)
  (define who 'draw-double-rounded-rect!)
  (define form '(draw-double-rounded-rect! canvas outer inner paint))
  (check-rounded-rect who outer form 'outer)
  (check-rounded-rect who inner form 'inner)
  (define ib (rectangle-spec who (rounded-rect-bounds inner)))
  (call-on-canvas
   who c (list (paint-h who paint form))
   (lambda (cp pp)
     (call-with-rrect
      who outer
      (lambda (op)
        (cond
          [(or (zero? (vector-ref (rounded-rect-bounds inner) 2))
               (zero? (vector-ref (rounded-rect-bounds inner) 3)))
           (sk_canvas_draw_rrect cp op pp)]
          [else
           ;; Sufficient, deliberately conservative containment test. Skia says
           ;; a non-contained inner shape has undefined drawing behavior.
           (unless (sk_rrect_contains op ib)
             (raise-call-arguments-error
              who "inner bounding rectangle must fit wholly inside outer rounded shape"
                                    form '(outer inner)
                                    "inner bounds" (rounded-rect-bounds inner)))
           (call-with-rrect who inner (lambda (ip) (sk_canvas_draw_drrect cp op ip pp)))]))))
   form)
  (void))

; draw-color! : canvas? color? [#:blend-mode (or/c 'clear 'src 'dst 'src-over 'dst-over 'src-in
;   'dst-in 'src-out 'dst-out 'src-atop 'dst-atop 'xor 'plus 'modulate 'screen 'overlay 'darken
;   'lighten 'color-dodge 'color-burn 'hard-light 'soft-light 'difference 'exclusion 'multiply 'hue
;   'saturation 'color 'luminosity)] -> void?
;   Blends the color across the current device clip, independently of the current local transform.
(define (draw-color! c color #:blend-mode [mode 'src-over])
  (define form '(draw-color! canvas color #:blend-mode mode))
  (unless (color? color)
    (raise-call-argument-error 'draw-color! "color?" color form 'color))
  (define argb (color->argb color))
  (define m (choice 'draw-color! mode blend-values form '#:blend-mode))
  (unless (canvas? c)
    (raise-call-argument-error 'draw-color! "canvas?" c form 'canvas))
  ;; The color covers the device clip, independent of the local transform.
  ;; SkSVGDevice implements drawPaint as a transformed device-sized rect; reset
  ;; only the matrix while keeping the existing device-space clip intact.
  (call-with-canvas-state
   c (lambda ()
       (canvas-reset-transform! c)
       (call-on-canvas 'draw-color! c '() (lambda (cp) (sk_canvas_draw_color cp argb m))))))

;;;
;;; Canvas Clipping and Bounds Queries
;;;

; canvas-clip-rounded-rect! : canvas? rounded-rect? [#:operation (or/c 'intersect 'difference)]
;   [#:antialias? boolean?] -> void?
;   Combines the current clip with the native-normalized rounded boundary in local coordinates.
(define (canvas-clip-rounded-rect! c rr #:operation [operation 'intersect]
                                   #:antialias? [aa? #f])
  (define who 'canvas-clip-rounded-rect!)
  (check-rounded-rect who rr)
  (define op (choice who operation clip-values))
  (boolean who aa?)
  (call-on-canvas
   who c '()
   (lambda (cp)
     (call-with-rrect
      who rr
      (lambda (rp)
        (with-skia ([shape (make-path)])
          (call-with-owned who (list (path-h who shape))
                           (lambda (pp) (sk_path_add_rrect pp rp 0)))
          ;; SkSVGDevice's direct RRect clip writes only one rx/ry pair. Rebuild
          ;; the normalized verbs so SkClipStack retains a general path instead
          ;; of the special RRect tag. This also survives recording/replay.
          (with-skia ([plain (make-path (path->commands shape))])
            (call-with-owned
             who (list (path-h who plain))
             (lambda (pp) (sk_canvas_clip_path_with_operation cp pp op aa?))))))))))

;; Query rectangles are detached values. Local bounds may be conservatively
;; expanded; device bounds are integral and do not follow the current CTM.

; canvas-local-clip-bounds : canvas? -> (or/c #f (and/c (vector/c real? real? real? real?)
;   immutable?))
;   Returns detached conservative clip bounds in current local coordinates, or #f when native
;   bounds are unavailable.
(define (canvas-local-clip-bounds c)
  (define bounds (make-sk-rect 0.0 0.0 0.0 0.0))
  (call-on-canvas 'canvas-local-clip-bounds c '()
    (lambda (cp) (and (sk_canvas_get_local_clip_bounds cp bounds) (rect-values bounds)))))

; canvas-device-clip-bounds : canvas? -> (or/c #f (and/c (vector/c exact-integer? exact-integer?
;   exact-integer? exact-integer?) immutable?))
;   Returns detached integer clip bounds in device coordinates, or #f when native bounds are
;   unavailable.
(define (canvas-device-clip-bounds c)
  (define bounds (make-sk-irect 0 0 0 0))
  (call-on-canvas 'canvas-device-clip-bounds c '()
    (lambda (cp)
      (and (sk_canvas_get_device_clip_bounds cp bounds)
           (vector-immutable (sk-irect-left bounds) (sk-irect-top bounds)
                             (- (sk-irect-right bounds) (sk-irect-left bounds))
                             (- (sk-irect-bottom bounds) (sk-irect-top bounds)))))))

; canvas-clip-empty? : canvas? -> boolean?
;   Reports whether the current clip is empty.
(define (canvas-clip-empty? c)
  (call-on-canvas 'canvas-clip-empty? c '() sk_canvas_is_clip_empty))

; canvas-clip-rect? : canvas? -> boolean?
;   Reports whether the current clip is represented as a nonempty rectangle.
(define (canvas-clip-rect? c)
  (call-on-canvas 'canvas-clip-rect? c '() sk_canvas_is_clip_rect))

; canvas-quick-reject? : canvas? real? real? (and/c real? (>=/c 0)) (and/c real? (>=/c 0)) ->
;   boolean?
;   Returns #t when the transformed local rectangle can be rejected against the current clip.
(define (canvas-quick-reject? c x y width height)
  (define bounds (rect 'canvas-quick-reject? x y width height))
  (call-on-canvas 'canvas-quick-reject? c '() (lambda (cp) (sk_canvas_quick_reject cp bounds))))


;;;
;;; Compositing Layer Scopes
;;;

; layer-arguments : symbol? any/c any/c -> (values any/c any/c)
;   Converts optional layer bounds and paint to a native rectangle and managed handle.
(define (layer-arguments who bounds paint)
  (values (and bounds (rectangle-spec who bounds)) (and paint (paint-h who paint))))

; save-layer/checked : symbol? canvas? any/c any/c -> exact-positive-integer?
;   Saves a native layer while holding the canvas and any supplied paint handle.
(define (save-layer/checked who c bounds ph)
  (call-on-canvas who c (if ph (list ph) '())
    (lambda (cp . ps) (sk_canvas_save_layer cp bounds (and ph (car ps))))))

; canvas-save-layer! : canvas? [#:bounds (or/c #f list? vector?)] [#:paint (or/c paint? #f)] ->
;   exact-positive-integer?
;   Saves a layer and returns the save count from before the push.
(define (canvas-save-layer! c #:bounds [bounds #f] #:paint [paint #f])
  (define-values (b ph) (layer-arguments 'canvas-save-layer! bounds paint))
  (save-layer/checked 'canvas-save-layer! c b ph))

; call-with-canvas-layer : canvas? (-> any) [#:bounds (or/c #f list? vector?)] [#:paint (or/c paint?
;   #f)] -> any
;   Calls a zero-argument function inside a layer, preserving its return values.
(define (call-with-canvas-layer c thunk #:bounds [bounds #f] #:paint [paint #f])
  (define who 'call-with-canvas-layer)
  (define owner (canvas-owner who c))
  (unless (and (procedure? thunk) (procedure-arity-includes? thunk 0))
    (raise-argument-error who "procedure accepting zero arguments" thunk))
  (define-values (b ph) (layer-arguments who bounds paint))
  (define old-count #f)
  (call-with-continuation-barrier
   (lambda ()
     (dynamic-wind
       (lambda ()
         (parameterize-break #f
           (set! old-count (save-layer/checked who c b ph))
           (set-owner-floors! owner (cons (add1 old-count) (owner-floors owner)))))
       thunk
       (lambda ()
         (parameterize-break #f
           ;; Restore composites even after a raised value/escape. This is state
           ;; cleanup, not pixel rollback. Enclosing document helpers may abort.
           (dynamic-wind
             void
             (lambda ()
               (unless (skia-closed? c)
                 (call-on-canvas who c '()
                   (lambda (cp) (sk_canvas_restore_to_count cp old-count)))))
             (lambda () (set-owner-floors! owner (cdr (owner-floors owner)))))))))))

; with-canvas-layer : syntax (canvas [#:bounds rectangle] [#:paint paint] body ...)
;   Runs body forms in a compositing layer and restores the prior canvas state on exit.
(define-syntax with-canvas-layer
  (syntax-rules ()
    [(_ c #:bounds b #:paint p body ...)
     (call-with-canvas-layer c (lambda () body ...) #:bounds b #:paint p)]
    [(_ c #:paint p #:bounds b body ...)
     (call-with-canvas-layer c (lambda () body ...) #:bounds b #:paint p)]
    [(_ c #:bounds b body ...)
     (call-with-canvas-layer c (lambda () body ...) #:bounds b)]
    [(_ c #:paint p body ...)
     (call-with-canvas-layer c (lambda () body ...) #:paint p)]
    [(_ c body ...) (call-with-canvas-layer c (lambda () body ...))]))
