#lang racket/base

;;;
;;; Unicode Bidirectional Algorithm
;;;

;; Exports the binding's implementation of the Unicode bidirectional algorithm (UAX #9), which is
;; plain Racket and needs no native library.
;;
;;  * `(bidi-resolve-levels str [direction #:line-breaks breaks])` resolves the embedding level of
;;    each character in `str`, returning a vector of levels and the paragraph's base direction
;;    ('ltr or 'rtl). `direction` is 'auto (the default), 'ltr, or 'rtl.
;;
;;  * `(bidi-reorder-items items level-of)` reorders `items` from logical to visual order, where
;;    `level-of` gives each item's level; each item must cover characters at a single level.
;;
;;  * `(bidi-class ch)` returns a character's bidirectional class as a symbol, such as 'L or 'AL.

(require "private/bidi.rkt")

(provide bidi-resolve-levels
         bidi-reorder-items
         bidi-class)
