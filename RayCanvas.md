# RayCanvas — The Hybrid Renderer Heart

`RayCanvas` is the persistent engine that walks the distance fields and rides the load tide.

## Core Responsibilities

- Owns two HDR storage images (current + previous) for accumulation, TAA, reflections, and RTXGI feedback.
- Adaptive resolution driven by GPU timestamp queries + hysteresis.
- Builds and maintains the shared descriptor set (images, 256-slot materials, audio command buffer, TLAS).
- Chooses and dispatches the hybrid path (compute fields or hardware rays).
- Performs the final vertical-flip blit to the swapchain.
- Tracks smoothed GPU time and emits the beautiful ELLIE status block every ~5 seconds.
- Handles resize, fullscreen, and all the public F-key toggles.
- Recreates resources cleanly when features change.

## Sub-Micron Through Fields & Adaptation

The compute path marches signed distance fields. `RaymarchEpsilon` and step counts (controlled from OptionsMenu) decide how finely the field is sampled. Adaptive resolution automatically lowers the internal render size when load is high, yet previous-frame accumulation + temporal weighting keeps sub-micron features clean and stable.

When the machine has headroom, scale goes up (supersampling) so the same fine fields are evaluated at higher effective resolution. This is zero-cost sub-micron: the precision lives in the field math and the accumulation, not in brute-force pixel count.

## Hybrid Paths

- **Compute (default)**: Pure SDF raymarching / procedural in `CANVAS.comp`. Flexible. Excellent for complex fields and analog modulation.
- **Hardware RT (F2)**: Full SBT ray tracing with `UniversalPrimitive` TLAS. RTXGI (F3) adds global illumination that plays beautifully with the fields.

Both paths receive identical push constants and the same descriptor set. The canvas (or ray shaders) decides what to do with the data.

## The Breath & The Voice

Every frame RayCanvas calls Pipeline dispatch with the full living state. The shader can write audio commands back into the mapped buffer — the canvas literally speaks.

The 5-second status log (CAPTAIN AMOURANTH style) shows FPS, render vs window resolution, adaptive scale, GPU load, VRAM reality, and the state of every feature flag. Debugging the fields at sub-micron scale becomes a breeze.

## Toggles & Lifecycle

F1–F7 directly flip options that affect field marching, hybrid choice, accumulation, and post. Resize and fullscreen are automatic.

Created once after Vulkan bootstrap. Lives the entire run. Destruction waits idle and releases TLAS, queries, descriptors, HDR images, and materials in the right order.

See: [Pipeline](Pipeline), [CANVAS.comp](CANVAS.comp), [OptionsMenu](OptionsMenu), [AMOURANTHRTX](AMOURANTHRTX) (for TLAS and primitives)

AMOURANTH FOREVER 💖