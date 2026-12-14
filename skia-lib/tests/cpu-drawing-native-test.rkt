#lang racket/base

;;;
;;; CPU Drawing Regression Tests
;;;

;; Compare the public drawing procedures on ordinary and general raster surfaces.
;; Probe the real private dispatcher without adding runtime instrumentation.

(require rackunit "../main.rkt" "gpu-fixtures.rkt"
         (only-in "../private/audit-trace.rkt" raster-audit-idle?
                  call-with-audit-collector call-with-output-capture)
         (submod "../private/core.rkt" canvas-primitive-internals))
(provide cpu-drawing-native-tests)

; route : canvas? paint? -> list?
;   Observes the absence or presence of the general audit context during one draw.
(define (route c p)
  (define results '())
  (call-on-paint-canvas 'probe c (paint-h 'probe p)
    (lambda (_ __)
      (set! results (cons (if (raster-audit-idle?) 'direct 'general) results))
      (void))
    '(probe canvas paint))
  results)

; cpu-drawing-native-tests : test-suite?
;   Exercises routing, parity, exception order and recording across output contexts.
(define cpu-drawing-native-tests
  (test-suite
   "CPU drawing"
   (test-case "one dispatch, including on failure"
     (with-skia ([s (make-surface 8 8)] [r (make-surface-from-info (make-image-info 8 8))]
                 [p (make-paint)])
       (define direct (surface-canvas s))
       (define general (surface-canvas r))
       (check-equal? (route direct p) '(direct))
       (check-equal? (route general p) '(general))
       (for ([c (list direct general)])
         (define calls 0)
         (check-exn #rx"draw failed"
           (lambda ()
             (call-on-paint-canvas 'probe c (paint-h 'probe p)
               (lambda (_ __) (set! calls (add1 calls)) (error 'probe "draw failed"))
               '(probe canvas paint))))
         (check-equal? calls 1))
       (check-equal? (route direct p) '(direct))))
   (test-case "all primitives match after each overlapping translucent draw and layer"
     (with-skia ([s (make-surface 48 48)] [r (make-surface-from-info (make-image-info 48 48))]
                 [fill (make-paint #:color (rgba 200 50 20 104) #:antialias? #f)]
                 [pen (make-paint #:color (rgba 40 170 150 139) #:style 'stroke
                                  #:stroke-width 2.5 #:antialias? #t)]
                 [gradient (make-linear-gradient-shader 0 0 40 40 '(red blue))]
                 [path (make-path)])
       (define a (surface-canvas s))
       (define b (surface-canvas r))
       (path-move-to! path 2 4)
       (path-line-to! path 24 11)
       (path-line-to! path 11 30)
       (path-close! path)
       (define (same!)
         (check-equal? (surface->rgba-bytes s) (surface->rgba-bytes r))
         (check-equal? (canvas-save-count a) (canvas-save-count b)))
       (define (both! draw)
         (check-true (void? (draw a)))
         (check-true (void? (draw b)))
         (same!))
       (with-canvas-state a
         (with-canvas-state b
           (both! (lambda (c) (canvas-translate! c 1/2 0.25)))
           (both! (lambda (c) (canvas-clip-rect! c 4 5 29 31)))
           (for ([p (list pen fill)])
             (both! (lambda (c) (draw-rect! c 1 4 24 18 p)))
             (both! (lambda (c) (draw-line! c 0 11.5 31 16 p)))
             (both! (lambda (c) (draw-circle! c 12 13 8 p)))
             (both! (lambda (c) (draw-point! c 11 12 p)))
             (both! (lambda (c) (draw-oval! c 7 9 20 13 p)))
             (both! (lambda (c) (draw-path! c path p))))
           (paint-set-shader! fill gradient)
           (skia-close! gradient)
           (collect-garbage)
           (both! (lambda (c) (draw-rect! c 6 6 20 16 fill)))
           (paint-set-shader! fill #f)
           (paint-set-blend-mode! fill 'src)
           (both! (lambda (c) (with-canvas-layer c (draw-circle! c 17 20 12 fill))))))
       (same!)
       (check-equal? (canvas-save-count a) 1)))
   (test-case "validation and lifetime errors precede drawing"
     (with-skia ([s (make-surface 9 9)] [p (make-paint)] [x (make-path)])
       (define c (surface-canvas s))
       (define pixels (surface->rgba-bytes s))
       (check-exn #rx"draw-line!.*argument: x0" (lambda () (draw-line! #f +nan.0 'bad 0 0 #f)))
       (check-exn #rx"argument: y1" (lambda () (draw-line! c 1 0 2 +inf.0 p)))
       (check-exn #rx"computed edge" (lambda () (draw-rect! c 3e38 0 3e38 1 p)))
       (check-exn #rx"argument: width" (lambda () (draw-oval! c 1 0 -2 1 p)))
       (check-exn #rx"argument: radius" (lambda () (draw-circle! c 1 1 -2 p)))
       (check-exn #rx"argument: x" (lambda () (draw-point! c 1e100 0 p)))
       (check-exn #rx"argument: path" (lambda () (draw-path! #f #f #f)))
       (check-exn #rx"argument: paint" (lambda () (draw-rect! #f 0 0 0 0 #f)))
       (draw-rect! c 0 0 0 0 p)
       (check-regexp-match #rx"another Racket thread"
         (exn-message (in-worker (lambda () (draw-point! c 1 1 p)))))
       (skia-close! x)
       (skia-close! p)
       (check-exn #rx"path is closed" (lambda () (draw-path! c x p)))
       (check-exn #rx"paint is closed" (lambda () (draw-point! c 1 1 p)))
       (check-equal? (surface->rgba-bytes s) pixels)
       (skia-close! s)
       (check-exn #rx"surface is closed" (lambda () (draw-rect! c 0 0 3 3 p)))))
   (test-case "aliases, exclusive targets and buffer canvas expiry"
     (with-skia ([s (make-surface 8 8)] [other (make-surface 8 8)] [p (make-paint)]
                 [b (make-raster-buffer 8 8)])
       (define c (surface-canvas s))
       (define alias (surface-canvas s))
       (define escaped #f)
       (call-with-nway-canvas (list s other)
         (lambda (n)
           (set! escaped n)
           (check-equal? (route n p) '(general))
           (check-exn #rx"borrowed" (lambda () (draw-rect! alias 0 0 4 4 p)))))
       (check-exn #rx"expired" (lambda () (draw-point! escaped 1 1 p)))
       (check-equal? (route c p) '(direct))
       (call-with-raster-buffer-canvas b
         (lambda (rc) (set! escaped rc) (check-equal? (route rc p) '(general))))
       (check-exn #rx"closed" (lambda () (draw-circle! escaped 2 2 1 p)))))
   (test-case "preflight suppression, inherited collector and scope restoration"
     (with-skia ([s (make-surface 8 8)] [p (make-paint #:color 'blue)])
       (define c (surface-canvas s))
       (define before (surface->rgba-bytes s))
       (define-values (result report)
         (call-with-audit-collector 'raster 'report #t 1
           (lambda ()
             (check-equal? (route c p) '(general))
             (with-output-label "probe" (draw-point! c 1 1 p) (draw-rect! c 0 0 4 4 p))
             (in-worker
               (lambda ()
                 ;; The worker's initial surface clear must not trigger the diagnostic.
                 (with-skia ([t (call-with-output-capture (lambda () (make-surface 8 8)))]
                             [q (make-paint)])
                   (draw-point! (surface-canvas t) 0 0 q)))))))
       (check-regexp-match #rx"audit scope" (exn-message result))
       (define events (output-audit-report-events report))
       (check-equal? (map output-audit-event-feature events) '(point-sprites geometry))
       (check-equal? (map output-audit-event-scope events) '(("probe") ("probe")))
       (check-equal? (surface->rgba-bytes s) before)
       (check-equal? (route c p) '(direct))
       (draw-rect! c 0 0 4 4 p)
       (check-not-equal? (surface->rgba-bytes s) before)))
   (test-case "an unaudited recording keeps unknown shader losses across a raster group"
     (with-skia ([s (make-surface 16 16)] [p (make-paint #:color 'red)]
                 [tile (call-with-picture 16 16 (lambda (c) (draw-rect! c 0 0 16 16 p)))]
                 [loaded (picture-from-bytes (picture->bytes tile) #:trusted? #t)]
                 [shader (make-picture-shader loaded)]
                 [q (make-paint #:shader shader)])
       (draw-rect! (surface-canvas s) 0 0 16 16 q)
       (define calls 0)
       (with-skia
           ([pic (call-with-picture 16 16
                   (lambda (c)
                     (draw-rasterized! c 0 0 16 16
                       (lambda (rc)
                         (set! calls (add1 calls))
                         (draw-rect! rc 0 0 16 16 q)))))])
         (define page (make-output-page 16 16 (lambda (c) (draw-picture! c pic))))
         (for ([backend '(pdf svg)])
           (define report (analyze-output-page page backend))
           (check-not-false (memq 'deserialized-picture
                                  (map output-audit-event-feature
                                       (output-audit-report-events report))))
           (check-exn exn:fail:output-audit?
             (lambda () (output->bytes/audit page backend #:policy 'error))))
         (check-equal? calls 1))))))
