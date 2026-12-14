#lang racket/base

;;;
;;; CPU Drawing Workloads
;;;

;; Each timed operation uses public bindings from the adjacent package. The reference
;; surface has identical pixels but comes through the general image-info constructor.

(require "../skia-lib/main.rkt" "../skia-lib/dc.rkt" (only-in racket/class send) file/sha1)
(provide case-names run-case)

; case-names : (listof symbol?)
;   Gives the stable workload order for fixture version 1.
(define case-names
  '(rect circle oval point line path gradient-rect big-fill batch-lines replay-lines
    record-lines mixed-frame dc-bars audited-frame))

; segments : vector?
;   Supplies 256 independent opaque strokes as consecutive endpoint pairs.
(define segments
  (for*/vector ([i (in-range 256)] [end? (in-list '(#f #t))])
    (define x (+ 4.0 (* 15.0 (modulo i 16))))
    (define y (+ 4.0 (* 15.0 (quotient i 16))))
    (if end? (vector (+ 8.0 x) (+ 5.0 y)) (vector x y))))

; lines! : canvas? paint? -> void?
;   Draws one grid with independent calls, also used to verify batch and replay.
(define (lines! c p)
  (for ([i (in-range 0 512 2)])
    (define a (vector-ref segments i))
    (define b (vector-ref segments (add1 i)))
    (draw-line! c (vector-ref a 0) (vector-ref a 1) (vector-ref b 0) (vector-ref b 1) p)))

; frame! : canvas? paint? paint? paint? paint? skia-path? -> void?
;   Composes 242 draws on a freshly cleared, clipped and translated chart.
(define (frame! c p aa translucent gradient path)
  (canvas-clear! c 'white)
  (with-canvas-state c
    (canvas-clip-rect! c 8 8 240 240)
    (canvas-translate! c 4.5 3.25)
    (for ([i (in-range 32)]) (draw-line! c 0 (* i 8) 250 (* i 8) translucent))
    (for ([i (in-range 64)])
      (define h (+ 5 (modulo (* 37 i) 180)))
      (draw-rect! c (* 4 i) (- 234 h) 3 h p))
    (for ([i (in-range 128)]) (draw-circle! c (* 2 i) (+ 20 (modulo (* 17 i) 130)) 3 aa))
    (for ([i (in-range 16)]) (draw-oval! c (* 14 i) 143 37 32 translucent))
    (draw-rect! c 12 235 220 9 gradient)
    (draw-path! c path p)))

; check-pixels : symbol? surface? bytes? -> string?
;   Compares canonical pixels, rejecting blank renders and reporting the first discrepancy.
(define (check-pixels name expected b)
  (define a (surface->rgba-bytes expected))
  (unless (= (bytes-length a) (bytes-length b)) (error name "unexpected pixel count"))
  (unless (bytes=? a b)
    (define i (for/first ([v (in-bytes a)] [w (in-bytes b)] [i (in-naturals)] #:unless (= v w)) i))
    (define k (- i (modulo i 4)))
    (error name "pixel (~a,~a) expected ~s, got ~s"
           (modulo (quotient k 4) 256) (quotient k 1024)
           (subbytes a k (+ k 4)) (subbytes b k (+ k 4))))
  (unless (for/or ([v (in-bytes b)]) (< v 255)) (error name "empty render"))
  (bytes->hex-string (sha256-bytes b)))

; dc-bars : boolean? procedure? -> hash?
;   Times a persistent DC and checks it against independently drawn opaque Skia rectangles.
(define (dc-bars quick? sample)
  (define n (if quick? 1 32))
  (define (height i) (+ 5 (modulo (* 37 i) 180)))
  (with-skia ([r (make-surface-from-info (make-image-info 256 256) #:background 'white)]
              [p (make-paint #:color 'blue #:antialias? #f)])
    (define ref (surface-canvas r))
    (for ([i (in-range 64)])
      (draw-rect! ref (* 4 i) (- 234 (height i)) 3 (height i) p))
    (call-with-skia-dc 256 256 #:smoothing 'unsmoothed
      (lambda (dc)
        (send dc set-pen "black" 1 'transparent)
        (send dc set-brush "blue" 'solid)
        (define (work)
          (for ([j (in-range n)])
            (send dc clear)
            (for ([i (in-range 64)])
              (send dc draw-rectangle (* 4 i) (- 234 (height i)) 3 (height i)))))
        (define (verify _)
          (hasheq 'rgba_sha256 (check-pixels 'dc-bars r (send dc get-rgba-bytes))))
        (hash-set* (sample void work verify)
                   'id "dc-bars" 'unit "frame" 'units n 'draw_calls (* 64 n))))))

; run-case : symbol? boolean? procedure? -> hash?
;   Provides reset, work and verification thunks to the sampler within the fixture lifetime.
(define (run-case name quick? sample)
  (if (eq? name 'dc-bars) (dc-bars quick? sample) (canvas-case name quick? sample)))

; canvas-case : symbol? boolean? procedure? -> hash?
;   Times one canvas workload and builds an independent reference before warmup.
(define (canvas-case name quick? sample)
  (define-values (unit n)
    (case name
      [(line batch-lines replay-lines) (values "segment" (if quick? 256 32768))]
      [(record-lines) (values "picture" (if quick? 1 32))]
      [(mixed-frame) (values "frame" (if quick? 1 128))]
      [(audited-frame) (values "page" (if quick? 1 32))]
      [else (values "draw" (if quick? 256 (if (eq? name 'big-fill) 4096 32768)))]))
  (define calls
    (case name
      [(batch-lines replay-lines) (quotient n 256)]
      [(record-lines) (* 256 n)]
      [(mixed-frame) (* 242 n)]
      [else n]))
  (with-skia ([s (make-surface 256 256)]
              [r (make-surface-from-info (make-image-info 256 256))]
              [p (make-paint #:color 'blue #:antialias? #f #:stroke-width 1.0)]
              [aa (make-paint #:color 'blue #:antialias? #t #:stroke-width 1.0)]
              [alpha (make-paint #:color (rgba 200 30 55 112))]
              [shader (make-linear-gradient-shader 0 0 256 256 '(red blue))]
              [gradient (make-paint #:shader shader #:antialias? #f)]
              [path (make-path)]
              [picture (call-with-picture 256 256 (lambda (c) (lines! c p)))])
    (define c (surface-canvas s))
    (define ref (surface-canvas r))
    (path-move-to! path 10.0 10.0)
    (path-line-to! path 12.0 10.0)
    (path-line-to! path 16.0 14.0)
    (path-close! path)
    (define callbacks 0)
    (define page
      (make-output-page 64 64
        (lambda (target)
          (draw-rasterized! target 0 0 64 64
            (lambda (rc)
              (set! callbacks (add1 callbacks))
              (draw-rect! rc 4 4 40 30 gradient))
            #:scale 1))))
    (define (record) (call-with-picture 256 256 (lambda (rc) (lines! rc p))))
    (define (draw target reference?)
      (case name
        [(rect) (for ([i (in-range n)]) (draw-rect! target (bitwise-and i 127) 16 5 5 p))]
        [(gradient-rect)
         (for ([i (in-range n)]) (draw-rect! target (bitwise-and i 127) 16 5 5 gradient))]
        [(big-fill) (for ([i (in-range n)]) (draw-rect! target 0 0 256 256 p))]
        [(circle) (for ([i (in-range n)]) (draw-circle! target (+ 5 (bitwise-and i 127)) 64 3 aa))]
        [(oval) (for ([i (in-range n)]) (draw-oval! target (bitwise-and i 127) 16 7 4 aa))]
        [(point) (for ([i (in-range n)]) (draw-point! target (bitwise-and i 127) 16 p))]
        [(path) (for ([i (in-range n)]) (draw-path! target path p))]
        [(mixed-frame)
         (for ([i (in-range n)]) (frame! target p aa alpha gradient path))]
        [(line batch-lines replay-lines)
         (for ([i (in-range (quotient n 256))])
           (case (if reference? 'line name)
             [(line) (lines! target p)]
             [(batch-lines) (draw-points! target segments p #:mode 'lines)]
             [(replay-lines) (draw-picture! target picture)]))]
        [(record-lines)
         (if reference?
             (lines! target p)
             (begin
               (for ([i (in-range (sub1 n))]) (skia-close! (record)))
               (record)))]
        [(audited-frame)
         (for/last ([i (in-range n)])
           (define-values (bs report) (output->bytes/audit page 'svg #:policy 'report))
           (cons bs report))]))
    (define audit? (eq? name 'audited-frame))
    (canvas-clear! ref 'white)
    (unless audit? (draw ref #t))
    (define (reset!)
      (canvas-clear! c 'white)
      (set! callbacks 0))
    (define (verify result)
      (cond
        [audit?
         (unless (and (= callbacks n) (regexp-match? #rx#"<image" (car result))
                      (for/or ([e (in-list (output-audit-report-events (cdr result)))])
                        (eq? (output-audit-event-feature e) 'raster-group)))
           (error name "incorrect callbacks, document or audit report"))
         (hasheq 'callbacks callbacks 'feature "raster-group" 'embedded_image #t)]
        [else
         (when (eq? name 'record-lines)
           (with-skia ([last-picture result]) (draw-picture! c last-picture)))
         (hasheq 'rgba_sha256 (check-pixels name r (surface->rgba-bytes s)))]))
    (hash-set* (sample reset! (lambda () (draw c #f)) verify)
               'id (symbol->string name) 'unit unit 'units n 'draw_calls calls)))
