#lang racket/base

;;;
;;; Metal Layer Presentation
;;;

;; Manages CAMetalLayer hosts, drawable leases, and presentation.
;; Provides the macOS presentation system used by GPU windows.

;; macOS GUI-only native adapter. Dynamically loaded by skia/gpu-gui, never by
;; CPU/offscreen imports. Raw objects remain private and creator-thread checked.
(require ffi/unsafe skia/private/gpu-native-scope skia/private/gpu-metal-handles skia/private/gpu-provider
         "gpu-presenter-timing.rkt" "gpu-cocoa-trace.rkt"
         (submod skia/private/gpu-presenter adapter-internals))
(provide make-metal-layer-host
         metal-layer-measure metal-layer-acquire! metal-layer-present! metal-layer-release!
         metal-layer-finish! metal-layer-close! metal-layer-info metal-drawable-texture
           metal-drawable-info)

;;;
;;; Layer Update Experiments
;;;

; current-metal-skip-unchanged-layer-setters : (parameter/c boolean?)
;   Enables a private experiment, independently of timing, only when explicitly requested.
(define current-metal-skip-unchanged-layer-setters
  (make-parameter (equal? (getenv "SKIA_METAL_SKIP_UNCHANGED_LAYER_SETTERS") "1")))

; current-metal-skip-empty-layer-transactions : (parameter/c boolean?)
;   Also omits an empty update transaction when the unchanged-setter experiment is enabled.
(define current-metal-skip-empty-layer-transactions
  (make-parameter (equal? (getenv "SKIA_METAL_SKIP_EMPTY_LAYER_TRANSACTIONS") "1")))

; metal-layer-setter-needed? : (-> boolean?) -> boolean?
;   Keeps the default setter path without extra reads; the experiment checks current native values.
(define (metal-layer-setter-needed? unchanged?)
  (or (not (current-metal-skip-unchanged-layer-setters)) (not (unchanged?))))

; call-with-metal-layer-update : (-> boolean?) (-> any) -> any
;   Skips a whole unchanged update only with both opt-ins; other modes do no preflight reads.
(define (call-with-metal-layer-update unchanged? update)
  (if (and (current-metal-skip-unchanged-layer-setters)
           (current-metal-skip-empty-layer-transactions)
           (unchanged?))
      (void)
      (update)))

(module+ test-support
  (provide current-metal-skip-unchanged-layer-setters current-metal-skip-empty-layer-transactions
           metal-layer-setter-needed? call-with-metal-layer-update))

;;;
;;; Layer Host and Drawable Records
;;;

(define-cstruct _ca-size ([width _double] [height _double]))
;; Fields:
;;   width and height: double-precision Core Animation size components in the units expected by the
;;   receiving property. Native order is width then height.

(define-cstruct _ca-rect ([x _double] [y _double] [width _double] [height _double]))
;; Fields:
;;   x and y: double-precision rectangle origin. width and height: double-precision extents. Layout
;;   flattens the native origin/size pair in Core Graphics order.

(struct metal-layer-host
  (owner scope view [layer #:mutable] queue [space #:mutable] identity ops
         [live #:mutable] [presents #:mutable] [last-buffer #:mutable]))
;; Fields:
;;   owner: creator thread. scope: native activation scope. view: host view pointer. layer: mutable
;;   retained CAMetalLayer. queue: Metal command queue. space: optional retained color space.
;;   identity: host identity; ops: injected platform operations.
;;   live: mutable drawable-lease bookkeeping. presents: presentation count. last-buffer:
;;   retained/latest submission bookkeeping. Native drawable and layer ownership must outlive
;;   submitted GPU work.

(struct metal-drawable (host [pointer #:mutable] texture info [presented? #:mutable]))
;; Fields:
;;   host: owning layer host. pointer: mutable retained drawable pointer, cleared after release.
;;   texture: borrowed texture pointer whose lifetime is bounded by the drawable. info: detached
;;   dimensions/configuration. presented?: mutable flag preventing duplicate presentation.

;;;
;;; Owned Layer Construction and Frame Operations
;;;

;; Procedures in ops are short synchronous callouts; user rendering never runs
;; with a Cocoa autorelease pool pushed. Method IMPs returning CGRect use the
;; platform's normal C ABI (including x86_64 struct-return conventions).

; make-metal-layer-host : any/c any/c -> any
;   Retains a view-backed Metal layer and its queue resources for owner-thread presentation.
(define (make-metal-layer-host context view)
  (unless (and (eq? (system-type 'os) 'macosx) (= (ctype-sizeof _pointer) 8))
    (gpu-unavailable 'metal-presentation-platform "Metal presentation requires 64-bit macOS"))
  (define objc (ffi-lib "/usr/lib/libobjc.A.dylib"))
  (define quartz (ffi-lib "/System/Library/Frameworks/QuartzCore.framework/QuartzCore"))
  (define cg (ffi-lib "/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics"))
  (define main? (get-ffi-obj "pthread_main_np" #f (_fun -> _int)))
  (unless (= (main?) 1)
    (error 'gpu-presenter "AppKit/Metal layer access requires the macOS main OS thread"))
  (define sel (get-ffi-obj "sel_registerName" objc (_fun _string/utf-8 -> _pointer)))
  (define cls (get-ffi-obj "objc_getClass" objc (_fun _string/utf-8 -> _pointer)))
  (define obj-cls (get-ffi-obj "object_getClass" objc (_fun _pointer -> _pointer)))
  (define method-imp (get-ffi-obj "class_getMethodImplementation" objc (_fun _pointer _pointer ->
    _pointer)))
  (define ptr0 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer -> _pointer)))
  (define void0 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer -> _void)))
  (define ptr1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _pointer -> _void)))
  (define bool0 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer -> _int8)))
  (define bool1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _int8 -> _void)))
  (define uint0 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer -> _uintptr)))
  (define uint1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _uintptr -> _void)))
  (define double0 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer -> _double)))
  (define double1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _double -> _void)))
  (define responds (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _pointer -> _int8)))
  (define size1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _ca-size -> _void)))
  (define rect1 (get-ffi-obj "objc_msgSend" objc (_fun _pointer _pointer _ca-rect -> _void)))
  (define push (get-ffi-obj "objc_autoreleasePoolPush" objc (_fun -> _pointer)))
  (define pop (get-ffi-obj "objc_autoreleasePoolPop" objc (_fun _pointer -> _void)))
  (define create-space (get-ffi-obj "CGColorSpaceCreateWithName" cg (_fun _pointer -> _pointer)))
  (define release-space (get-ffi-obj "CGColorSpaceRelease" cg (_fun _pointer -> _void)))
  (define srgb (get-ffi-obj "kCGColorSpaceSRGB" cg _pointer))
  (define scope (make-gpu-native-scope push pop))
  (define cocoa-trace #f)
  (define (get p name) (ptr0 p (sel name)))
  (define (act p name) (void0 p (sel name)))
  (define (put p name arg) (ptr1 p (sel name) arg))
  (define (has? p name) (not (zero? (responds p (sel "respondsToSelector:") (sel name)))))
  (define (rect-get p name)
    (define s (sel name))
    ((cast (method-imp (obj-cls p) s) _pointer (_fun _pointer _pointer -> _ca-rect)) p s))
  (define (size-get p name)
    (define s (sel name))
    ((cast (method-imp (obj-cls p) s) _pointer (_fun _pointer _pointer -> _ca-size)) p s))
  (define (backing-rect p rectangle)
    (define s (sel "convertRectToBacking:"))
    ((cast (method-imp (obj-cls p) s) _pointer (_fun _pointer _pointer _ca-rect -> _ca-rect)) p s
      rectangle))
  (define transaction (cls "CATransaction"))
  (define layer-class (cls "CAMetalLayer"))
  (unless (and transaction layer-class view) (gpu-unavailable 'metal-layer
    "Cocoa layer classes/view unavailable"))
  (define (without-animation thunk)
    (dynamic-wind (lambda () (act transaction "begin"))
      (lambda () (bool1 transaction (sel "setDisableActions:") 1) (thunk))
      (lambda ()
        (with-metal-presenter-timing 'metal-layer-commit (act transaction "commit")))))
  (define (observe-state h phase [metrics #f] [drawable #f])
    (record-metal-presenter-state!
     (metal-layer-host-identity h) phase
     (lambda ()
       ;; All getters run in the existing owner-thread native scope. No retained native objects
       ;; enter a log record, and no observation changes visibility, geometry, or frame decisions.
       (define layer (metal-layer-host-layer h))
       (define window (get view "window"))
       (define (rectangle p name)
         (define r (rect-get p name))
         (list (ca-rect-x r) (ca-rect-y r) (ca-rect-width r) (ca-rect-height r)))
       (define size (size-get layer "drawableSize"))
       (define occlusion (and window (uint0 window (sel "occlusionState"))))
       (hasheq 'frame (rectangle layer "frame")
               'skip_unchanged_setters (current-metal-skip-unchanged-layer-setters)
               'skip_empty_transactions (current-metal-skip-empty-layer-transactions)
               'bounds (rectangle layer "bounds")
               'view_bounds (rectangle view "bounds")
               'contents_scale (double0 layer (sel "contentsScale"))
               'drawable_size (list (ca-size-width size) (ca-size-height size))
               'requested_drawable_size
               (and metrics (list (hash-ref metrics 'pixel_width)
                                  (hash-ref metrics 'pixel_height)))
               'window_backing_scale (and window (double0 window (sel "backingScaleFactor")))
               'window_present (and window #t)
               'window_occlusion_state occlusion
               'occlusion_visible (and occlusion (bitwise-bit-set? occlusion 1))
               'window_visible (and window (not (zero? (bool0 window (sel "isVisible")))))
               'window_minimized (and window (not (zero? (bool0 window (sel "isMiniaturized")))))
               'window_key (and window (not (zero? (bool0 window (sel "isKeyWindow")))))
               'view_hidden (not (zero? (bool0 view (sel "isHiddenOrHasHiddenAncestor"))))
               'live_drawables (metal-layer-host-live h)
               'presents_requested (metal-layer-host-presents h)
               'drawable_id (and drawable (uint0 drawable (sel "drawableID")))
               'display_sync_enabled (not (zero? (bool0 layer (sel "displaySyncEnabled"))))
               'presents_with_transaction
               (not (zero? (bool0 layer (sel "presentsWithTransaction"))))))))
  (define (measure h)
    (define bounds (rect-get view "bounds"))
    (define pixels (backing-rect view bounds))
    (define window (get view "window"))
    (define visible?
      (and window (zero? (bool0 view (sel "isHiddenOrHasHiddenAncestor")))
           (not (zero? (bool0 window (sel "isVisible"))))
           (zero? (bool0 window (sel "isMiniaturized")))))
    (presentation-metrics
     (max 0 (inexact->exact (round (ca-rect-width pixels))))
     (max 0 (inexact->exact (round (ca-rect-height pixels))))
     (ca-rect-width bounds) (ca-rect-height bounds) #:visible? (and visible? #t)))
  (define (frame-matches? layer bounds)
    (define frame (rect-get layer "frame"))
    (and (= (ca-rect-x frame) (ca-rect-x bounds))
         (= (ca-rect-y frame) (ca-rect-y bounds))
         (= (ca-rect-width frame) (ca-rect-width bounds))
         (= (ca-rect-height frame) (ca-rect-height bounds))))
  (define (size-matches? layer m)
    (define size (size-get layer "drawableSize"))
    (and (= (ca-size-width size) (hash-ref m 'pixel_width))
         (= (ca-size-height size) (hash-ref m 'pixel_height))))
  (define (layer-unchanged? h m)
    ;; Preflight runs in the existing atomic owner-thread scope, before opening a transaction.
    (define layer (metal-layer-host-layer h))
    (define bounds (rect-get view "bounds"))
    (define window (get view "window"))
    (define scale (if window (double0 window (sel "backingScaleFactor")) 1.0))
    (and (frame-matches? layer bounds)
         (= (double0 layer (sel "contentsScale")) scale)
         (size-matches? layer m)))
  (define (resize-in-transaction h m)
    (without-animation
     (lambda ()
       (define layer (metal-layer-host-layer h))
       (define bounds (rect-get view "bounds"))
       ;; Compare the model properties, not cached requests, so actual changes still take effect.
       (when (metal-layer-setter-needed? (lambda () (frame-matches? layer bounds)))
         (with-metal-presenter-timing 'metal-layer-frame
           (rect1 layer (sel "setFrame:") bounds)))
       (define window (get view "window"))
       (define scale (if window (double0 window (sel "backingScaleFactor")) 1.0))
       (when (metal-layer-setter-needed?
              (lambda () (= (double0 layer (sel "contentsScale")) scale)))
         (with-metal-presenter-timing 'metal-layer-scale
           (double1 layer (sel "setContentsScale:") scale)))
       (when (metal-layer-setter-needed? (lambda () (size-matches? layer m)))
         (with-metal-presenter-timing 'metal-layer-drawable-size
           (size1 layer (sel "setDrawableSize:")
                  (make-ca-size (exact->inexact (hash-ref m 'pixel_width))
                                (exact->inexact (hash-ref m 'pixel_height)))))))))
  (define (resize h m)
    (call-with-metal-layer-update (lambda () (layer-unchanged? h m))
                                 (lambda () (resize-in-transaction h m))))
  (define (acquire h m)
    (observe-state h 'before-update m)
    (with-metal-presenter-timing 'metal-layer-updates (resize h m))
    (observe-state h 'after-update m)
    (define layer (metal-layer-host-layer h))
    ;; nextDrawable can block for drawable-pool backpressure. This is not an
    ;; explicit GPU-completion wait, nor a promise of nonblocking acquisition.
    (define (next-drawable)
      (with-metal-presenter-timing 'metal-next-drawable (get layer "nextDrawable")))
    (define drawable
      (if cocoa-trace
          (dynamic-wind
            (lambda ()
              (record-cocoa-presenter-trace! cocoa-trace 'before-next-drawable (get view "window")))
            next-drawable
            (lambda ()
              (record-cocoa-presenter-trace! cocoa-trace 'after-next-drawable (get view "window"))))
          (next-drawable)))
    (observe-state h 'after-acquire m drawable)
    (and drawable
         (let ()
           (get drawable "retain")
           (with-handlers ([(lambda (_) #t) (lambda (e) (act drawable "release") (raise e))])
             (define texture (get drawable "texture"))
             (unless texture (error 'gpu-presenter "Metal drawable has no texture"))
             (unless (not (zero? (bool0 layer (sel "framebufferOnly"))))
               (error 'gpu-presenter "Metal layer is not framebuffer-only"))
             (define w (uint0 texture (sel "width")))
             (define ht (uint0 texture (sel "height")))
             (unless (and (= w (hash-ref m 'pixel_width)) (= ht (hash-ref m 'pixel_height))
                          (= (uint0 texture (sel "pixelFormat")) 80)
                          (= (uint0 texture (sel "sampleCount")) 1))
               (error 'gpu-presenter
                 "drawable extent, BGRA8 format or sample count disagrees with layer"))
             (set-metal-layer-host-live! h (add1 (metal-layer-host-live h)))
             (metal-drawable h drawable texture
               (hasheq 'width w 'height ht 'pixel_format "BGRA8Unorm" 'metal_pixel_format 80
                       'framebuffer_only #t 'color_space "sRGB" 'texture_sample_count 1
                       'origin "top-left" 'backend "metal" 'target_identity (metal-layer-host-identity
                         h)
                       'presentation_path "CAMetalLayer/same-Ganesh-queue"
                       'acquisition_may_block #t)
               #f)))))
  (define (present h token)
    (define drawable (metal-drawable-pointer token))
    (unless (and drawable (not (metal-drawable-presented? token)))
      (error 'gpu-presenter "drawable is retired or already presented"))
    (define command (get (metal-layer-host-queue h) "commandBuffer"))
    (unless command (error 'gpu-presenter "Metal presentation command buffer creation failed"))
    ;; Ganesh has already flush/submit'ed to THIS exact MTLCommandQueue. Its
    ;; rendering and this presentation buffer are ordered without a CPU fence.
    (set-metal-drawable-presented?! token #t)
    (put command "presentDrawable:" drawable)
    (act command "commit")
    ;; Keep one bounded completion reference for teardown. The previous
    ;; committed buffer is still owned by the native queue while executing.
    ;; This is not a per-frame wait or a public completion API.
    (get command "retain")
    (define previous (metal-layer-host-last-buffer h))
    (set-metal-layer-host-last-buffer! h command)
    (when previous (act previous "release"))
    (when (= (uint0 command (sel "status")) 5)
      (error 'gpu-presenter "Metal presentation command buffer reported an immediate error"))
    (set-metal-layer-host-presents! h (add1 (metal-layer-host-presents h)))
    (void))
  (define (release h token)
    (define p (metal-drawable-pointer token))
    (when p
      (set-metal-drawable-pointer! token #f)
      (set-metal-layer-host-live! h (sub1 (metal-layer-host-live h)))
      (act p "release")
      (observe-state h 'after-release)))
  (define (finish h)
    (define command (metal-layer-host-last-buffer h))
    (when command
      ;; Teardown, never the normal frame path. Ganesh's own destructor need
      ;; not track presentation buffers created by this adapter, so wait for
      ;; our last same-queue request before detaching the layer/queue owner.
      (act command "waitUntilCompleted")
      (when (= (uint0 command (sel "status")) 5)
        (error 'gpu-presenter-close! "Metal presentation buffer failed asynchronously"))
      (set-metal-layer-host-last-buffer! h #f)
      (act command "release")))
  (define (close h)
    (unless (zero? (metal-layer-host-live h)) (error 'gpu-presenter
      "live Metal drawable during layer teardown"))
    (finish h)
    (close-cocoa-presenter-trace! cocoa-trace)
    (define p (metal-layer-host-layer h))
    (when p
      (set-metal-layer-host-layer! h #f)
      (without-animation (lambda () (act p "removeFromSuperlayer")))
      (act p "release")
      (act (metal-layer-host-view h) "release")
      (define space (metal-layer-host-space h))
      (set-metal-layer-host-space! h #f)
      (when space (release-space space))))
  (call-with-metal-handles context
   (lambda (device queue)
     (parameterize ([current-gpu-native-scope scope])
       (call-with-gpu-native-scope
        (lambda ()
          (define layer #f) (define space #f) (define retained-view? #f) (define ok? #f)
          (dynamic-wind
            void
            (lambda ()
              (get view "retain") (set! retained-view? #t)
              (set! layer (get (get layer-class "alloc") "init"))
              (unless layer (gpu-unavailable 'metal-layer "CAMetalLayer creation returned null"))
              (set! space (create-space srgb))
              (unless space (error 'gpu-presenter "sRGB layer color-space creation failed"))
              (put layer "setDevice:" device)
              (uint1 layer (sel "setPixelFormat:") 80)
              (put layer "setColorspace:" space)
              (bool1 layer (sel "setFramebufferOnly:") 1)
              (bool1 layer (sel "setOpaque:") 1)
              (bool1 layer (sel "setMasksToBounds:") 1)
              (when (has? layer "setAllowsNextDrawableTimeout:")
                (bool1 layer (sel "setAllowsNextDrawableTimeout:") 1))
              (when (has? layer "setMaximumDrawableCount:")
                (uint1 layer (sel "setMaximumDrawableCount:") 3))
              (bool1 view (sel "setWantsLayer:") 1)
              (define root (get view "layer"))
              (unless root (error 'gpu-presenter "Racket NSView has no backing layer"))
              ;; Do not replace Racket's layer/delegate. Our sublayer does not
              ;; intercept the widget's mouse/keyboard event delivery.
              (without-animation (lambda () (put root "addSublayer:" layer)))
              (define h (metal-layer-host (current-thread) scope view layer queue space
                          (symbol->string (gensym 'metal-layer))
                          (hasheq 'libraries (list objc quartz cg) 'main? main? 'measure measure
                            'acquire acquire
                                  'present present 'release release 'finish finish 'close close) 0 0
                                    #f))
              (set! cocoa-trace (make-cocoa-presenter-trace (metal-layer-host-identity h)))
              (set! ok? #t) h)
            (lambda ()
              (unless ok?
                (when layer (act layer "removeFromSuperlayer") (act layer "release"))
                (when retained-view? (act view "release"))
                (when space (release-space space)))))))))))

;;;
;;; Checked Layer Dispatch
;;;

; layer-call : symbol? metal-layer-host? any/c any/c ... -> any
;   Dispatches a layer operation under the host's ownership and native activation checks.
(define (layer-call who h name . args)
  (unless (metal-layer-host? h) (raise-argument-error who "private Metal layer host" h))
  (unless (and (eq? (current-thread) (metal-layer-host-owner h))
               (= ((hash-ref (metal-layer-host-ops h) 'main?)) 1))
    (error who "Metal layer operations require their owner and the macOS main OS thread"))
  (unless (or (eq? name 'close) (metal-layer-host-layer h)) (error who "Metal layer is closed"))
  (parameterize ([current-gpu-native-scope (metal-layer-host-scope h)])
    (call-with-gpu-native-scope
     (lambda () (apply (hash-ref (metal-layer-host-ops h) name) h args)))))

; metal-layer-measure : metal-layer-host? -> any
;   Copies the layer's current drawable and logical extents into detached presentation metrics.
(define (metal-layer-measure h)
  (with-metal-presenter-timing 'metal-measure (layer-call 'gpu-presenter h 'measure)))

; metal-layer-acquire! : metal-layer-host? any/c -> any
;   Acquires and tracks one retained drawable lease for the measured frame configuration.
(define (metal-layer-acquire! h m)
  (with-metal-presenter-timing 'metal-acquire (layer-call 'gpu-presenter h 'acquire m)))

; metal-layer-present! : metal-layer-host? metal-drawable? -> any
;   Queues presentation of a live drawable once and updates submission bookkeeping.
(define (metal-layer-present! h token)
  (unless (eq? h (metal-drawable-host token)) (error 'gpu-presenter "foreign Metal drawable"))
  (with-metal-presenter-timing 'metal-present (layer-call 'gpu-presenter h 'present token)))

; metal-layer-release! : metal-layer-host? metal-drawable? -> any
;   Releases the retained drawable and invalidates its borrowed texture access.
(define (metal-layer-release! h token)
  (unless (eq? h (metal-drawable-host token)) (error 'gpu-presenter "foreign Metal drawable"))
  (with-metal-presenter-timing 'metal-release-drawable
    (layer-call 'gpu-presenter h 'release token)))

; metal-layer-finish! : metal-layer-host? -> any
;   Completes outstanding layer submission work before resources can be retired.
(define (metal-layer-finish! h) (layer-call 'gpu-presenter-close! h 'finish))

; metal-layer-close! : metal-layer-host? -> any
;   Releases layer-owned native objects only after live drawable work has been settled.
(define (metal-layer-close! h) (layer-call 'gpu-presenter-close! h 'close))

; metal-layer-info : metal-layer-host? -> hash?
;   Copies layer identity, live leases, and presentation counters for diagnostics.
(define (metal-layer-info h)
  (hasheq 'layer_closed (not (metal-layer-host-layer h)) 'live_drawables (metal-layer-host-live h)
          'presents_requested (metal-layer-host-presents h)
          'pending_presentation_buffers (if (metal-layer-host-last-buffer h) 1 0)
          'presentation_path "CAMetalLayer/same-Ganesh-queue"
          'acquisition_may_block #t 'visible_pixels_verified #f))
