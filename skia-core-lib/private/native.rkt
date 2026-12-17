#lang racket/base

;;;
;;; Core Native Skia Bindings
;;;

;; Declares lazy Skia FFI entry points and checks native readiness.
;; Forms the private C boundary beneath the checked core drawing API.

;; The entry points are declared in "native-entries.rkt", and this module re-exports their checked
;; forms. Those forms expose C-level values, not the checked public contracts. Symbol lookup is
;; delayed until use or skia-check!, and every call passes through audit and lifetime dispatch,
;; which this module installs.
;; A _pointer result can denote owned, retained, or borrowed storage; the resource wrappers decide
;; which destructor or parent lease applies. Do not infer ownership from _pointer alone. Likewise,
;; output buffers are caller-provided and remain live for the synchronous native call. The exact
;; _fun comments make calling convention, by-value records, and out-parameter order reviewable.

(require ffi/unsafe
         racket/promise
         racket/provide (for-syntax racket/base)
         "native-loader.rkt"
         "native-entries.rkt"
         (only-in "native-abi.rkt" native-abi-check-layouts!)
         "native-layouts.rkt"
         "types.rkt" "audit-trace.rkt"
         (only-in "lifetime.rkt" lifetime-native-call))
(provide native-package-version native-platform native-filename
         skia-check! skia-available? skia-native-version skia-native-library-path
         skia-native-library-handle skia-native-capabilities skia-native-symbol-inventory
         (filtered-out (lambda (name) (and (regexp-match? #rx"^sk_" name) name))
                       (all-from-out "native-entries.rkt")))

;;;
;;; Audit and Lifetime Dispatch
;;;

(set-native-call-wrapper!
 (lambda (name args thunk)
   (audit-native-call name args
     (lambda ()
       (lifetime-native-call name args thunk)))))

;;;
;;; Readiness, ABI Checks, and Library Diagnostics
;;;

;; Pre-resolve *all* callouts before allocating objects. Destructors then
;; never need a first-time library lookup while a finalizer is running.

; native-ready : promise?
;   Memoizes successful native library, ABI layout, and complete CPU symbol validation.
(define native-ready
  (delay/sync
    (force native-library)
    (native-abi-check-layouts! (native-library-profile) (native-layout-sizes))
    (for ([entry (in-list (native-entry-promises))])
      (force (cdr entry)))
    #t))

; skia-check! : -> void?
;   Loads the selected library, checks its supported ABI and Racket foreign-structure layouts, and
;   resolves the required CPU entry points.
(define (skia-check!) (force native-ready) (void))

;; Optional registries share the exact checked handle, not a reopened filename.
;; These functions are private plumbing except for the explicit diagnostic API.

; skia-native-library-handle : -> ffi-lib?
;   Returns the shared-library handle only after the standard CPU ABI and binding checks succeed.
(define (skia-native-library-handle)
  (skia-check!)
  (car (force native-library)))

; skia-native-capabilities : -> (and/c hash? immutable?)
;   Runs Skia preflight and returns its report with the selected request, native version, supported
;   profile, pointer size, and required CPU symbol/layout results.
(define (skia-native-capabilities)
  (skia-check!)
  (hash-set (hash-set (hash-set (native-library-report)
                               'required_cpu_symbols_resolved #t)
                     'racket_layouts_checked #t)
            'required_cpu_symbol_count (length (native-entry-promises))))

; skia-native-symbol-inventory : (listof symbol?) -> (listof hash?)
;   Runs Skia preflight, then checks the requested symbol addresses in that same loaded library.
(define (skia-native-symbol-inventory names)
  (skia-check!)
  (native-symbol-inventory names))

; skia-available? : -> boolean?
;   Reports whether native library selection, ABI layout checks, and required symbol resolution
;   succeed.
(define (skia-available?)
  (with-handlers ([exn:fail? (lambda (_) #f)])
    (skia-check!) #t))

; skia-native-version : -> string?
;   Returns the loaded library's milestone and increment as a string such as 119.0, after
;   preflight.
(define (skia-native-version)
  (skia-check!)
  (format "~a.~a" (sk_version_get_milestone) (sk_version_get_increment)))

; skia-native-library-path : -> path-string?
;   Returns the library request used for the selected library, after preflight.
(define (skia-native-library-path)
  (skia-check!)
  (cdr (force native-library)))
