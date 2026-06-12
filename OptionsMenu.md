# OptionsMenu — Living World, Rendering Toggles & Defaults

`OptionsMenu.hpp` is the single source of truth for every runtime-tunable value in AMOURANTHRTX. These inline variables feed directly into the massive `PushConstants` struct every frame and control the living canvas.

Tweak a default here and the entire engine (camera feel, raymarch quality, sub-micron detail, atmosphere, input response) changes. Most F-key toggles in RayCanvas simply flip flags in the `Rendering` namespace and request a recreate or immediate effect.

## GameStyle

Controls the high-level rendering and camera mode of the current canvas.

**DimensionMode**
- `TextOnly` — zero GPU, console/debug only
- `Pure2D` — fast 2D SDF (demoscene/retro)
- `TwoPointFiveD` — parallax, sprites, billboards
- `Full3D` — flagship volumetric raymarching / ray tracing (default)

**CameraPerspective**
- FirstPerson, ThirdPerson, TopDown, Isometric, SideScroller, Orthographic2D, TextAdventure

Convenience helpers: `Is3D()`, `IsFirstPerson()`, `IsTopDownStyle()`, etc.

Current defaults: `Full3D` + `FirstPerson`.

## Camera & Movement

Human-scale starting point and all the “feel” parameters.

- `StartPosition` {0.0, 1.62, 4.5} (eye height)
- `CurrentFOV` 78° (adjustable 35°–115°)
- Near 0.065 m / Far 800 m
- Mouse: `MouseSensitivity` 0.088 rad/pixel, smoothing, invert Y
- Movement: base 4.8 m/s, sprint ×2.25, crouch height scale
- `EnableHeadBob`, `EnableBreathing`, `EnableCameraShake`
- Ortho zoom range + Depth-of-Field (`Aperture`, `FocusDistance`, `EnableDoF` — GPU expensive)

These values (plus live camera state) are packed into every push constant.

## Rendering & RTX Pipeline

The heart of sub-micron control and hybrid behavior.

**RenderTechnique** (current default `PureRaymarching`)
- Pure2DCanvas, PureRaymarching, HybridRasterMarch, SoftwareRayTracing, HardwareRayTracing, ProgressivePathTracing

**Adaptive & Quality**
- `EnableAdaptiveResolution` (default true), `MinResolutionScale` 0.2, `MaxResolutionScale` 1.0
- Raymarch: `RaymarchMaxDistance` 120, `Epsilon` 0.0012 (sub-micron capable), `MaxSteps` 256, step multiplier
- Accumulation: `EnableAccumulation`, weight 0.04, max samples 64, adaptive sampling

**Hardware RTX**
- `EnableHardwareRayTracing`, `EnableRTXReflections`, `EnableRTXShadows`, `EnableRTXGI`
- `MaxRayRecursion` (default 6)

**Post-Processing (pushed every frame)**
- Exposure, `EnableTonemapping` + `TonemapMode` (2 = ACES-ish), Bloom (threshold + intensity), Contrast, Saturation, Gamma, Vignette, ChromaticAberration, MotionBlur

All of these directly influence the canvas shader and the adaptive scaler in RayCanvas.

### Sub-Micron Detail & Distance Fields

This is where the engine went sub-micron.

The raymarching path evaluates **signed distance fields (SDFs)** — continuous scalar fields that return the distance to the nearest surface at any point in space. Tiny `RaymarchEpsilon` (0.0012 m by default) lets the marcher resolve features at microscopic / sub-micron scale. Higher `MaxSteps` and controlled `MaxDistance` let you walk deep into those fields without early termination.

**Adaptive resolution** rides the GPU load tide so you can keep (or even supersample) that fine field resolution while maintaining target frame rate. Previous-frame accumulation + temporal weighting cleans up the noise so sub-micron geometry, procedural noise, and thin features stay crisp instead of shimmering.

Volumetric lighting march steps and cloud density parameters further extend the “field” fidelity into participating media.

Hardware RT path (when enabled) can fall back to or combine with these fields via the TLAS + material library. The result: zero-cost sub-micron detail that scales from 320×200 up past 4K+.

These are not post-process tricks — they are first-class controls over the actual distance fields evaluated per pixel in your canvas.

## SDL3 — Window, Display, Input, Audio

Platform & I/O defaults.

- Audio: 16 preloaded slots, 48 kHz, 8 channels (7.1), spatial + HRTF options
- Window: 1920×1080 default, resizable, high-DPI, optional borderless/fullscreen
- Gamepad: full modern support (Steam Deck, PS5 Edge, Xbox Elite, paddles L4/R4/L5/R5, touchpad, gyro, rumble)
- Deadzones and sensitivities

The dynamic audio system lets the canvas shader trigger sounds by writing magic float commands into the audio buffer.

## Living World — Atmosphere & Environment

The “breath” the canvas receives every frame.

- `CurrentTimeOfDay` (13.5 = afternoon)
- Sun (color, day/night intensity) + Moon
- `WindDirection` + `WindStrength`
- Temperature, Humidity, `PrecipitationFactor`
- `FogDensity`, Cloud coverage / animation / density
- Volumetric lighting (intensity + march steps)

These values are packed into PushConstants and drive sun/moon direction, wind vectors, fog, and day/night factor in the shader. Many of them act as continuous modulators on the underlying distance fields and procedural volumes.

## Input Bitflags & Bindings

**Only** the signals the shaders are allowed to see from the CPU live here.

`Options::Input::Flags` defines the exact `uint32_t controllerInput` bitfield sent in every PushConstants (matches the shader side exactly).

Full coverage:
- Movement (WASD + left stick)
- Every gamepad button including paddles, guide, touchpad, misc
- Mouse buttons
- Common keys (Esc, Enter, Space, Tab)

Separate `Options::Input` namespace holds the actual SDL scancode / button mappings + sensitivities/deadzones.

All of this is aggregated in the input layer and pushed fresh every frame so the canvas can react instantly (or the host camera can).

### Analog Methods & Continuous Field Control

The engine is built around **analog** (continuous floating-point) methods rather than purely discrete steps.

- Left/right analog sticks and triggers are passed as raw floats (`leftStickX/Y`, `rightStickX/Y`, `leftTrigger`, `rightTrigger`) directly into PushConstants.
- These analog values can modulate distance fields, procedural offsets, wind, time warping, camera parameters, or any custom “analog” behavior inside CANVAS.comp in real time.
- Raymarching itself is fundamentally an analog/continuous traversal of the distance field (stepping by epsilon until surface or max distance), as opposed to discrete raster or voxel methods.
- Living-world parameters (wind strength, fog density, cloud animation speed, volumetric intensity) are all floating-point analog dials that the shader can use to animate or warp the fields smoothly.
- Bitflags give you digital “on/off” buttons; the analog channels give you the infinite shades between.

This combination (digital flags + rich analog inputs + fine-grained field parameters) lets a single canvas feel alive and responsive at sub-micron fidelity.

## How It All Flows

1. You (or F-keys / code) change a value in any Options:: namespace.
2. Each frame the host builds `PushConstants` from current options + live `Camera` state + aggregated input (digital bitfield + analog floats).
3. `Pipeline::dispatch_canvas` pushes the entire struct.
4. CANVAS.comp (or ray shaders) read it and the world breathes — distance fields are evaluated, analog inputs warp them, sub-micron detail is resolved, and audio commands can even flow back.

Because everything is `inline`, you can change behavior at runtime with zero ceremony. Perfect for live tweaking, demos, or your own canvas experiments.

See:
- [Pipeline](Pipeline) — the PushConstants struct and dispatch
- [RayCanvas](RayCanvas) — the F-key toggles and adaptive logic
- [CANVAS.comp](CANVAS.comp) — where most of these values are actually used to march and modulate fields
- [Navigator](Navigator) — splash + main loop context

AMOURANTH FOREVER 💖

*Sub-micron is the new floor. The fields are continuous. The analog inputs are the hands that play them.*