#lang racket/base

(require rackunit racket/file racket/path racket/runtime-path
         setup/getinfo setup/matching-platform setup/dirs
         skia/private/native-package-paths
         skia/private/native-fontconfig)

; core-root : path?
;   Locates the "skia-core-lib" package, which declares the native-library dependencies.
(define-runtime-path core-root "../../skia-core-lib")
(define-runtime-path native-root "../../skia-core-lib/native")

(define (installed-name kind)
  (string-append (if (eq? kind 'skia) "libSkiaSharp" "libHarfBuzzSharp")
                 (case (system-type 'os)
                   [(macosx) ".dylib"]
                   [(windows) ".dll"]
                   [else ".so"])))

(define (installed-path kind)
  (for/first ([dir (in-list (get-lib-search-dirs))]
              #:when (file-exists? (build-path dir (installed-name kind))))
    (simplify-path (path->complete-path (build-path dir (installed-name kind))))))

(define (without-overrides thunk)
  (define env (environment-variables-copy (current-environment-variables)))
  (environment-variables-set! env #"RACKET_SKIA_LIBRARY" #f)
  (environment-variables-set! env #"RACKET_HARFBUZZ_LIBRARY" #f)
  (parameterize ([current-environment-variables env]) (thunk)))

(module+ test
  (test-case "an environment variable overrides selection"
    (define env (environment-variables-copy (current-environment-variables)))
    (environment-variables-set! env #"RACKET_SKIA_LIBRARY" #"/elsewhere/libSkiaSharp.dylib")
    (define request (parameterize ([current-environment-variables env])
                      (native-library-request 'skia native-root)))
    (check-equal? (native-request-origin request) 'override)
    (check-equal? (native-request-filename request)
                  (simplify-path (path->complete-path "/elsewhere/libSkiaSharp.dylib"))))

  (for ([kind '(skia harfbuzz)])
    (test-case (format "~a selects an installed library, if any" kind)
      (define request (without-overrides (lambda () (native-library-request kind native-root))))
      (define installed (installed-path kind))
      (cond
        [installed
         (check-equal? (native-request-origin request) 'installed)
         (check-equal? (native-request-filename request) installed)
         (check-equal? (hash-ref (native-request-report request) 'native_generation)
                       native-generation)]
        [else
         (check-not-equal? (native-request-origin request) 'installed)])))

  (test-case "bare system requests are never labelled absolute paths"
    (define report (native-request-report (native-request 'system "libSkiaSharp")))
    (check-false (hash-ref report 'absolute_path))
    (check-false (hash-ref report 'native_generation)))

  (test-case "native packages are selected by platform"
    (check-equal? (managed-package-name "aarch64-macosx") "skia-native-aarch64-macosx-1")
    (check-equal? (managed-package-name "x86_64-macosx") "skia-native-x86_64-macosx-1")
    (check-equal? (managed-package-name "x86_64-linux-natipkg") "skia-native-x86_64-linux-1")
    (check-equal? (managed-package-name "win32\\x86_64") "skia-native-win32-x86_64-1")
    (check-equal? (managed-package-name "win32\\arm64") "skia-native-win32-arm64-1")
    (check-equal? (managed-package-name "aarch64-linux") "skia-native-aarch64-linux-1")
    (check-equal? (managed-package-name "aarch64-linux-natipkg") "skia-native-aarch64-linux-1")
    (check-false (managed-package-name "win32\\aarch64")))

  (test-case "package selection agrees with skia-core-lib's dependencies"
    (define deps (for/list ([row (in-list ((get-info/full core-root) 'deps))]
                            #:when (and (pair? row) (memq '#:platform row)))
                   (cons (car row) (cadr (memq '#:platform row)))))
    (for ([subpath '("aarch64-macosx" "x86_64-macosx" "win32\\x86_64" "win32\\arm64"
                     "win32\\aarch64" "x86_64-linux" "x86_64-linux-natipkg" "aarch64-linux"
                     "aarch64-linux-natipkg" "i386-linux")])
      (define declared
        (for/first ([dep (in-list deps)]
                    #:when (matching-platform? (cdr dep) #:system-library-subpath (string->path subpath)))
          (car dep)))
      (check-equal? (managed-package-name subpath) declared subpath)))

  (test-case "Windows metadata selects only the qualified x86-64 target"
    (define info (get-info/full core-root))
    (define dependency
      (for/first ([row (in-list (info 'deps))]
                  #:when (and (pair? row) (equal? (car row) "skia-native-win32-x86_64-1")))
        row))
    (check-not-false dependency)
    (define selector (cadr (memq '#:platform dependency)))
    (for ([row '((windows "win32\\x86_64" #t) (windows "win32\\aarch64" #f)
                 (windows "win32\\i386" #f) (macosx "aarch64-macosx" #f)
                 (unix "x86_64-linux" #f))])
      (check-equal? (matching-platform? selector #:system-type (car row)
                                        #:system-library-subpath (string->path (cadr row)))
                    (caddr row))))

  (define root (make-temporary-file "skia fontconfig ~a" 'directory))
  (dynamic-wind
    void
    (lambda ()
      (test-case "natipkg searches complete user fonts before installation fonts"
        (define user (build-path root "user"))
        (define installation (build-path root "installation"))
        (define (add-font dir name)
          (make-directory* (build-path dir "fonts"))
          (call-with-output-file (build-path dir "fonts" name) void))
        (for ([dir (list user installation)])
          (add-font dir "FreeSans.ttf")
          (add-font dir "FreeSerif.ttf"))
        (define (select) (find-managed-fonts (list user installation)))
        (check-false (select))
        (add-font installation "FreeMono.ttf")
        (check-equal? (select) (build-path installation "fonts"))
        (add-font user "FreeMono.ttf")
        (check-equal? (select) (build-path user "fonts")))
      (test-case "natipkg configuration is escaped content-addressed derived data"
        (define fonts (build-path root "fonts & æ"))
        (make-directory fonts)
        (for ([name '("FreeSans.ttf" "FreeSerif.ttf" "FreeMono.ttf")])
          (call-with-output-file (build-path fonts name) (lambda (out) (write-bytes #"fixture" out))))
        (define template (build-path root "fonts.conf.in"))
        (call-with-output-file template
          (lambda (out) (display "<fontconfig>@FONT_DIRECTORIES@<cachedir>@CACHE_DIRECTORY@</cachedir></fontconfig>" out)))
        (define cache (build-path root "cache & æ"))
        (define (prepare) (prepare-managed-fontconfig template (list fonts) cache))
        (define first (prepare))
        (define configured (string->path (hash-ref first 'materialized_path)))
        (check-equal? (hash-ref first 'origin) "managed-cache")
        (check-equal? (hash-ref first 'materialized_sha256) (native-file-sha256 configured))
        (check-true (regexp-match? #rx"&amp;" (file->string configured)))
        (check-false (regexp-match? #rx"@FONT_" (file->string configured)))
        (check-equal? (prepare) first)
        (call-with-output-file configured #:exists 'truncate (lambda (out) (display "corrupt cache" out)))
        (check-equal? (prepare) first)
        (check-equal? (native-file-sha256 configured) (hash-ref first 'materialized_sha256))
        (delete-file (build-path fonts "FreeSans.ttf"))
        (check-exn #rx"draw-ttf data is incomplete" prepare)))
    (lambda () (delete-directory/files root))))
