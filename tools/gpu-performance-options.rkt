#lang racket/base

;;;
;;; GPU Performance Options
;;;

;; Validates benchmark options, clears targeted prior evidence, and fingerprints relevant Racket
;; sources.
;; Performance diagnostics share this configuration layer to make captures comparable and
;; attributable.

;;;
;;; Imports and Exports
;;;

(require skia/private/gpu-backends (only-in skia/private/gpu-d3d12-util d3d12-selection!))
(require racket/cmdline racket/runtime-path racket/file file/sha1
  "../skia-lib/private/gpu-performance-util.rkt")
(provide read-performance-options clear-performance-results! performance-source-fingerprints)

;;;
;;; Evidence Files and Source Fingerprints
;;;

; source-root : path?
;   Locates .. relative to this module, independent of the invoking directory.
(define-runtime-path source-root "..")
(define-runtime-path adapter-root "../skia-lib")
(define-runtime-path core-root "../skia-core-lib")

; clear-performance-results! : string? -> void?
;   Removes only prior inspection, review, and sample files associated with the selected output
;   prefix.
(define (clear-performance-results! prefix)
  (for ([suffix '(".inspection.json" ".review.html" ".samples.csv")])
    (define p (string->path (string-append prefix suffix)))
    (when (file-exists? p) (delete-file p))))
;; Keep the logical names used in existing receipts, but assemble the extension
;; so the static local-require checker does not mistake data paths for requires.

; rkt-source : string? -> string?
;   Adds the Racket source suffix to an inventory path.
(define (rkt-source path) (string-append path ".rkt"))

; source-paths : (listof string?)
;   Lists the scene, cache, benchmark, and driver sources fingerprinted in each performance
;   receipt.
(define source-paths
  (map rkt-source
       '("examples/gpu-scenes" "examples/gpu-presentation-scene"
         "private/gpu-performance-util" "private/gpu-cache"
         "tools/gpu-performance-options" "tools/gpu-performance-work"
         "tools/gpu-performance-doctor" "tools/gpu-redraw-doctor")))

; performance-source-fingerprints : -> list?
;   Records SHA-1 fingerprints of benchmark-relevant source files for evidence attribution.
(define (performance-source-fingerprints)
  ;; File bytes only, including in headless mode: never import a GUI module.
  ;; SHA1 here is a reproducibility fingerprint, not a security attestation.
  (for/list ([p (in-list source-paths)])
    ;; Match repository_layout.py's lookup order for the split collection.
    (define adapter (build-path adapter-root p))
    (define source
      (cond [(regexp-match? #rx"^tools/" p) (build-path source-root p)]
            [(file-exists? adapter) adapter]
            [else (build-path core-root p)]))
    (hasheq 'path p 'sha1 (call-with-input-file source sha1))))

(module+ test
  (require rackunit)
  (test-case "fingerprints read split packages independently of the working directory"
    (define fingerprints
      (parameterize ([current-directory (find-system-path 'temp-dir)])
        (performance-source-fingerprints)))
    (define expected
      '(("examples/gpu-scenes" . "skia-lib/examples/gpu-scenes")
        ("examples/gpu-presentation-scene" . "skia-lib/examples/gpu-presentation-scene")
        ("private/gpu-performance-util" . "skia-lib/private/gpu-performance-util")
        ("private/gpu-cache" . "skia-core-lib/private/gpu-cache")
        ("tools/gpu-performance-options" . "tools/gpu-performance-options")
        ("tools/gpu-performance-work" . "tools/gpu-performance-work")
        ("tools/gpu-performance-doctor" . "tools/gpu-performance-doctor")
        ("tools/gpu-redraw-doctor" . "tools/gpu-redraw-doctor")))
    (check-equal? (map (lambda (entry) (hash-ref entry 'path)) fingerprints)
                  (map (lambda (entry) (rkt-source (car entry))) expected))
    (for ([fingerprint (in-list fingerprints)] [entry (in-list expected)])
      (check-equal? (hash-ref fingerprint 'sha1)
                    (call-with-input-file
                     (build-path source-root (rkt-source (cdr entry))) sha1)))))

;;;
;;; Benchmark Command-Line Options
;;;

; read-performance-options : string? -> hash?
;   Parses backend/host and measurement options, then validates the benchmark configuration.
(define (read-performance-options default-prefix)
  (define prefix default-prefix) (define backend 'opengl) (define host 'gui)
  (define platform 'surfaceless) (define index 0) (define surface 'surfaceless)
  (define adapter #f) (define adapter-index #f)
  (define required? #t) (define hardware? #f)
  (define (environment key fallback) (string->number (or (getenv key) (number->string fallback))))
  (define samples (environment "GPU_BENCH_SAMPLES" 12))
  (define warmup (environment "GPU_BENCH_WARMUP" 3))
  (define frames (environment "GPU_STRESS_FRAMES" 180))
  (define cycles (environment "GPU_STRESS_CYCLES" 3))
  (define width (environment "GPU_BENCH_WIDTH" 640))
  (define height (environment "GPU_BENCH_HEIGHT" 400))
  (define sample-count (environment "GPU_BENCH_SAMPLE_COUNT" 0))
  (command-line #:once-each
    [("--prefix") p "Artifact prefix" (set! prefix p)]
    [("--backend") b "opengl, metal, or direct3d" (set! backend (string->symbol b))]
    [("--adapter") a "Explicit Direct3D hardware or warp" (set! adapter (string->symbol a))]
    [("--adapter-index") i "Explicit Direct3D adapter index"
      (set! adapter-index (or (string->number i) (error 'gpu-adapter "invalid adapter index")))]
    [("--host") h "gui, egl, or owned" (set! host (string->symbol h))]
    [("--egl-platform") p "surfaceless or device" (set! platform (string->symbol p))]
    [("--egl-device-index") i "Explicit EGL device index" (set! index (string->number i))]
    [("--egl-surface") s "surfaceless or pbuffer" (set! surface (string->symbol s))]
    [("--samples") n "Measured samples (3..500)" (set! samples (string->number n))]
    [("--warmup") n "Excluded warmup iterations (1..100)" (set! warmup (string->number n))]
    [("--frames") n "Stress frames per cycle, multiple of 30 (60..9990)"
      (set! frames (string->number n))]
    [("--cycles") n "Recreated contexts/window pairs (3..50)" (set! cycles (string->number n))]
    [("--width") n "Benchmark target width" (set! width (string->number n))]
    [("--height") n "Benchmark target height" (set! height (string->number n))]
    [("--sample-count") n "Requested offscreen sampling" (set! sample-count (string->number n))]
    [("--optional") "Permit initial backend unavailability only" (set! required? #f)]
    [("--require-hardware") "Require hardware-reported renderer" (set! hardware? #t)]
    #:args () (void))
  (check-gpu-backend! 'gpu-performance backend)
  (unless (memq host '(gui egl owned)) (error 'gpu-performance "invalid host"))
  (when (and (or adapter adapter-index) (not (eq? backend 'direct3d)))
    (error 'gpu-performance "adapter selection requires Direct3D"))
  (when (eq? backend 'direct3d) (d3d12-selection! (or adapter 'hardware) (or adapter-index 0)))
  (hasheq 'prefix prefix 'backend backend 'host host 'egl_platform platform 'egl_index index
          'egl_surface surface 'required required? 'hardware hardware?
          'adapter adapter 'adapter_index adapter-index
          'config
    (performance-config #:samples samples #:warmup warmup #:frames frames #:cycles cycles
                                      #:width width #:height height #:sample-count sample-count)))
