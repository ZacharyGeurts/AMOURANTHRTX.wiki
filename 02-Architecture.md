# Architecture — Issues 37–39

**Presenter:** Valkyrae · broadcast framing for the frame spine · thin C++ host, fat GPU field.

---

## Overview

AMOURANTHRTX follows a deliberate split: a **thin host** (SDL3 input, Vulkan lifetime, logging, options) and a **fat GPU field** (compute dispatch, guest RAM, analog fabrics, optional hardware ray tracing). Almost all product behavior—DOS shell, AmouranthOS chrome, emulator silicon, thermodynamic accounting—executes inside `Pipeline::dispatch_canvas()` and the shaders it binds. `Navigator/main.cpp` exists to reach that dispatch loop reliably across Linux, Windows cross-builds, and headless CI.

The architecture is hybrid in two senses: **CanvasKind** selects between the Field Die (`X86Fields`) and classic thermo+RT demos (`Classic`), and **presentation** can use compute-only blits or hardware RT paths depending on the active canvas shader. Default operator configuration keeps index 0 on `x86.comp`—the Big Grin FieldSocket die—not a detached ray-march toy.

## Process layers

```
┌─────────────────────────────────────────────────────────────┐
│  navigator_main()  — SDL, Vulkan instance/device, swapchain │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  RayCanvas  — HDR pair, analog fabric, descriptors, input   │
│             maybeUpdateCanvas() per frame                   │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  Pipeline::dispatch_canvas()  — pack buses, pump layers,    │
│    ThermoAccountant, vkCmdDispatch, audio command drain     │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  Present path (interactive) — blit HDR → swapchain image    │
│  Headless — dispatch only; no acquire/present waits         │
└─────────────────────────────────────────────────────────────┘
```

### Host loop (`Navigator.hpp`)

`navigator_main()` parses environment variables, creates a hidden-then-shown SDL window (unless headless), builds Vulkan 1.4 with the extension set declared in `AMOURANTHRTX.hpp` (swapchain, acceleration structure, ray tracing pipeline, ray query, memory budget, dynamic rendering, synchronization2), constructs `Swapchain`, then instantiates `RayCanvas`. The main loop is intentionally minimal:

```cpp
while (isRunning)
    isRunning = raycanvas->maybeUpdateCanvas(isRunning);
```

SDL event pumping lives inside `RayCanvas` so input, resize, and AmouranthOS chrome interact with the same frame clock as dispatch. Shutdown respects background pipeline compile: if `hotswap_compile_still_running()`, device destroy may be skipped on process exit.

### Frame orchestration (`RayCanvas.hpp`)

`maybeUpdateCanvas()` is the per-frame conductor:

1. Poll SDL events; route mouse/keyboard to AmouranthOS, WM panels, or RTX shell terminals when `CanvasKind::X86Fields` is active.
2. Resize handling and adaptive render scale based on measured refresh (`Swapchain::updateRefreshEstimate`).
3. Record one-shot command buffer; call `Pipeline::dispatch_canvas(cmd, render_width_, render_height_, now)`.
4. Interactive mode: acquire swapchain image, blit HDR output, present. Headless mode skips steps 4 but **still dispatches** so Thermo Accountant and guest simulation remain testable.

Constructor work is front-loaded: `boot_x86_canvas()`, `FieldAmouranthOs::init/boot`, analog field fabric creation, descriptor pool with bindings 0–14 for x86, and optional HDR/field clears (skipped in headless to avoid lavapipe faults in debug environments).

### Dispatch hub (`Pipeline.hpp`)

`dispatch_canvas()` is the integration throne. For `CanvasKind::X86Fields` it:

- Advances AmouranthOS shell ticks and RTX-DOS guest boot stages (`FieldDos::bootGuest`, chrome RAM seeding).
- Packs `Options::Canvas::DataBus` and builds `FieldSocket` push constants (`sealed_time`, `control` flags, mouse, viewport).
- Calls `FieldLayer::pumpAll()` against guest RAM so drivers, FAT, MSCDEX, audio, and VGA layers stay coherent.
- Populates `ThermoAccountant` at binding **2** and mirrors key fields into `data_bus` slots 24–26.
- Issues `vkCmdDispatch` for the active compute pipeline (default `x86.comp` after `./linux.sh run`).
- Drains shader audio command slots via `process_shader_audio_commands()`.

For `CanvasKind::Classic`, dispatch uses the larger `PushConstants` block (analog time, thermo alpha, wave speed, gate fidelity, propalactic scale) and may invoke hardware RT passes when the canvas shader requires it.

After dispatch, `updateHardwareFromAnalogFields()` feeds averaged Phi/Thermo/Flow samples into `rtx().hardwareFabric` for status logging—a host-side mirror of GPU field state, not a second simulation.

## Vulkan descriptor model (x86 path)

`FieldBindings` in `Pipeline.hpp` defines the x86 canvas layout:

| Binding | Type | Role |
|---------|------|------|
| 0 | Storage image | HDR / canvas output target |
| 1 | Storage buffer | `FieldX86Die` guest SSBO |
| 2 | Storage buffer | `ThermoAccountant` |
| 8–10 | Storage images | Phi, Thermo, Flow analog fields |
| 11–14 | Storage images | AmouranthOS chrome textures (start, wall, ammo, font SDF) |

`FIELD_LAYOUT_VERSION` (**5**) must match between host struct definitions and `x86.comp` before `field_pipeline_layout` is considered valid.

## Control and telemetry surfaces

| Surface | Location | Carries |
|---------|----------|---------|
| `FieldSocket` | Push constants | Per-dispatch time, control bitmask, `data_bus[64]`, `address_bus[16]`, pointer coords |
| `Options::Canvas::DataBus` | Host array | Source of truth copied into `FieldSocket` each frame |
| `Options::Canvas::ControlFlags` | Host bitmask | `ControlRtxDos`, `ControlAmmoExec`, `ControlHostCpu`, GPU Doom launch, etc. |
| `ThermoAccountant` | SSBO + logs | Entropy proxy, boundary thermo, maintenance cost, free-energy income |
| `ELLIE` categories | stderr | `MAIN`, `VULKAN`, `CANVAS`, `THERMO`, `STATUS`, `RTXPROBE` |

`TotalTime` from `ELLIE.hpp` seals session monotonic time; `FieldSocket::sealed_time` carries the GPU-facing scalar.

## Canvas kinds compared

| Aspect | `X86Fields` | `Classic` |
|--------|-------------|-----------|
| Default shader | `x86.comp` (after hotswap) | `CANVAS.comp` and swipe variants |
| Push block | `FieldSocket` | `PushConstants` |
| Guest RAM | `FieldX86Die` SSBO | Not primary |
| Product path | RTX-DOS + AmouranthOS | Demos / thermo+RT studies |
| Boot | `./linux.sh run` → `boot_x86_canvas()` | `create_canvas_pipeline(name)` |

Swiping canvases in the options menu changes shader family only—the global `rtx()` fabric, command pool, and (for x86) die buffer persist.

## Headless architecture note

When `AMOURANTHRTX_HEADLESS=1` or `AMOURANTHRTX_MAX_FRAMES=N`:

- SDL uses offscreen video and dummy audio hints.
- Swapchain may exist at dummy extent; acquire/present are skipped.
- `dispatch_canvas()` still runs; accountant population and `STATUS` logs remain valid acceptance signals.
- `AMOURANTHRTX_SKIP_HOTSWAP=1` forces prebuilt SPIR-V—useful when CI must not spawn background pipeline compile threads.

## Mastery tiers

**Beginner** — Trace `main.cpp` → `navigator_main()` → `RayCanvas` constructor → first `maybeUpdateCanvas()` → `dispatch_canvas()`. Confirm default canvas index 0 is Field Die via `Options::Canvas::CurrentName()`.

**Intermediate** — Follow one mouse click from SDL event through `FieldAmouranthOs::packDataBus()` into the next dispatch’s `FieldSocket`. Compare classic vs x86 push constant paths when swiping canvases.

**Expert** — Map `FieldLayer::pumpAll()` driver registry (`FieldRtxDrivers.hpp`) to guest IOCTL layers. Correlate `ProgramsCanvasReady` with hotswap promotion and CHIPS emulator gates. Enable `RTX_PROBES=1` only on classic/HW RT study runs to inspect `RTXProbe` without affecting the default x86 operator path.

---

<p align="center"><img src="images/pages/05-02-architecture.png" width="100%" alt="Presenter card — Architecture" /></p>

**Next:** [04-Field-Die](04-Field-Die)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.