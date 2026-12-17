#lang racket/base

;;;
;;; Unsafe Direct Access to Skia's C API
;;;

;; Exports the SkiaSharp C entry points that the binding declares, as foreign procedures with no
;; checking, auditing, or lifetime management, for trusted clients that manage native objects
;; themselves and make many small calls. Each `sk_...` procedure has the C function's arguments
;; in order; record-pointer and byte-string arguments are plain `_pointer` arguments, so a client
;; can pass memory that it allocates itself. Also exports the record layouts that the binding
;; uses (such as `_sk-rect` and `_sk-font-metrics`) and the enumeration values in `SK-` constants.
;;
;; Instantiating this module loads the native library and checks its ABI version and the record
;; layouts; it raises `exn:fail` if any of those steps fails. Each entry point is resolved on its
;; first call, after which the exported variable refers directly to the foreign procedure. A client
;; that obtains procedures with `dynamic-require` (and so would keep the unresolved procedure)
;; should instead use `(skia-native-procedure 'sk_...)`, which resolves the entry point and returns
;; the foreign procedure.
;;
;; UNSAFE: a wrong pointer, a wrong argument, or a use of a released object can crash Racket or
;; corrupt memory. Ownership follows the SkiaSharp C API: the client must release every object
;; that it creates or references.

(require racket/provide
         racket/promise
         (for-syntax racket/base)
         "../private/native-entries.rkt"
         "../private/native-loader.rkt"
         (only-in "../private/native-abi.rkt" native-abi-check-layouts!)
         "../private/native-layouts.rkt"
         "../private/types.rkt")

(provide (filtered-out (lambda (name)
                         (and (regexp-match? #rx"^unsafe:" name)
                              (substring name 7)))
                       (all-from-out "../private/native-entries.rkt"))
         (all-from-out "../private/types.rkt")
         skia-native-procedure
         skia-native-library
         (matching-identifiers-out #rx"^SK-" (all-defined-out)))

(void (force native-library))
(native-abi-check-layouts! (native-library-profile) (native-layout-sizes))

; skia-native-procedure : symbol? -> procedure?
;   Returns the foreign procedure for a declared entry point, resolving it if needed.
(define (skia-native-procedure name) (native-entry-procedure name))

; skia-native-library : -> ffi-lib?
;   Returns the loaded Skia library, for clients that bind entry points that the binding declares
;   elsewhere (such as the GPU entry points) or not at all.
(define (skia-native-library) (car (force native-library)))

;;;
;;; Enumerations
;;;

;; Values in the SkiaSharp C API's order

;; sk_blendmode_t
(define SK-BLEND-CLEAR 0)
(define SK-BLEND-SRC 1)
(define SK-BLEND-DST 2)
(define SK-BLEND-SRC-OVER 3)
(define SK-BLEND-DST-OVER 4)
(define SK-BLEND-SRC-IN 5)
(define SK-BLEND-DST-IN 6)
(define SK-BLEND-SRC-OUT 7)
(define SK-BLEND-DST-OUT 8)
(define SK-BLEND-SRC-ATOP 9)
(define SK-BLEND-DST-ATOP 10)
(define SK-BLEND-XOR 11)
(define SK-BLEND-PLUS 12)
(define SK-BLEND-MODULATE 13)
(define SK-BLEND-SCREEN 14)
(define SK-BLEND-OVERLAY 15)
(define SK-BLEND-DARKEN 16)
(define SK-BLEND-LIGHTEN 17)
(define SK-BLEND-COLOR-DODGE 18)
(define SK-BLEND-COLOR-BURN 19)
(define SK-BLEND-HARD-LIGHT 20)
(define SK-BLEND-SOFT-LIGHT 21)
(define SK-BLEND-DIFFERENCE 22)
(define SK-BLEND-EXCLUSION 23)
(define SK-BLEND-MULTIPLY 24)
(define SK-BLEND-HUE 25)
(define SK-BLEND-SATURATION 26)
(define SK-BLEND-COLOR 27)
(define SK-BLEND-LUMINOSITY 28)

;; sk_paint_style_t
(define SK-STYLE-FILL 0)
(define SK-STYLE-STROKE 1)
(define SK-STYLE-STROKE-AND-FILL 2)

;; sk_stroke_cap_t
(define SK-CAP-BUTT 0)
(define SK-CAP-ROUND 1)
(define SK-CAP-SQUARE 2)

;; sk_stroke_join_t
(define SK-JOIN-MITER 0)
(define SK-JOIN-ROUND 1)
(define SK-JOIN-BEVEL 2)

;; sk_path_filltype_t
(define SK-FILL-WINDING 0)
(define SK-FILL-EVEN-ODD 1)
(define SK-FILL-INVERSE-WINDING 2)
(define SK-FILL-INVERSE-EVEN-ODD 3)

;; sk_clipop_t
(define SK-CLIP-DIFFERENCE 0)
(define SK-CLIP-INTERSECT 1)

;; sk_shader_tilemode_t
(define SK-TILE-CLAMP 0)
(define SK-TILE-REPEAT 1)
(define SK-TILE-MIRROR 2)
(define SK-TILE-DECAL 3)

;; sk_colortype_t (a subset)
(define SK-COLOR-TYPE-UNKNOWN 0)
(define SK-COLOR-TYPE-ALPHA-8 1)
(define SK-COLOR-TYPE-RGBA-8888 4)
(define SK-COLOR-TYPE-BGRA-8888 6)

;; sk_alphatype_t
(define SK-ALPHA-TYPE-UNKNOWN 0)
(define SK-ALPHA-TYPE-OPAQUE 1)
(define SK-ALPHA-TYPE-PREMUL 2)
(define SK-ALPHA-TYPE-UNPREMUL 3)

;; sk_text_encoding_t
(define SK-TEXT-ENCODING-UTF8 0)
(define SK-TEXT-ENCODING-UTF16 1)
(define SK-TEXT-ENCODING-UTF32 2)
(define SK-TEXT-ENCODING-GLYPH-ID 3)

;; sk_font_edging_t
(define SK-EDGING-ALIAS 0)
(define SK-EDGING-ANTIALIAS 1)
(define SK-EDGING-SUBPIXEL 2)

;; sk_font_hinting_t
(define SK-HINTING-NONE 0)
(define SK-HINTING-SLIGHT 1)
(define SK-HINTING-NORMAL 2)
(define SK-HINTING-FULL 3)

;; sk_font_style_slant_t
(define SK-FONT-SLANT-UPRIGHT 0)
(define SK-FONT-SLANT-ITALIC 1)
(define SK-FONT-SLANT-OBLIQUE 2)
