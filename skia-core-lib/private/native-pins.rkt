#lang racket/base

;; Upstream pins are data. Importing this module does not load native code.
(require racket/file racket/runtime-path racket/string)
(provide native-skia-version native-skia-version-for native-harfbuzz-version)
(define-runtime-path skia-pin "native-default-version.txt")
(define-runtime-path skia-linux-arm64-pin "native-linux-arm64-version.txt")
(define-runtime-path harfbuzz-pin "harfbuzz-default-version.txt")
(define (pin path pattern)
  (define value (string-trim (file->string path)))
  (unless (regexp-match? pattern value) (error 'native-pins "malformed pin: ~a" path))
  (string->immutable-string value))
(define (native-skia-version-for subpath)
  (pin (if (regexp-match? #rx"^aarch64-linux(-natipkg)?$" subpath)
           skia-linux-arm64-pin
           skia-pin)
       #px"^[0-9]+[.][0-9]+[.][0-9]+$"))
(define native-skia-version (native-skia-version-for (path->string (system-library-subpath #f))))
(define native-harfbuzz-version (pin harfbuzz-pin #px"^[0-9]+[.][0-9]+[.][0-9]+[.][0-9]+$"))
