#lang racket/base

;; Locates the native Skia and HarfBuzz libraries. The native packages install them directly
;; in Racket's "lib" directory under their upstream names: "libSkiaSharp.dylib",
;; "libSkiaSharp.so", or "libSkiaSharp.dll", and similarly for HarfBuzz. They are referenced
;; through run-time paths, so `raco exe` and `raco dist` carry them along.
;;
;; No library is loaded, and no font is probed, on import. The loaders check the selected
;; libraries' versions through the libraries' own version functions.
(require racket/path racket/runtime-path
         setup/cross-system
         (for-syntax racket/base setup/cross-system)
         (only-in file/sha1 bytes->hex-string)
         "native-platform.rkt")
(provide (struct-out native-request)
         native-generation managed-package-name native-library-request
         native-request-report native-file-sha256 managed-support-path
         managed-natipkg? managed-fontconfig-template)

;; origin : (or/c 'override 'installed 'legacy 'system)
;; filename : (or/c path? string?), where a string is a name for `ffi-lib` to search for
(struct native-request (origin filename) #:transparent)

(define native-generation 1)

; managed-package-name : string? -> (or/c #f string?)
;   Names the native package that serves a `system-library-subpath` string.
(define (managed-package-name subpath)
  (cond [(equal? subpath "aarch64-macosx") "skia-native-aarch64-macosx-1"]
        [(equal? subpath "x86_64-macosx") "skia-native-x86_64-macosx-1"]
        [(equal? subpath "win32\\x86_64") "skia-native-win32-x86_64-1"]
        [(equal? subpath "win32\\arm64") "skia-native-win32-arm64-1"]
        [(regexp-match? #rx"^x86_64-linux(-natipkg)?$" subpath) "skia-native-x86_64-linux-1"]
        [(regexp-match? #rx"^aarch64-linux(-natipkg)?$" subpath) "skia-native-aarch64-linux-1"]
        [else #f]))

;; Each path resolves to a file in one of Racket's library directories (or, in an executable,
;; to the copy that `raco exe` made), if one exists, or otherwise to a name that `ffi-lib`
;; searches for in the usual system places
(define-runtime-path-list native-libraries
  '((so "libSkiaSharp") (so "libHarfBuzzSharp")))

;; On natipkg Linux, a Fontconfig configuration template comes from the native package. On
;; x86_64-linux-natipkg, Skia's Fontconfig library comes from Racket's own natipkg libraries;
;; the aarch64 Skia library includes Fontconfig
(define-runtime-path-list natipkg-fontconfig-template
  #:runtime?-id runtime?
  (if (regexp-match? #rx"-linux-natipkg$"
                     (path->string (if runtime?
                                       (system-library-subpath #f)
                                       (cross-system-library-subpath #f))))
      '((share "skia-fonts-1.conf.in"))
      '()))
(define-runtime-path-list natipkg-fontconfig-library
  #:runtime?-id runtime?
  (if (equal? (path->string (if runtime?
                                (system-library-subpath #f)
                                (cross-system-library-subpath #f)))
              "x86_64-linux-natipkg")
      '((so "libfontconfig" ("1")))
      '()))

(define (absolute path) (simplify-path (path->complete-path path)))

(define (native-file-sha256 path)
  (call-with-input-file path (lambda (in) (bytes->hex-string (sha256-bytes in)))))

; native-library-request : (or/c 'skia 'harfbuzz) path? -> native-request?
;   Selects an environment-variable override, an installed library, a developer library in
;   `native-root`, or else a name for the system's library search.
(define (native-library-request kind native-root)
  (define override (getenv (if (eq? kind 'skia) "RACKET_SKIA_LIBRARY" "RACKET_HARFBUZZ_LIBRARY")))
  (define found (if (eq? kind 'skia) (car native-libraries) (cadr native-libraries)))
  (cond
    [override (native-request 'override (absolute override))]
    [(and (path? found) (complete-path? found)) (native-request 'installed found)]
    [else
     (define rid (native-rid (system-type 'os) (system-type 'arch)))
     (define local (and rid (absolute (build-path native-root rid (native-library-name kind (system-type 'os))))))
     (if (and local (file-exists? local))
         (native-request 'legacy local)
         (native-request 'system (if (path? found) (path->string found) found)))]))

; managed-support-path : native-request? -> (or/c #f path?)
;   Returns the natipkg Fontconfig library to load before an installed Skia library, since an
;   absolute dlopen does not search Racket's library directories for Skia's own dependencies.
(define (managed-support-path request)
  (and (eq? (native-request-origin request) 'installed)
       (pair? natipkg-fontconfig-library)
       (let ([p (car natipkg-fontconfig-library)])
         (unless (and (path? p) (complete-path? p))
           (error 'skia-native-package
                  "natipkg support library libfontconfig.so.1 is absent from Racket's library directories"))
         p)))

; managed-natipkg? : native-request? -> boolean?
;   Reports whether an installed library is used on natipkg Linux, where the loader configures
;   Fontconfig with the native package's template.
(define (managed-natipkg? request)
  (and (eq? (native-request-origin request) 'installed)
       (pair? natipkg-fontconfig-template)))

; managed-fontconfig-template : native-request? -> path?
(define (managed-fontconfig-template request)
  (define p (and (pair? natipkg-fontconfig-template) (car natipkg-fontconfig-template)))
  (unless (and (path? p) (complete-path? p) (file-exists? p))
    (error 'skia-native-package "Fontconfig template skia-fonts-1.conf.in is absent from Racket's share directories"))
  p)

(define (native-request-report request)
  (define filename (native-request-filename request))
  (hasheq 'origin (symbol->string (native-request-origin request))
          'library_request (if (path? filename) (path->string filename) filename)
          'absolute_path (and (path? filename) (path->string filename))
          'native_generation (and (eq? (native-request-origin request) 'installed)
                                  native-generation)))
