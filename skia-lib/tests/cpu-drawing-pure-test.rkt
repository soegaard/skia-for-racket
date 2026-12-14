#lang racket/base

;;;
;;; Checked Raster Borrows
;;;

;; Exercise the real lifetime and audit guards with synthetic handles and no native library.

(require rackunit "../private/lifetime.rkt" "../private/live-native-lease.rkt"
         "../private/audit-trace.rkt" "gpu-fixtures.rkt")
(provide cpu-drawing-pure-tests)

; cell : symbol? -> owned?
;   Creates a distinct fake pointer of the requested kind.
(define (cell kind)
  (new-owned 'test kind (lambda () (gensym kind)) void))

; cpu-drawing-pure-tests : test-suite?
;   Checks fixed-arity borrow order, dynamic guards and failure propagation.
(define cpu-drawing-pure-tests
  (test-suite
   "CPU drawing borrows"
   (test-case "handled is independent of the draw result, pointers arrive in order"
     (define s (cell 'surface))
     (define p (cell 'paint))
     (define x (cell 'path))
     (define received '())
     (define (receive . args) (set! received (cons args received)) #f)
     (check-true (try-raster-draw! 'test s #f p receive))
     (check-true (try-raster-draw! 'test s x p receive))
     (check-false (try-raster-draw! 'test s p x receive))
     (check-false (try-raster-draw! 'test x #f p receive))
     (check-equal? received (list (call-with-owned 'test (list s x p) list)
                                  (call-with-owned 'test (list s p) list))))
   (test-case "enclosing scopes decline before drawing and restore eligibility"
     (define s (cell 'surface))
     (define p (cell 'paint))
     (define (decline)
       (check-false (try-raster-draw! 'test s #f p (lambda args (error 'test "drew")))))
     (call-with-owned 'test (list s) (lambda (_) (decline)))
     (call-with-owned-canvas 'test s 'recording '() decline)
     (audit-on-canvas 'test #f 'raster s '() decline)
     (call-with-audit-gpu-raster s decline)
     (define-values (_ report) (call-with-audit-collector 'svg 'report #t 1 decline))
     (call-with-audit-raster 'recording 1 1 (hasheq)
       (lambda () (call-with-output-capture decline)) #:recording-handle (cell 'picture-recorder))
     (define other (new-owned 'test 'paint (lambda () (decline) 'token) void))
     (check-true (try-raster-draw! 'test s #f other void)))
   (test-case "lease faults precede pointer checks, even on the last handle"
     (define s (cell 'surface))
     (define p (cell 'paint))
     (define pin (call-with-owned 'test (list p) (lambda (ptr) (pin-live-output! 'test p ptr))))
     (owned-close! 'test s)
     (define (attempt) (try-raster-draw! 'test s #f p void))
     (check-exn #rx"exclusively leased" attempt)
     (poison-live-pin! pin)
     (release-live-pin! pin)
     (check-exn #rx"failed or was cancelled" attempt))
   (test-case "each participating cell enforces thread affinity and closure"
     (for ([kind '(surface path paint)])
       (define h (cell kind))
       (define (attempt)
         (define (resource k) (if (eq? k kind) h (cell k)))
         (try-raster-draw! 'test (resource 'surface) (resource 'path) (resource 'paint) void))
       (check-regexp-match #rx"another Racket thread" (exn-message (in-worker attempt)))
       (owned-close! 'test h)
       (owned-close! 'test h)
       (check-exn #rx"is closed" attempt)))))
