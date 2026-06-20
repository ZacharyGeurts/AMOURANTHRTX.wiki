# Canvas Shaders — Issues 52–54

**Presenter:** Cinna · FCC director — `./linux.sh` builds SPIR-V; `x86.comp` rules the Field Die.

---

## Overview

AMOURANTHRTX renders almost all visible pixels through Vulkan compute shaders compiled from GLSL sources in `Navigator/shaders/`. The operator entry point is always **`./linux.sh`** or **`./linux.sh run`**: that script synchronizes canvas sources, invokes `make` in `Navigator/shaders/`, copies SPIR-V into `assets/shaders/`, links the host binary, and launches the default Field Die canvas backed by `x86.comp`. There is no separate shader build step operators must remember—`linux.sh` is the build chain.

Canvas selection is a product choice, not a fork of the engine. `Options::Canvas::SwipeList` holds registered `.comp` families; index **0** remains the x86 Field Die after `./linux.sh run`. Swiping in the options menu changes which compute pipeline `Pipeline::dispatch_canvas()` binds, but the global `rtx()` device, analog fabric images (bindings 8–10), `ThermoAccountant` (binding 2), and—for x86—the `FieldX86Die` SSBO persist across canvas changes.

## Build pipeline

```
./linux.sh [run]
  → python3 Navigator/shaders/compute/sync_canvas_shaders.py
  → make -C Navigator/shaders BUILD_TYPE=Debug -jN
  → glslc: *.comp → assets/shaders/*.spv
  → cmake build → AMOURANTHRTX binary
  → optional: cache/vulkan_compute.cache (pipeline cache)
```

| Command | Purpose |
|---------|---------|
| `./linux.sh` | Debug Linux build + SPIR-V compile |
| `./linux.sh run` | Build and launch interactive Field Die |
| `./linux.sh single` | `-j1` build for deterministic shader iteration |
| `./linux.sh clean` | Purge build dirs **and** `make -C Navigator/shaders clean` |

When push constant layouts or `FIELD_LAYOUT_VERSION` change, run `./linux.sh clean` before the next `./linux.sh run` so stale SPIR-V cannot pass validation.

`sync_canvas_shaders.py` patches shared includes (for example `aos_chrome.inc` bindings) so `x86.comp` and `CANVAS.comp` stay layout-compatible where chrome is shared.

## Canvas families

| Shader | `CanvasKind` | Role |
|--------|--------------|------|
| `x86.comp` | `X86Fields` | Field Die HUD, guest compositor, AmouranthOS chrome, DOS layers |
| `CANVAS.comp` | `Classic` | Raymarch / thermo demo path with fabric evolve |
| `Amouranth.comp` | `Classic` | Theme canvas (cowgirl SDF motif) |
| `energy.comp` | `Classic` | Thermo visualization study |
| `*.comp` (swipe list) | `Classic` | Birthstones, Mandelbrot, RetroRTX, tribute shaders, … |

Default operator configuration never requires swiping away from `x86.comp`. Classic canvases share bindings **8–10** (Phi, Thermo, Flow) and binding **2** (`ThermoAccountant`) with the x86 path where layouts align.

## Descriptor layout (x86 / field path)

`Pipeline::FieldBindings` in `Pipeline.hpp` defines the field descriptor set consumed by `x86.comp`:

| Binding | Resource | Notes |
|---------|----------|-------|
| 0 | Storage image | HDR / canvas output |
| 1 | Storage buffer | `FieldX86Die` guest SSBO |
| 2 | Storage buffer | `ThermoAccountant` (host-written each dispatch) |
| 8 | Storage image | `fieldPhi` |
| 9 | Storage image | `fieldThermo` |
| 10 | Storage image | `fieldFlow` |
| 11–14 | Storage images | AmouranthOS chrome textures |

`FIELD_LAYOUT_VERSION` (**5**) must match between C++ struct definitions (`FieldX86Die`, push constant `FieldSocket`) and the compiled `x86.comp` before `field_pipeline_layout` is considered valid. Mismatch surfaces as Vulkan validation errors or silent HUD corruption—never as a graceful fallback.

Push constants for x86 use **`FieldSocket`**: sealed time, control bitmask, `data_bus[64]`, `address_bus[16]`, pointer coordinates. Classic canvases use the larger **`PushConstants`** block with analog knobs (`TimeScale`, `ThermoAlpha`, `WaveSpeed`, `GateFidelity`, `EntropyFloor`, `propalacticScale`).

## Hotswap and runtime promotion

`Pipeline.hpp` manages background compilation of the x86 pipeline while an initial canvas may display. `mark_programs_canvas_ready()` sets `Options::Canvas::ProgramsCanvasReady` when `canvas_pipeline` is live and `is_runtime_x86_canvas()`—unlocking AmouranthOS program launch and CHIPS emulator ticks.

| Environment | Effect |
|-------------|--------|
| `AMOURANTHRTX_SKIP_HOTSWAP=1` | CI path: use prebuilt SPIR-V only, no background compile thread |
| `AMOURANTHRTX_MAX_FRAMES=N` | Headless bounded run; dispatch still executes |

Internal warm-up may load precompiled SPIR-V from `aos_load.comp` during pipeline creation; this is implementation detail inside `Pipeline.hpp`, not an operator-facing entry. Operators always use `./linux.sh run`.

## Classic-only features

Some classic shaders invoke **hardware ray tracing** (`raygen.rgen` under `Navigator/shaders/raytracing/`) when the active canvas requests HW RT passes. The x86 Field Die path is compute-primary; RT probes (`RTX_PROBES=1`) target classic study runs documented on the Observability and Performance pages.

`IsThemeCanvas()` recognizes names with prefix `CANVAS_<name>` for theme pipeline creation via `create_canvas_pipeline()`.

## File locations

| Path | Contents |
|------|----------|
| `Navigator/shaders/compute/*.comp` | GLSL compute sources |
| `Navigator/shaders/compute/aos_chrome.inc` | Shared AmouranthOS chrome functions |
| `Navigator/shaders/compute/sync_canvas_shaders.py` | Source sync / patch utility |
| `Navigator/shaders/Makefile` | `glslc` rules, `BUILD_TYPE` |
| `Navigator/shaders/raytracing/` | RT shaders for classic canvases |
| `assets/shaders/*.spv` | Deployed SPIR-V consumed at runtime |
| `Navigator/engine/Pipeline.hpp` | Layout, dispatch, hotswap, accountant populate |
| `Navigator/engine/RayCanvas.hpp` | Descriptor pool, per-frame `dispatch_canvas` call |

## Mastery tiers

**Beginner** — `./linux.sh run` opens Field Die (`x86.comp`). Edit a classic `.comp`, run `./linux.sh single`, swipe to your canvas in the options menu to preview. Use `./linux.sh clean` after layout changes.

**Intermediate** — Diff `field_descriptor_layout` bindings against `x86.comp` `layout(binding=N)` declarations. Set `AMOURANTHRTX_SKIP_HOTSWAP=1` in CI. Trace `create_canvas_pipeline(name)` vs `boot_x86_canvas()` in `RayCanvas` constructor.

**Expert** — Compare `field_pipeline_layout` vs classic `compute_pipeline_layout` descriptor counts. Read hotswap flags and `canvas_pipeline` promotion in `Pipeline.hpp`. Correlate `FIELD_LAYOUT_VERSION` bumps with `sync_canvas_shaders.py` patches and QA failures. Reserved internal SPIR-V warm-up (`aos_load.comp`) shares guest RAM layout with x86—cite only when debugging pipeline creation races, not in operator docs.

---

<p align="center"><img src="images/pages/10-08-canvas-shaders.png" width="100%" alt="Canvas shaders" /></p>

**Next:** [03-Field-Fabric](03-Field-Fabric)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.