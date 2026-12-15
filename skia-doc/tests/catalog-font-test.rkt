#lang racket/base

;; These integration tests run explicitly for skia-doc, including in DrDr.
(require rackunit skia "../private/catalog-fonts.rkt")
(module+ test
  (test-case "documentation fonts cover Latin, Arabic and Hebrew"
    (for ([text '("AV" "مرحبا بالعالم" "שלום")]
          [filename '("NotoSans-Regular.ttf" "NotoSansArabic-Regular.ttf" "NotoSansHebrew-Regular.ttf")])
      (with-skia ([face (typeface-from-file (catalog-font-path filename))]
                  [font (make-font face #:size 20)] [shaper (make-shaper font)])
        (check-true (for/and ([g (in-vector (font-text->glyphs font text))]) (positive? g)))
        (check-true (positive? (shaped-run-glyph-count (shape-text shaper text)))))))
)
