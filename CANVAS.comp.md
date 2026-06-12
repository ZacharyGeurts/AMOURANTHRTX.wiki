# CANVAS.comp — The One File (Universal Canvas)

This is the heart. When you want a new world, you edit (or replace the .spv of) this file.

It is a pure compute shader (local_size 16×16) that writes directly into the HDR storage image.

## What It Receives (via push constants + descriptors)

- Full camera (pos, quat, FOV, near/far, aspect)
- Time + frame seed
- All post + living world params (sun/moon/wind/fog etc.)
- Current + previous HDR images
- 256-slot material library (SSBO)
- TLAS (when hardware RT path is active)
- Audio command buffer (write-only from shader side)

## Typical Structure (current Amouranth edition)

- Huge set of `#define` constants for the stylized character (skin, vivid red-pink shirt with V-neck + quad bulges, denim jorts, cowboy hat felt/leather, red hair waves, stockings, heels, jiggle/breath/arm-sway parameters, etc.).
- SDF primitives (sdSphere, sdCapsule, sdEllipsoid, sdCylinder, sdCappedCone) + noise3.
- `map(vec3 pos)` that assembles the full scene using transformed capsules/ellipsoids/unions, driven by `jumpOffset()`, breathing, sway, etc. from `pc.totalTime` and input.
- Raymarching loop with early-out, normal estimation, material lookup + shading, post hints.
- Writes to `outputImage` (additive for accumulation when enabled).
- Can also write audio commands.

When F2 hardware RT is active, the ray-tracing shaders (raygen.rgen etc.) take over instead — they still receive the same push constants and material/TLAS bindings.

## Why One File Works

All dynamic state arrives every frame through the push. No recompiles needed for camera moves, time, or living world changes. Hot-swap the whole `.spv` and the engine becomes a completely different program.

Other canvases in the same folder (Mandelbulb3Ddiamond, Frosted, Flowers, GreenWaves, Birthstones, tributes, etc.) follow the same contract and can be dropped in as `CANVAS.spv`.

## Sub-Micron Detail

Fine epsilon, high max steps, 64-bit float features, accumulation, and adaptive scaling let the SDFs resolve detail well below pixel scale without destroying performance.

AMOURANTH FOREVER 💖

See also: [Pipeline](Pipeline) (how it is dispatched), [RayCanvas](RayCanvas) (the targets and loop), [Materials](Materials).