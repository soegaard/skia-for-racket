#lang racket/base

;;;
;;; Headless CPU Drawing Benchmark
;;;

;; Measures completed CPU loops. Setup, readback and diagnostics stay outside the clock.

(require racket/cmdline racket/file racket/format racket/list racket/port racket/runtime-path
         racket/string racket/system file/sha1 json "cpu-drawing-work.rkt"
         skia "../skia-lib/private/gpu-performance-util.rkt")

; tools-dir : path?
;   Locates the actual driver and the adjacent package independently of the working directory.
(define-runtime-path tools-dir ".")

; digest : (or/c bytes? input-port?) -> string?
;   Produces a portable identifier without revealing local paths.
(define (digest input) (bytes->hex-string (sha256-bytes input)))

; fingerprint : path? (listof path-string?) -> string?
;   Includes ordered file names and contents in the source identity.
(define (fingerprint dir paths)
  (digest
   (with-output-to-bytes
     (lambda ()
       (for ([path paths])
         (write (~a path))
         (display (call-with-input-file (build-path dir path) digest)))))))

; source-info : -> hash?
;   Records the checkout revision when available and fingerprints installed copies too.
(define (source-info)
  (define root (simplify-path (build-path tools-dir 'up)))
  (unless (eq? make-surface (dynamic-require (build-path root "skia-core-lib" "main.rkt") 'make-surface))
    (error 'benchmark "different Skia module loaded"))
  (define (git . args)
    (and (file-exists? (build-path root ".git" "HEAD"))
         (find-executable-path "git")
         (let ([out (open-output-string)])
           (and (parameterize ([current-directory root] [current-output-port out])
                  (apply system* (find-executable-path "git") args))
                (string-trim (get-output-string out))))))
  (define changes (git "status" "--porcelain" "--" "skia-core-lib" "skia-lib"))
  (define files
    (for*/list ([package '("skia-core-lib" "skia-lib")]
                [dir '("." "private")]
                [p (in-list (directory-list (build-path root package dir)))]
                #:when (regexp-match? #rx"[.]rkt$" p))
      (build-path package dir p)))
  (hasheq 'revision (or (git "rev-parse" "HEAD") "unknown")
          'dirty (if changes (not (string=? changes "")) 'null)
          'implementation (fingerprint root files)
          'harness (fingerprint tools-dir '("cpu-drawing-bench.rkt" "cpu-drawing-work.rkt"
                                            "../skia-lib/private/gpu-performance-util.rkt"))))

; environment : -> hash?
;   Identifies the running VM and actual native binary.
(define (environment)
  (skia-check!)
  (hasheq 'os (~a (system-type 'os)) 'arch (~a (system-type 'arch))
          'host (digest (string->bytes/utf-8 (system-type 'machine)))
          'racket (version) 'vm (~a (system-type 'vm)) 'backend "cpu"
          'native (~a (skia-native-version))
          'binary (call-with-input-file (skia-native-library-path) digest)))

; measure : procedure? -> (values any/c hash?)
;   Samples process-wide counters around a complete loop before building the result.
(define (measure work)
  (define clock (performance-clock))
  (define cpu (current-process-milliseconds))
  (define gc (current-gc-milliseconds))
  (define memory (current-memory-use 'cumulative))
  (define start (clock))
  (define result (work))
  (define end (clock))
  (define allocated (- (current-memory-use 'cumulative) memory))
  (values result (hasheq 'elapsed_ms (- end start) 'bytes allocated
                         'cpu_ms (- (current-process-milliseconds) cpu)
                         'gc_ms (- (current-gc-milliseconds) gc))))

; sampler : natural? positive-integer? -> procedure?
;   Checks every result and retains individual measurements for independent validation.
(define ((sampler warmup samples) reset! work verify)
  (define expected #f)
  (define (check! v)
    (define evidence (verify v))
    (when (and expected (not (equal? expected evidence))) (error 'benchmark "unstable output"))
    (set! expected evidence))
  (for ([i (in-range warmup)]) (reset!) (check! (work)))
  (when (positive? warmup) (collect-garbage))
  (define raw
    (for/list ([i (in-range samples)])
      (reset!)
      (define-values (v counters) (measure work))
      (check! v)
      counters))
  (hasheq 'raw raw 'verified expected))

; benchmark : symbol? boolean? natural? positive-integer? -> hash?
;   Normalizes by logical work so batches and independent strokes are comparable.
(define (benchmark name quick? warmup samples)
  (define row (run-case name quick? (sampler warmup samples)))
  (define (stats key scale)
    (sample-statistics
     (for/list ([m (in-list (hash-ref row 'raw))])
       (/ (* scale (hash-ref m key)) (hash-ref row 'units)))))
  (hash-set* row 'ns_per_unit (stats 'elapsed_ms 1e6) 'bytes_per_unit (stats 'bytes 1.0)))

(module+ main
  (define quick? #f)
  (define selected #f)
  (define samples #f)
  (define warmup #f)
  (define output #f)
  (define (count s)
    (define v (string->number s))
    (unless (and (exact-integer? v) (<= 1 v 100)) (error 'benchmark "expected 1 to 100"))
    v)
  (define case-help (~a "One workload from " case-names))
  (command-line
   #:program "cpu-drawing-bench"
   #:once-each
   [("--verify") "Short correctness run" (set! quick? #t)]
   [("--case") name (case-help) (set! selected (string->symbol name))]
   [("--samples") n "Samples per case (9)" (set! samples (count n))]
   [("--warmup") n "Warmup iterations (2)" (set! warmup (count n))]
   [("--json") path "New report path" (set! output path)]
   #:args () (void))
  (unless (and output (not (file-exists? output))) (error 'benchmark "supply a new --json path"))
  (when (and selected (not (memq selected case-names))) (error 'benchmark "unknown case"))
  (when (and quick? (or warmup samples selected))
    (error 'benchmark "--verify runs all cases with fixed counts"))
  (define w (if quick? 0 (or warmup 2)))
  (define n (if quick? 1 (or samples 9)))
  (define names (if selected (list selected) case-names))
  (define report
    (hasheq 'schema_version 1 'kind "cpu-drawing" 'mode (if quick? "verify" "timed")
            'status "passed" 'environment (environment) 'source (source-info)
            'config (hasheq 'fixture 1 'surface "256x256-rgba8888-premul"
                            'warmup w 'samples n 'gc (if quick? "normal" "after-warmup")
                            'cases (map symbol->string names))
            'cases (for/list ([name names]) (benchmark name quick? w n))))
  (make-parent-directory* output)
  (call-with-atomic-output-file output
    (lambda (out _) (write-json report out) (newline out))))

(module+ test
  (require rackunit)
  (test-case "resolve the installed core and fingerprint both library packages"
    (define info
      (parameterize ([current-directory (find-system-path 'temp-dir)])
        (source-info)))
    (check-regexp-match #px"^[0-9a-f]{64}$" (hash-ref info 'implementation)))
  (define log '())
  (define (mark! v) (set! log (cons v log)))
  (parameterize ([performance-clock (lambda () (mark! 'clock) 5.0)])
    (define r ((sampler 1 1) (lambda () (mark! 'reset)) (lambda () (mark! 'draw))
                             (lambda (_) (mark! 'verify) #t)))
    (check-equal? (reverse log) '(reset draw verify reset clock draw clock verify))
    (check-equal? (hash-ref (first (hash-ref r 'raw)) 'elapsed_ms) 0.0)))
