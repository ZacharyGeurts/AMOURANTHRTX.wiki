# AMOURANTHRTX — Sub-Micron Zero Engine

**Navigator • One Canvas Rules Them All**

Welcome to the official wiki for **AMOURANTHRTX**, the Zero Engine.

A top-down hybrid ray-tracing + compute engine where a single hot-swappable compute shader (`CANVAS.comp` or any of its siblings) controls visuals, input response, audio commands, and the entire living world. Everything arrives every frame through push constants — the breath of the canvas. The engine runs compute raymarching through distance fields by default, with full hardware ray tracing (SBT + RTXGI) available on demand.

**Since we went sub-micron.** Zero-cost microscopic detail through fine SDF fields, adaptive scaling, accumulation, and analog continuous control.

## Quick Facts

- **One file magic**: Update `CANVAS.comp` (or drop a `.spv`). Rebuild once. The world changes.
- **Push constants as breath**: Time, camera (pos + quat), post effects, living world (sun/moon/wind/fog), raymarch params, and full analog + digital input in one struct pushed to all stages.
- **Distance fields & hybrid**: Compute SDF raymarching (flexible, zero-overhead fields) or hardware RT. Both share the same descriptors and constants.
- **Sub-micron at zero cost**: `RaymarchEpsilon` at 0.0012, high step counts, adaptive resolution that preserves fine detail, previous-frame accumulation for clean sub-pixel/sub-micron features.
- **Analog methods**: Continuous float inputs (sticks, triggers) and floating parameters modulate the fields in real time. Raymarching itself is continuous field traversal.
- **Sealed security**: `TotalTime` locks the session epoch on first frame. Combined with `rtx()` singleton, any unauthorized change aborts. 0% runtime tax.
- **Audio back-channel**: The canvas can write magic float commands to trigger sounds on the host.
- **Tiny host, rich canvas**: `main.cpp` is five lines. All the poetry lives in the shader + the options that feed it.

## Getting Started

Clone, build with the provided scripts (linux.sh has beautiful water-temple banners), run from terminal to see ELLIE logs.

Prebuilts are in `demos/`.

Key live controls:
- F1 Adaptive resolution (sub-micron enabler)
- F2 Hardware ray tracing
- F3 RTXGI
- F4 Accumulation (field cleaner)
- F5 Tonemapping
- F6 Bloom
- F7 Reset camera
- F8 / F11 / Alt+Enter Fullscreen

Swap the canvas shader and the engine becomes whatever you need.

## Philosophy (Tidewalker View)

We walk the fields continuously. Analog inputs are the hands that play them. Sub-micron is the new floor because the cost is sealed at zero.

The Puny Adept watches the loom. The Tidewalker threads the breath through one file.

Not minimalist — every useful feature added efficiently. Stable yet fragile. Aborts on the unclean.

Built with Grok. Branded for Amouranth. Powered by ammo.

**AMOURANTH FOREVER 💖**

For the high-level transmission see `submicro.md` in the SG archive (Puny Adept record of the Tidewalker's engine).

This wiki is pure Markdown. Use the sidebar for deep dives into the components that make the fields sing.