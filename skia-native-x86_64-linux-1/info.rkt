#lang info
(define collection "skia-native-x86_64-linux-1")
(define version "1.0")
(define pkg-desc "Pinned SkiaSharp and HarfBuzzSharp native libraries (generation 1)")
(define pkg-authors '(soegaard))
(define deps '(("base" #:version "8.18") ("draw-x86_64-linux-natipkg-3" #:platform "x86_64-linux-natipkg") ("draw-ttf-x86_64-linux-natipkg" #:platform "x86_64-linux-natipkg")))
(define license '(MIT AND (BSD-3-Clause AND (Apache-2.0 AND (MIT-Modern-Variant AND (libpng-2.0 AND (Zlib AND (IJG AND (LicenseRef-Adobe-DNG-SDK AND (FTL AND (GPL-3.0-or-later WITH GCC-exception-3.1)))))))))))
(define install-platform #rx"^x86_64-linux(-natipkg)?$")
(define copy-foreign-libs '("skia-native-1"))
(define compile-omit-paths '("skia-native-1" "licenses"))
(define test-omit-paths '("skia-native-1" "licenses"))
(define source-keep-files '("skia-native-1" "licenses" "README.md"))
(define binary-keep-files '("skia-native-1" "licenses" "README.md"))
(define binary-lib-keep-files '("skia-native-1" "licenses" "README.md"))
(define distribution-preference 'binary)
; Redistribution review: approved.
; The component/license expression is taken from the reviewed input inventory.
