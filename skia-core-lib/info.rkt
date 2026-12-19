#lang info

; collection : string?
;   Contributes most of the `skia` collection: the core binding, codecs, documents,
;   text shaping, and GPU support. Adapters for racket/draw, racket/gui, pict, and plot
;   are in "skia-lib", which adds to the same collection.
(define collection "skia")

; version : string?
;   Identifies the package version reported by Racket's package manager.
(define version "0.80")

; pkg-desc : string?
;   Summarizes the package for package metadata.
(define pkg-desc "Skia CPU and GPU drawing, codecs, documents, and HarfBuzz text shaping, without racket/draw")
(define pkg-authors '(soegaard))

; deps : list?
;   Runtime dependencies: only "base" and the native libraries, so that "draw-lib"
;   can use Skia without a dependency cycle.
(define deps '(("base" #:version "8.18")
               ("skia-native-aarch64-macosx-1" #:version "1.0" #:platform "aarch64-macosx")
               ("skia-native-x86_64-macosx-1" #:version "1.0" #:platform "x86_64-macosx")
               ("skia-native-win32-x86_64-1" #:version "1.0" #:platform "win32\\x86_64")
               ("skia-native-win32-arm64-1" #:version "1.0" #:platform "win32\\arm64")
               ("skia-native-x86_64-linux-1" #:version "1.0" #:platform #rx"^x86_64-linux(-natipkg)?$")
               ("skia-native-aarch64-linux-1" #:version "1.1" #:platform #rx"^aarch64-linux(-natipkg)?$")))

; license : symbol?
;   Declares the package's MIT license using Racket package metadata syntax.
(define license 'MIT)

; test-omit-paths, compile-omit-paths : (listof string?)
;   Keep downloaded native libraries out of compilation and test traversal.
;   Tests for this package's modules are in "skia-lib".
(define test-omit-paths '("native"))
(define compile-omit-paths '("native"))

; binary-keep-files : (listof path-string?)
;   Preserves lazy loader inputs in binary package forms.
(define binary-keep-files
  (list (build-path "private" "native-default-version.txt")
        (build-path "private" "native-linux-arm64-version.txt")
        (build-path "private" "harfbuzz-default-version.txt")))
(define binary-lib-keep-files binary-keep-files)

; build-deps : list?
(define build-deps '())
