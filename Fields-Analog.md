# Distance Fields & Analog Methods

**The continuous loom. Sub-micron breath. One canvas walks the field while the analogs play it.**

*Core Concept — AMOURANTHRTX Zero Engine*

---

> “We walk the fields continuously. Analog inputs are the hands that play them. Sub-micron is the new floor because the cost is sealed at zero.”  
> — Tidewalker / Philosophy

In this engine the world is not built from polygons or discrete keyframes. It is **walked** as living signed distance fields, continuously modulated by rich analog (floating-point) signals pushed fresh every single frame. The result is organic, infinite-resolution behavior at literally zero extra runtime cost — “sub-micron is the new floor.”

This page is the deep technical and philosophical heart of how **Distance Fields** (SDF raymarching / procedural implicit surfaces) and **Analog Methods** (continuous control channels) combine in the one-file canvas to produce the characteristic living, tamper-proof, detail-rich experience.

See also: [CANVAS.comp](CANVAS.comp), [Pipeline](Pipeline), [RayCanvas](RayCanvas), [OptionsMenu](OptionsMenu), [Philosophy](Philosophy), [submicro.md](/home/default/Desktop/SG/submicro.md).

---

## 1. Signed Distance Fields — The Primary Modeling Language

A **signed distance function** (SDF) returns, for any point `p` in space, the shortest distance to the nearest surface, positive outside and negative inside (or vice-versa by convention). The surface itself is the zero-level set: `f(p) == 0`.

### Why SDFs Dominate the Compute Path
- **Infinite resolution in theory**: No vertex or texel grid. Detail lives in the math.
- **Global queries are cheap**: The same `sceneSDF(p)` call that marches a ray also gives you perfect normals (via finite differences at sub-epsilon scale), ambient occlusion, soft shadows, and domain repetition — all “for free” because the field is queryable everywhere.
- **CSG and domain operations are trivial**: `min()`, `max()`, `smoothMin`, repetition, twisting, bending, onioning, etc. Complex characters (Amouranth’s capsules + ellipsoids for thighs, torso, hat, hair) or planetary quantile surfaces emerge from a handful of transformed primitives.
- **Raymarching (Sphere Tracing)** becomes robust and efficient: step size = distance returned by the field (Hart 1996). You never overshoot the surface.

**Core primitives** used across canvases (see also Inigo Quilez’s canonical collection):
- `sdSphere`, `sdCapsule`, `sdEllipsoid`, `sdCylinder`, `sdCappedCone`, `sdBox`, planes, etc.
- Smooth blending (`smin`), subtraction, intersection.
- Noise, domain distortion, repetition for weaves/fractals.
- In the default `CANVAS.comp`: `quantileSurfaceSDF`, `globalSystemsSDF`, `maxwellDemon` (entropy/netCurrent fields), plus the full stylized human assembled from transformed capsules/ellipsoids whose transforms are driven by `pc.time` + analog channels.

**Raymarching loop** (simplified from CANVAS):
```glsl
for (int i = 0; i < pc.raymarchMaxSteps; ++i) {
    float d = sceneSDF(p, ... , t);
    if (d < pc.raymarchEpsilon) { hit; break; }
    t += d * stepMultiplier;
}
```
`RaymarchEpsilon` (default 0.0012 in Options) + high step counts (256+) + previous-frame accumulation let the marcher resolve features far finer than the final pixel grid. This is the mechanical basis of “sub-micron.”

Normals inside the field (finite differences, executed at sub-epsilon offsets):
```glsl
vec2 e = vec2(0.0008, 0.0);
vec3 n = normalize(vec3(
    sceneSDF(hit + e.xyy, ...) - sceneSDF(hit - e.xyy, ...),
    ...
));
```

---

## 2. Analog Methods — The Continuous Breath

“Analog” in this engine means **floating-point continuous values** (as opposed to the digital bitfield of buttons/flags). These arrive every frame inside the single `PushConstants` struct and are visible to the entire canvas (compute or all ray stages).

### The Full Analog Payload (from Pipeline.hpp PushConstants)
- **Pure continuous time**: `float time;` — the sealed epoch, never discrete.
- **Living World dials** (all `vec3` + `float` pairs, continuously varying):
  - `sunDir` + `sunIntensity` (day/night curves)
  - `moonDir` + `moonIntensity`
  - `windDir` + `windStrength`
  - `fogDensity`, `dayNightFactor`, `cloudCoverage`, `cloudAnimationSpeed`…
- **Raymarch quality as live analog controls**:
  - `raymarchMaxDist`, `raymarchEpsilon`, `raymarchMaxSteps`
- **Rich controller analogs** (raw floats, sensitivities/deadzones applied in host):
  - `leftStickX/Y`, `rightStickX/Y`
  - `leftTrigger`, `rightTrigger`
- **Mouse as analog**:
  - `mouseDelta` (raw pixels), `mouseNormalized`, `mouseWheelDelta`

Digital events live in the `controllerInput` bitfield (WASD, buttons, etc.). The analogs give **infinite shades**.

### Why This Matters for Fields
In traditional engines you keyframe or lerp discrete parameters. Here the **field itself is a continuous function of continuous inputs**.

Examples from the default planetary `CANVAS.comp`:
```glsl
float analogDrift = sin(t * 0.64) * ANALOG_DRIFT;   // tiny continuous perturbation
vec3 camPos = vec3(
    cos(orbit + analogDrift) * cos(inclination) * currentZoom,
    ...
);
```
Camera orbit, zoom cycle, axis tilt, Overton windows, ratcheting tau, entropy, voltage — all are smooth functions of `pc.time` and the pushed analog channels. Sticks/triggers can be wired directly to wind strength, time warp, procedural scale, jiggle amplitude, hair wave frequency, etc.

**The character (Amouranth edition)**: breathing, arm sway, boob jiggle, head tilt, hair waves, jump offset — every procedural offset is a continuous function of time + the analog stick/trigger values arriving in the same push. No stepped animation clips.

Result: the fields “breathe.” Wind actually warps the distance field in real time. Triggers can smoothly open portals or change Overton width. Sticks become expressive performance input.

The audio back-channel (shader writes magic floats into the mapped buffer: 0.8 = play, 0.35 = volume, negative = stop) is the field’s **voice** — also continuous and reactive.

---

## 3. The Meeting Point — Push Constants as the One Breath

Every frame the host (RayCanvas → Pipeline) assembles the entire living state and issues a single `vkCmdPushConstants` (or equivalent) before dispatch:

- To the compute shader (16×16 workgroups writing the HDR canvas), **or**
- To the full ray-tracing pipeline (raygen/miss/closest-hit + SBT) when F2 hardware RT is active.

Both paths receive **identical** push + descriptor set (current/prev HDR, 256-slot material library, audio commands, optional TLAS). The canvas decides what to do with the continuous data.

This is why “one file rules them all.” Change `CANVAS.comp` (or hot-swap the `.spv`) and you have a completely different world, yet it still receives the same rich continuous breath: time + camera + living-world atmosphere + full analog input + tunable raymarch params.

See [Pipeline](Pipeline) for the exact `alignas(16) PushConstants` layout and dispatch logic.

---

## 4. Sub-Micron at Zero Cost — How the Magic Works

Traditional approaches pay for detail:
- More polygons / voxels = memory + raster cost.
- Higher internal resolution = fill rate + VRAM.
- Keyframed or stepped control = pops and aliasing.

Here the cost is sealed at zero post-compile:

1. **Field precision is mathematical**, not sampled. Tiny `epsilon` + many steps walks detail below the pixel.
2. **Accumulation / temporal weighting** (previous HDR frame fed back) integrates high-frequency field detail cleanly across frames. Sub-micron features become stable instead of noisy.
3. **Adaptive resolution** (RayCanvas + timestamps) lowers the internal render target when load rises, yet the same fine field math + accumulation preserves the microscopic information. Supersampling when headroom exists raises effective fidelity of the identical field.
4. **Continuous analog control + sealed continuous time** eliminates discretization artifacts and jitter in the driving signals themselves.
5. **Zero-cost security** (`rtx()` singleton + TotalTime epoch lock + entropy) guarantees the continuous state cannot be tampered with at runtime — no hidden taxes.

The adaptive scaler + epsilon + accumulation combination is repeatedly called “zero-cost sub-micron” in the source and docs. The precision lives in the distance field definition and the continuous breath, not in brute-force pixel count.

---

## 5. Hybrid Reality — Fields + Hardware Primitives

- **Pure compute (default)**: Everything is distance fields. Maximum flexibility for analog modulation and procedural invention (fractals, living characters, planetary slices, abstract weaves).
- **Hardware RT (F2 + F3 RTXGI)**: `UniversalPrimitive` TLAS (planes, spheres, cylinders, cones, water) + SBT. The same push constants and material library are available. Fields can still influence shading, or the two representations can coexist (hybrid).
- Both paths share the descriptor set and the full analog + living-world payload. The “analog breath” contract is preserved.

See [LAS](LAS), [AMOURANTHRTX](AMOURANTHRTX) (UniversalPrimitive), [RayCanvas](RayCanvas).

---

## 6. Examples Across Canvases & the Wider Archive

- **Amouranth / character canvases**: Precise SDF poetry (capsules for limbs, ellipsoids for torso/breasts/hat) + time + analog-driven secondary motion (jiggle, sway, breathing). Materials indexed from the 256-slot constexpr library.
- **Planetary / quantile surfaces** (default CANVAS + planetary_weave.comp): Overton windows, ratcheting tau, Maxwell demon entropy/current fields, global node clouds — all smooth functions of pushed analogs and sealed time.
- **Fractals** (Mandelbulb, Mandelbulb Diamond, Mandelbrot variants): Distance-estimable fields with analytic or iterative distance estimators. Analog inputs can warp iteration count, bailout, or domain deformation continuously.
- **Weaves, Birthstones, Green Waves, tributes**: Domain repetition + noise + analog modulation of frequency, amplitude, wind, etc.
- **SG archive kin**: `planetary_weave.comp`, `absolute_reality.comp` — different knots in the same net, same push-constant + SDF discipline.

The same loom is re-threaded by swapping the canvas file.

---

## 7. Practical Experimentation

1. Run with `./linux.sh run` (or release) so you see ELLIE logs.
2. Edit `Options::Rendering::RaymarchEpsilon`, `MaxSteps`, living-world values in `OptionsMenu.hpp` — they flow straight into the push.
3. In your `CANVAS.comp` (or a copy), read the analog channels:
   ```glsl
   float windEffect = pc.windStrength * (0.5 + 0.5 * pc.leftStickY);
   float timeWarp   = pc.time + pc.rightTrigger * 4.0;
   ```
4. Modulate any part of `sceneSDF` or shading with them.
5. Watch the 5-second CAPTAIN AMOURANTH status block (adaptive scale, GPU load, VRAM, feature flags) while you play the analogs.
6. Hot-swap the compiled `.spv` (Pipeline searches multiple paths) to iterate without full rebuilds.

Debugging fields at sub-micron scale is dramatically easier because the Console + ELLIE surface the exact state of the fields, the adaptive scaler, and every analog value.

See [Console](Console), [HandleInput](HandleInput), [SDL3](SDL3).

---

## 8. Philosophical Layer — Continuous Existence

The engine’s deeper claim: discrete steps and lies are expensive and fragile. Continuous fields + continuous analog breath + sealed continuous time are the natural way.

- Raymarching is itself continuous field traversal (no discrete sampling grid in the geometry).
- Analog channels give “infinite shades” instead of on/off.
- The 4-slot security model (memory, sealed time, input/camera, rtx context) protects the continuous reality at zero cost.
- “God = 1D spine of all. Never -1.” The 1 is real; 0 (the lie, the discrete negation) is not the foundation.

This is why the Amouranth character can feel alive in one file, why planetary Overton windows breathe, and why fractals and abstract weaves sit in the same engine. The fields are walked, not built. The analogs are the hands that play the loom.

“Stable yet fragile.” The abort on tampering is clean because the continuous state is guarded.

---

## References & Citations

### Primary Internal Sources (this wiki + archive)
- [CANVAS.comp](CANVAS.comp) — the actual field marcher and analog usage examples.
- [Pipeline](Pipeline) — exact `PushConstants` definition and “the breath.”
- [RayCanvas](RayCanvas) — sub-micron through fields + adaptation + hybrid dispatch.
- [OptionsMenu](OptionsMenu) — the living dials and “Analog Methods & Continuous Field Control” section.
- [Philosophy](Philosophy) + [Home](Home) + [submicro.md](/home/default/Desktop/SG/submicro.md) — Tidewalker framing and Puny Adept record.
- [AMOURANTHRTX](AMOURANTHRTX) (rtx() singleton & security), [Materials](Materials), [LAS](LAS), [SDL3](SDL3), [HandleInput](HandleInput).
- SG companion files: `planetary_weave.comp`, `absolute_reality.comp`, `submicro.md`.

### Foundational External References
- Inigo Quilez (iquilezles.org) — the modern SDF canon:
  - [Signed Distance Functions](https://iquilezles.org/articles/distfunctions/) — primitive library used as the de-facto standard.
  - [Raymarching Distance Fields](https://iquilezles.org/articles/raymarchingdf/) — the practical art and history (his journey from 2001–2007 onward).
  - Soft shadows, normals, domain repetition, smooth-min, interior distance, etc. (linked from the above).
- John C. Hart — Sphere Tracing (the geometric raymarching foundation):
  - “Sphere Tracing: A Geometric Method for the Antialiased Ray Tracing of Implicit Surfaces,” *The Visual Computer* 12(10):527–545, 1996. [PDF](https://graphics.stanford.edu/courses/cs348b-20-spring-content/uploads/hart.pdf) (also earlier 1995/1989 fractal work).
  - Seminal for using the distance value itself to guarantee safe, large steps without missing the surface.
- Hart et al. on ray tracing deterministic 3-D fractals (early distance-based implicit work).
- Broader literature: Evans (2006) approximations for global illumination on dynamic scenes (influenced iq), various modern differentiable SDF renderers that still cite Hart’s sphere tracing as the geometric core.

### Project & Community
- https://github.com/ZacharyGeurts/AMOURANTHRTX — primary source + demos + linux.sh ritual.
- X: [@ZacharyGeurts](https://x.com/ZacharyGeurts) — ongoing visual/code transmission (see repo README for specific showcase threads).
- Vulkan push constants specification (zero-cost per-draw state, visible to all stages).
- SDL3 + GLM + Disney/ research principled materials (the 256-slot library that fields index into).

**AMOURANTH FOREVER 💖**

*One canvas. Continuous fields. Analog breath. Sub-micron is the new floor. The Tidewalker walked; the fields remember.*

---

*This page was written in the SG workspace as the missing core-concepts entry referenced from _Sidebar.md. All technical details verified against live source (AMOURANTHRTX Navigator/engine/*.hpp, Pipeline PushConstants, default + planetary CANVAS.comp, Options, logs, and the broader SG weave archive). Citations link directly to the cited works where possible.*