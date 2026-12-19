#lang scribble/manual

@(require (for-label racket/base racket/contract (except-in ffi/unsafe ->)
                     skia/unsafe/native skia/unsafe/gpu skia/unsafe/harfbuzz
                     skia/bidi))

@title[#:tag "skia-unsafe-native"]{Direct Native Access}

These libraries give trusted clients direct access to the native Skia
(including GPU) and HarfBuzz functions that the bindings use, without the checking, auditing, and
lifetime management of the rest of the API. They suit a client that manages
native objects itself and makes many small calls, such as a drawing backend for
another graphics library. The bidirectional-text library supplies the
algorithm that the bindings use to order mixed-direction text.

@section{Skia's C API}

@defmodule[skia/unsafe/native]

The library is explicitly unsafe. Passing a wrong pointer or argument, or using
a released object, can crash the process or corrupt memory.

The library exports each SkiaSharp C function that the bindings use, under its
C name (such as @racketidfont{sk_canvas_draw_path}), as a foreign procedure that
accepts the C function's arguments in order. Pointers to records and byte
strings are passed as plain pointers, so a client can pass memory that it
allocates itself. The ownership rules are those of the SkiaSharp C API: the
client must release every object that it creates or references, using the
matching C function.

The library also exports the record layouts that the bindings use, as defined
by @racket[define-cstruct]; for example, @racketidfont{_sk-rect},
@racketidfont{_sk-image-info}, @racketidfont{_sk-font-metrics}, and
@racketidfont{_sk-pdf-metadata}, with their constructors and accessors. Finally,
it exports enumeration values as constants whose names start with
@racketidfont{SK-}: blend modes (such as @racketidfont{SK-BLEND-SRC-OVER}), paint
styles, stroke caps and joins, path fill types, clip operations, shader tile
modes, color types, alpha types, text encodings, font edging, font hinting, and
font slants.

Instantiating the library loads the selected Skia library (see
@secref["skia-native-libraries"]) and checks its ABI version and the record
layouts, raising @racket[exn:fail] if any of those steps fails. Each function is
resolved on its first call, after which the exported variable refers directly
to the foreign procedure.

@defproc[(skia-native-procedure [name symbol?]) procedure?]{
Returns the foreign procedure for the C function @racket[name], resolving it if
needed. Use this function instead of @racket[dynamic-require] to obtain a
function, since @racket[dynamic-require] can return the procedure that resolves
the function on its first call, which adds overhead to every call.
}

@defproc[(skia-native-library) ffi-lib?]{
Returns the loaded Skia library, for use with @racket[get-ffi-obj] to access C
functions that this module does not export. The caller is responsible for
supplying each function's correct type.
}

@section{Skia's GPU C API}

@defmodule[skia/unsafe/gpu]

The library is explicitly unsafe. Passing a wrong pointer or argument, using a
released object, or calling a function for an OpenGL context when that context
is not current can crash the process or corrupt memory.

Like @racketmodname[skia/unsafe/native], the library exports SkiaSharp C
functions under their C names as foreign procedures, with pointers to records
passed as plain pointers. The functions are those for creating and flushing GPU
contexts, for creating surfaces on the GPU, and for wrapping a native render
target, such as a Metal texture, a Direct3D resource, or an OpenGL framebuffer, so that Skia can draw
to it:

@itemlist[

 @item{contexts: @racketidfont{gr_direct_context_make_metal},
       @racketidfont{gr_direct_context_make_direct3d},
       @racketidfont{gr_direct_context_make_gl},
       @racketidfont{gr_direct_context_flush}, and
       @racketidfont{gr_direct_context_submit};}

 @item{OpenGL interfaces: @racketidfont{gr_glinterface_create_native_interface},
       @racketidfont{gr_glinterface_assemble_gl_interface}, whose second
       argument is a Racket procedure that takes a context pointer and a
       function name as a string and returns the function's address, and
       @racketidfont{gr_glinterface_unref};}

 @item{backend render targets: @racketidfont{gr_backendrendertarget_new_metal},
       @racketidfont{gr_backendrendertarget_new_direct3d},
       @racketidfont{gr_backendrendertarget_new_gl}, and
       @racketidfont{gr_backendrendertarget_delete}; and}

 @item{surfaces: @racketidfont{sk_surface_new_render_target} and
       @racketidfont{sk_surface_new_backend_render_target}.}

]

The ownership rules are those of the SkiaSharp C API, and the client is
responsible for any setup that a native API needs around a call, such as making
an OpenGL context current. The library also exports the
@racketidfont{_gr-gl-framebuffer-info} record layout, whose fields are a
framebuffer object's name, its internal format, and whether it is protected,
with its constructor and accessors; the
@racketidfont{_gr-d3d-backend-context} and @racketidfont{_gr-d3d-texture-info}
record layouts with their constructors, where a
@racketidfont{_gr-d3d-backend-context} is passed to
@racketidfont{gr_direct_context_make_direct3d} by value; and the surface-origin
constants @racketidfont{GR-SURFACE-ORIGIN-TOP-LEFT} and
@racketidfont{GR-SURFACE-ORIGIN-BOTTOM-LEFT}.

A GPU API's functions exist only in a Skia library that supports the API, such
as Metal on Mac OS. Instantiating the library loads the selected Skia library,
but it does not resolve functions: each function is resolved on its first call,
which raises @racket[exn:fail] if the Skia library lacks it, and after which the
exported variable refers directly to the foreign procedure.

@defproc[(skia-gpu-procedure [name symbol?]) procedure?]{
Like @racket[skia-native-procedure], returns the foreign procedure for the C
function @racket[name], which must be one that the library exports, resolving
it if needed.
}

@section{HarfBuzz's C API}

@defmodule[skia/unsafe/harfbuzz]

The library is explicitly unsafe. Passing a wrong pointer or argument, or using
a destroyed object, can crash the process or corrupt memory.

The library exports each HarfBuzz C function that the bindings use, under its C
name (such as @racketidfont{hb_shape}), as a foreign procedure. Byte strings are
passed as plain pointers. The client must destroy every object that it creates.
The library also exports the @racketidfont{_hb-glyph-info},
@racketidfont{_hb-glyph-position}, and @racketidfont{_hb-feature} record
layouts and the constants @racketidfont{hb-memory-mode-duplicate},
@racketidfont{hb-direction-ltr}, and @racketidfont{hb-direction-rtl}.

The HarfBuzz library is the one that accompanies Skia, loaded in the same way
as for the bindings' own text shaping. On Linux, it is isolated from any other
HarfBuzz library in the process. Instantiating the library loads the HarfBuzz
library, checks its version, and resolves every function, raising
@racket[exn:fail] if any of those steps fails.

@defproc[(harfbuzz-native-library) ffi-lib?]{
Returns the loaded HarfBuzz library, for use with @racket[get-ffi-obj] to
access C functions that this module does not export, such as the functions for
font callbacks. The caller is responsible for supplying each function's
correct type.
}

@section{Bidirectional Text}

@defmodule[skia/bidi]

The library implements the Unicode bidirectional algorithm (UAX #9) in Racket.
It needs no native library.

@defproc[(bidi-resolve-levels [str string?]
                              [direction (or/c 'auto 'ltr 'rtl) 'auto]
                              [#:line-breaks line-breaks
                                             (or/c #f (listof exact-nonnegative-integer?))
                                             #f])
         (values (vectorof exact-nonnegative-integer?) (or/c 'ltr 'rtl))]{
Resolves the embedding level of each character in @racket[str], which is
treated as one paragraph, and returns a vector with one level per character
along with the paragraph's base direction. An odd level is right-to-left. The
base direction is @racket[direction] or, when @racket[direction] is
@racket['auto], determined from the paragraph's first strong character.
Formatting characters stay in the result. If @racket[line-breaks] is a list,
it gives the character indices at which lines end, and levels are adjusted at
the end of each line as UAX #9 specifies.
}

@defproc[(bidi-reorder-items [items list?]
                             [level-of (any/c . -> . exact-nonnegative-integer?)])
         list?]{
Reorders @racket[items], which are in logical order, into visual order, where
@racket[level-of] returns an item's level. Each item should cover characters
at a single level; the client is responsible for ordering the content of each
right-to-left item.
}

@defproc[(bidi-class [ch (or/c char? exact-nonnegative-integer?)]) symbol?]{
Returns the bidirectional class of a character or code point as a symbol, such
as @racket['L], @racket['R], or @racket['AL].
}
