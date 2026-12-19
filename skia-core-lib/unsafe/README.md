# Explicitly unsafe modules

These small public facade modules expose native access that cannot be made safe
by ordinary Racket argument checks. They are separate from the default `skia`
import and forward to the private implementations.

| Module | Contents and caller obligations |
| --- | --- |
| [gpu-metal.rkt](gpu-metal.rkt) | Exports `make-metal-external-texture` and `call-with-gpu-metal-device`. Supplied Objective-C objects must be live and implement the documented protocols. |
| [native.rkt](native.rkt) | Exports the Skia C entry points that the binding declares, as unchecked foreign procedures, plus the record layouts and `SK-` enumeration constants. Callers manage every native object's lifetime. |
| [gpu.rkt](gpu.rkt) | Exports the Skia C entry points for GPU contexts, GPU surfaces, and Metal, Direct3D, and OpenGL backend render targets, as unchecked foreign procedures resolved on first call, plus the `_gr-gl-framebuffer-info`, `_gr-d3d-backend-context`, and `_gr-d3d-texture-info` layouts and `GR-` constants. Callers manage every native object's lifetime and any native setup, such as a current GL context. |
| [harfbuzz.rkt](harfbuzz.rkt) | Exports the HarfBuzz C entry points that the binding declares, as unchecked foreign procedures, plus record layouts. Callers destroy every object they create. |
| [gpu-d3d12.rkt](gpu-d3d12.rkt) | Exports `make-d3d12-external-texture` and `call-with-gpu-d3d12-device`. Supplied COM pointers must be live objects of the documented interface types. |

A protocol or interface query cannot validate an arbitrary address or resurrect
a freed object. Read the complete ownership, device-affinity, synchronization,
and scope requirements in [Metal interoperability](../docs/GPU-METAL-INTEROP.md)
or [Direct3D interoperability](../docs/GPU-D3D12-INTEROP.md) before using these
entry points. Ordinary applications should begin with the checked
[GPU API](../gpu.rkt) and [interoperability facade](../gpu-interop.rkt).
