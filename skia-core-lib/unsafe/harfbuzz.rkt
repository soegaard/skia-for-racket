#lang racket/base

;;;
;;; Unsafe Direct Access to HarfBuzz's C API
;;;

;; Exports the HarfBuzz C entry points that the binding declares, as foreign procedures with no
;; checking, for trusted clients that manage HarfBuzz objects themselves. Byte-string arguments
;; are plain `_pointer` arguments. Also exports the glyph-info, glyph-position, and feature record
;; layouts and a few HarfBuzz constants.
;;
;; The library is the HarfBuzz build that accompanies Skia, loaded the same way as for the
;; binding's own shaping (on Linux, isolated from any other HarfBuzz in the process).
;; Instantiating this module loads the library, checks its version, and resolves every entry
;; point; it raises `exn:fail` if any of those steps fails.
;;
;; UNSAFE: a wrong pointer, a wrong argument, or a use of a destroyed object can crash Racket or
;; corrupt memory. The client must destroy every object that it creates.

(require racket/provide
         (for-syntax racket/base)
         "../private/harfbuzz-native.rkt"
         "../private/harfbuzz-types.rkt")

(provide (matching-identifiers-out #rx"^hb_" (all-from-out "../private/harfbuzz-native.rkt"))
         harfbuzz-native-library
         (all-from-out "../private/harfbuzz-types.rkt"))

(harfbuzz-check!)
