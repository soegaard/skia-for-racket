#lang racket/base

;;;
;;; Unsafe Direct Access to Skia's GPU C API
;;;

;; Exports SkiaSharp C entry points for GPU contexts, render-target surfaces, and backend render
;; targets, as foreign procedures with no checking, auditing, scopes, or lifetime management, for
;; trusted clients that manage GPU objects themselves, such as racket/draw's GPU bitmaps. This is
;; the GPU counterpart of `skia/unsafe/native`: each `gr_...` or `sk_...` procedure has the C
;; function's arguments in order, and record-pointer arguments are plain `_pointer` arguments.
;; Also exports the `_gr-gl-framebuffer-info`, `_gr-d3d-backend-context`, and
;; `_gr-d3d-texture-info` record layouts and `GR-` enumeration constants.
;;
;; The checked GPU API (`skia/gpu`) declares many of the same entry points privately, but it
;; wraps each call for its own bookkeeping, such as a per-call Metal autorelease pool. Here, the
;; client is responsible for any such setup.
;;
;; A GPU API's entry points exist only in a Skia library that is built with that API (for
;; example, Metal only on macOS). So, instantiating this module loads the Skia library but does
;; not resolve entry points; each entry point is resolved on its first call, which raises
;; `exn:fail` if the library lacks it, and after which the exported variable refers directly to
;; the foreign procedure. A client that obtains procedures with `dynamic-require` should use
;; `(skia-gpu-procedure 'gr_...)`, which resolves the entry point and returns the foreign
;; procedure.
;;
;; UNSAFE: a wrong pointer, a wrong argument, a use of a released object, or a GL call without
;; the right GL context current can crash Racket or corrupt memory. Ownership follows the
;; SkiaSharp C API: the client must release every object that it creates or references.

(require ffi/unsafe
         racket/promise
         "../private/native-loader.rkt"
         (only-in "../private/gpu-types.rkt"
                  _gr-gl-framebuffer-info
                  make-gr-gl-framebuffer-info
                  gr-gl-framebuffer-info-id
                  gr-gl-framebuffer-info-format
                  gr-gl-framebuffer-info-protected?)
         (only-in "../private/gpu-d3d12-types.rkt"
                  _gr-d3d-backend-context
                  make-gr-d3d-backend-context)
         (only-in "../private/gpu-dxgi-types.rkt"
                  _gr-d3d-texture-info
                  make-gr-d3d-texture-info))

(provide _gr-gl-framebuffer-info
         make-gr-gl-framebuffer-info
         gr-gl-framebuffer-info-id
         gr-gl-framebuffer-info-format
         gr-gl-framebuffer-info-protected?
         _gr-d3d-backend-context
         make-gr-d3d-backend-context
         _gr-d3d-texture-info
         make-gr-d3d-texture-info
         skia-gpu-procedure
         GR-SURFACE-ORIGIN-TOP-LEFT
         GR-SURFACE-ORIGIN-BOTTOM-LEFT)

(void (force native-library))

;; Maps each entry point's name to a procedure that resolves it and returns the foreign procedure
(define resolvers (make-hasheq))

; skia-gpu-procedure : symbol? -> procedure?
;   Returns the foreign procedure for a GPU entry point that this module exports, resolving it if
;   needed; raises `exn:fail` if the library lacks it.
(define (skia-gpu-procedure name)
  (define resolve (hash-ref resolvers name #f))
  (unless resolve
    (raise-argument-error 'skia-gpu-procedure "exported GPU entry-point name" name))
  (resolve))

; define-gpu-entries : syntax transformer
;   Declares and exports lazily resolved entry points: until its first call, each variable holds
;   a procedure that resolves the entry point, and afterward it holds the foreign procedure.
(define-syntax-rule (define-gpu-entries [name type] ...)
  (begin (define-gpu-entry name type) ...))

(define-syntax-rule (define-gpu-entry name type)
  (begin
    (provide name)
    (define (resolve)
      (define proc (get-ffi-obj 'name (car (force native-library)) type))
      (set! name proc)
      proc)
    (hash-set! resolvers 'name resolve)
    (define name (lambda args (apply (resolve) args)))))

;; A callback that looks up a GL function by name, given the context pointer that was passed
;; to `gr_glinterface_assemble_gl_interface`, and returns the function's address
(define _gr-gl-get-proc (_fun _pointer _string/utf-8 -> _pointer))

(define-gpu-entries
  ;; Contexts

  ;; device, queue -> context; for an `id<MTLDevice>` and `id<MTLCommandQueue>`, which the
  ;; caller keeps alive
  [gr_direct_context_make_metal (_fun _pointer _pointer -> _pointer)]
  ;; backend context (a `_gr-d3d-backend-context`, by value) -> context; for an `IDXGIAdapter1`,
  ;; `ID3D12Device`, and `ID3D12CommandQueue`, which the caller keeps alive
  [gr_direct_context_make_direct3d (_fun _gr-d3d-backend-context -> _pointer)]
  ;; GL interface -> context; the interface's GL context must be current
  [gr_direct_context_make_gl (_fun _pointer -> _pointer)]
  ;; context, sync-cpu? -> ok?
  [gr_direct_context_submit (_fun _pointer _stdbool -> _stdbool)]
  [gr_direct_context_flush (_fun _pointer -> _void)]

  ;; GL interfaces

  ;; -> interface for the current GL context, using the platform's usual loader
  [gr_glinterface_create_native_interface (_fun -> _pointer)]
  ;; loader context, loader -> interface for the current GL context
  [gr_glinterface_assemble_gl_interface (_fun _pointer _gr-gl-get-proc -> _pointer)]
  [gr_glinterface_unref (_fun _pointer -> _void)]

  ;; Backend render targets

  ;; width, height, texture info (a pointer to an `id<MTLTexture>`) -> target
  [gr_backendrendertarget_new_metal (_fun _int _int _pointer -> _pointer)]
  ;; width, height, sample count, stencil bits, framebuffer info (a `_gr-gl-framebuffer-info`
  ;; pointer) -> target
  [gr_backendrendertarget_new_gl (_fun _int _int _int _int _pointer -> _pointer)]
  ;; width, height, texture info (a `_gr-d3d-texture-info` pointer) -> target
  [gr_backendrendertarget_new_direct3d (_fun _int _int _pointer -> _pointer)]
  [gr_backendrendertarget_delete (_fun _pointer -> _void)]

  ;; Surfaces

  ;; context, budgeted?, image info, sample count, origin, surface props, mipmapped? -> surface
  [sk_surface_new_render_target (_fun _pointer _stdbool _pointer _int _int _pointer _stdbool
                                      -> _pointer)]
  ;; context, target, origin, color type, color space, surface props -> surface
  [sk_surface_new_backend_render_target (_fun _pointer _pointer _int _int _pointer _pointer
                                              -> _pointer)])

;;;
;;; Enumerations
;;;

;; GrSurfaceOrigin
(define GR-SURFACE-ORIGIN-TOP-LEFT 0)
(define GR-SURFACE-ORIGIN-BOTTOM-LEFT 1)
