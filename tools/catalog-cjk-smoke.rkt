#lang racket/base

;; Catalog CI passes an already verified fixture outside the installed packages.
(require json skia
         (only-in skia/private/native-package-paths native-file-sha256))

(module+ main
  (define path (vector-ref (current-command-line-arguments) 0))
  (define text "日本語中文ひらがな")
  (with-skia ([face (typeface-from-file path)]
              [font (make-font face #:size 20)]
              [shaper (make-shaper font)])
    (define glyphs (font-text->glyphs font text))
    (define run (shape-text shaper text))
    (define shaped (shaped-run-glyphs run))
    (unless (and (= (vector-length glyphs) (string-length text))
                 (for/and ([g (in-vector glyphs)]) (positive? g))
                 (positive? (shaped-run-glyph-count run))
                 (for/and ([g (in-vector shaped)]) (positive? g))
                 (positive? (shaped-run-advance-x run)))
      (error 'catalog-cjk-smoke "missing or unpositioned Han/kana glyphs"))
    (write-json (hasheq 'font_sha256 (native-file-sha256 path)
                        'glyphs (vector->list shaped)
                        'advance (shaped-run-advance-x run)))
    (newline)))
