# Pipeline — Push Constants, Dispatch & The Breath

The `Pipeline` namespace is where the **one file to rule them all** magic happens.

It owns:
- Compute pipeline (`CANVAS`)
- Ray-tracing pipeline + full SBT construction
- The massive unified `PushConstants` struct
- Audio command buffer (shader → host)
- High-level dispatch that chooses the active technique
- Shader module loading (multi-path search for hot-swapping .spv)

## Push Constants — Everything, Every Frame

A single `alignas(16)` struct pushed to **all** stages (compute + raygen/miss/closest).

Contains (roughly):
- time, enableHardwareRT, enableRTXGI, frameSeed
- cameraPos + quat + FOV + planes + aspect
- exposure, vignette, bloom params, tonemapMode, contrast, saturation, gamma
- sun/moon/wind/fog/dayNight/clouds (living world)
- raymarch controls (maxDist, epsilon, maxSteps)
- input: controller bitfield, sticks, triggers, mouse delta/normalized/wheel

**Why push constants?** Zero binding cost, visible to every stage at once, coherent, tiny (~300 bytes), perfect for per-frame "breath".

## Audio Command Block

16 slots. Shader writes magic floats:
- `AUDIO_CMD_PLAY (0.8)`, `VOLUME (0.35)`, `STOP (-0.5)`, `PAUSE (-0.3)`

Host maps the buffer after dispatch and feeds the dynamic SDL audio system.

## Shader Loading & Hot Swap

`load_shader_module` searches executable dir, cwd, assets/shaders/compute and raytracing for `.spv`.

You can replace `CANVAS.spv` (or any raytracing stage) at runtime in many cases — the engine is built for live iteration.

## Dispatch

`dispatch_canvas(cmd, w, h, time)`:
- Binds the shared descriptor set
- Pushes the full constants
- Dispatches compute (16×16 local) **or** `vkCmdTraceRaysKHR` depending on current options
- The canvas shader (or ray shaders) do the rest

## Design

- Pipelines and SBT survive swapchain recreation.
- Everything is swapchain-independent.
- One place to add new techniques or living-world params.

See [RayCanvas](RayCanvas) (the caller), [CANVAS.comp](CANVAS.comp), [AMOURANTHRTX](AMOURANTHRTX) (SBT storage).

AMOURANTH FOREVER 💖