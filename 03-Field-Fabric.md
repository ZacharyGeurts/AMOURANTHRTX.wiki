# Field Fabric — Issues 55–57

**Presenter:** Brittt · Medical lab coat — Phi, Thermo, and Flow at bindings 8–10.

---

## Overview

The analog field fabric is AMOURANTHRTX's GPU-resident simulation layer: three coupled `R32G32B32A32_SFLOAT` storage images that evolve every compute dispatch on classic canvases and remain allocated on the x86 Field Die path for thermodynamic accounting and status telemetry. **Phi** stores wave potential, **Thermo** stores heat and entropy density on the holographic boundary, and **Flow** stores velocity magnitude with gradient components in the `.gb` channels. Together they form the "propalactic heart" referenced in `RayCanvas.hpp`—the substrate from which boundary thermo, entropy production, and visual probe costs are derived.

Images are created in `RayCanvas::createAnalogFieldFabric()` at render resolution, bound at Vulkan descriptor slots **8**, **9**, and **10**, and seeded in `clearFieldImages()` with phi weave, thermo body temperature plus entropy floor (~0.015), and flow drift. The host never runs a CPU-side PDE solver; evolution happens inside compute shaders (`CANVAS.comp`, `energy.comp`, and fabric-aware sections of `x86.comp`) with CFL guards that clamp per-step deltas to prevent NaN blowups.

Operators observe fabric health through the on-window status block and `THERMO` category logs—thermo lines are simulation vitals, not decorative HUD chrome.

## Creation and lifetime

```cpp
// RayCanvas.hpp — constructor path
createAnalogFieldFabric();   // Phi + Thermo + Flow
preTransitionAllImagesToGeneral();
updateDescriptorSet();       // bindings 2, 8, 9, 10
clearFieldImages();          // entropy floor seeds
```

`createAnalogFieldFabric()` destroys prior images (`destroyAnalogFieldFabric()`), allocates device-local storage images with `VK_IMAGE_USAGE_STORAGE_BIT | TRANSFER_SRC | TRANSFER_DST`, and builds image views tagged `fieldPhi`, `fieldThermo`, `fieldFlow`. Resize triggers full recreate: descriptor pool rebuild, rebind, HDR clear, and field re-seed—documented in `RayCanvas::onResize()` with explicit `ONRESIZE THERMO` log categories.

Binding assignment is identical across layouts:

| Binding | GLSL name | C++ accessor |
|---------|-----------|--------------|
| 8 | `fieldPhi` | `Pipeline::fieldPhiImage` |
| 9 | `fieldThermo` | `Pipeline::fieldThermoImage` |
| 10 | `fieldFlow` | `Pipeline::fieldFlowImage` |

## Shader evolution (classic path)

`CANVAS.comp` implements the coupled update at each texel:

1. **Phi** — Discrete Laplacian wave step with `WaveSpeed`, plus `propalacticScale` sinusoidal forcing.
2. **Thermo** — Diffusion with `ThermoAlpha`, entropy floor injection, Laplacian coupling to phi, host heat from push constants, Tesla valve bias on flow direction.
3. **Flow** — Gradient magnitude mixed toward gate fidelity `GateF` with Tesla relaxation `teslaR`.

Representative clamp lines:

```glsl
imageStore(fieldPhi, fc, vec4(clamp(newPhi, -2.0, 2.0), 0.0, 0.0, 1.0));
imageStore(fieldThermo, fc, vec4(clamp(newThermo, 0.0, 1.5), 0.0, 0.0, 1.0));
imageStore(fieldFlow, fc, vec4(clamp(newFlow, 0.0, 1.0), gradX, gradY, 1.0));
```

`energy.comp` reads the same trio for thermo-themed visualization. Field probe modes in push constants (`pc.fieldProbe.w`) select Tesla valve flow, boundary thermo sampling, and edge highlighting.

## Host mirror: hardware fabric

After dispatch, `Pipeline::updateHardwareFromAnalogFields()` averages Phi/Thermo/Flow samples into `rtx().hardwareFabric` for status logging. This is a **read-only mirror** of GPU state for `ELLIE` `STATUS` lines and adaptive decisions—not a second simulation. NaN or runaway values in logs usually mean shader clamps failed or dispatch was skipped, not that the host mirror diverged intentionally.

Mouse probe injection (interactive mode) adds heat and vortex impulses through push constant / analog option paths documented in `FieldRtxFieldAbs.hpp`.

## Analog knobs (push constants)

Classic `PushConstants` and options menu FCC knobs control fabric physics:

| Knob | Effect |
|------|--------|
| `TimeScale` | Global dt multiplier |
| `ThermoAlpha` | Thermal diffusivity |
| `WaveSpeed` | Phi wave coefficient |
| `GateFidelity` | Flow gate mixing |
| `EntropyFloor` | Minimum thermo noise floor |
| `propalacticScale` | Cosmic forcing amplitude on phi |

Tesla valve bias publishes to **`data_bus` slots 31 and 34** via `FieldRtxFieldAbs` helpers, coupling fabric directionality to bus-visible telemetry the HUD can grep.

## SSBO tile cache (ZMM1024)

`FieldX86Die` SSBO (binding 1) includes a tail region **`ZMM1024`** used as shader-side tile cache for fabric samples on the x86 path. This lets the Field Die HUD hex-dump live phi/thermo/flow bits alongside accountant fields without a separate readback buffer. Expert debugging correlates `ZMM1024` offsets with `floatBitsToUint` hex lines in `CANVAS.comp` status render paths.

## Integration with Thermo Accountant

Binding **2** (`ThermoAccountant`) reads boundary thermo derived from `fieldThermo` (or proxy when fabric is idle). Fabric seeds in `clearFieldImages()` directly set the entropy floor that feeds `avgBoundaryThermo` and `entropyThisFrame` on the next `dispatch_canvas()`. F10 user reset (logged as `F10 THERMO` in `RayCanvas.hpp`) clears fields for fresh seeds—expert runs should note the discontinuity in accountant slots `[24–28]`.

## Source map

| Piece | Path |
|-------|------|
| Image create / destroy | `Navigator/engine/RayCanvas.hpp` → `createAnalogFieldFabric()` |
| Hardware mirror | `Navigator/engine/Pipeline.hpp` → `updateHardwareFromAnalogFields()` |
| Constants / abs helpers | `Navigator/engine/FieldRtxFieldAbs.hpp` |
| Classic evolve | `Navigator/shaders/compute/CANVAS.comp` |
| Thermo viz | `Navigator/shaders/compute/energy.comp` |
| Options | `Navigator/engine/OptionsMenu.hpp` (analog FCC knobs) |

## Operator workflow

```bash
./linux.sh run    # fabric allocated at RayCanvas ctor even on x86 default
```

Swipe to `CANVAS.comp` or `energy.comp` in the options menu to see full-field evolution visuals. On default x86, fabric still advances where the bound shader includes fabric dispatch—status thermo lines remain meaningful.

Watch for: stable `avgBoundaryThermo` in status block, non-zero `entropyThisFrame` after mouse activity, absence of `NaN` in `grep THERMO` output.

## Mastery tiers

**Beginner** — Understand bindings 8–10 as simulation health indicators. Run `./linux.sh run`, read status block thermo lines every ~5 seconds. Swipe to `energy.comp` once to see fabric driving visuals.

**Intermediate** — Tune `ThermoAlpha` and `propalacticScale` from options; observe `data_bus[31/34]` Tesla bias changes. Cross-couple: phi Laplacian spikes should raise thermo coupling terms in logs. Run headless with `AMOURANTHRTX_MAX_FRAMES=120`—fabric dispatch still executes.

**Expert** — Trace irreversibility: fabric diffusion work + probe dissipation → `ThermoAccountant::entropyThisFrame` → `data_bus[24]`. Cite `ZMM1024` tile cache reads in `x86.comp` / `CANVAS.comp` hex HUD paths. Correlate CFL clamps with `LOG_DEBUG_CAT("THERMO", ...)` dispatch lines. If thermo flatlines at exactly zero, check whether headless skipped clears (constructor logs `CTOR THERMO` for seed confirmation).

---

<p align="center"><img src="images/pages/11-03-field-fabric.png" width="100%" alt="Field fabric" /></p>

**Next:** [09-Thermo-Accountant](09-Thermo-Accountant)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.