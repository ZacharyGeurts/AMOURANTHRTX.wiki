# Thermo Accountant — Issues 58–60

**Presenter:** Captain Ellie · Medical thermometer — `ThermoAccountant` at binding 2, mirrored on `data_bus[24–28]`.

---

## Overview

The Thermo Accountant is AMOURANTHRTX's per-frame energy ledger: a host-visible, shader-readable storage buffer at Vulkan binding **2** that records how much entropy the engine claims to have produced, what boundary temperature the analog fabric reports, what it cost to preserve the previous frame's coherence, and how much free energy (sealed time plus input activity) arrived to pay for that maintenance. The struct lives in `Pipeline.hpp`; it is populated inside `dispatch_canvas()` on **every** canvas kind, independent of whether the active `.comp` file reads all fields—host policy is thermodynamically honest even when a demo shader ignores the buffer.

Captain Ellie—the persona mapped to `ELLIE.hpp` in cast cards—is the debugger voice for these numbers: `LOG_*_CAT("THERMO", …)` lines in stderr use `THERMO_PINK` formatting, and the ~5 second status block in `RayCanvas::maybeUpdateCanvas()` repeats the same scalars for windowed operators. Irreversibility belongs in the log file, not the pitch deck; if `entropyThisFrame` is zero while the fabric is evolving, something is wrong with dispatch, not with the metaphor.

## Struct layout

```cpp
// Pipeline.hpp
struct alignas(16) ThermoAccountant {
    f32 entropyThisFrame;   // Landauer proxy + field work + probe dissipation
    f32 avgBoundaryThermo;  // mean boundary temperature / entropy density
    f32 prevMaintCost;      // negentropy to preserve previous-frame coherence
    f32 freeEnergyIncome;   // sealed time + input + living potentials
    u32 steps;              // frames accounted
    f32 pad[3];
};
```

Creation path: `create_thermo_accountant_buffer()` allocates a host-visible coherent buffer, maps it to `thermoAccountantMapped`, and binds it at slot 2 in `field_descriptor_layout`. `RayCanvas` constructor logs `Phase 1 thermodynamic accountant active (binding 2)` on success.

GLSL mirror in `CANVAS.comp` / `x86.comp`:

```glsl
layout(binding = 2) readonly buffer ThermoAccountant {
    float entropyThisFrame;
    float avgBoundaryThermo;
    float prevMaintCost;
    float freeEnergyIncome;
    uint  steps;
};
```

Shaders may modulate local dissipation based on these values—"pay for coherence" is an explicit design comment in `Pipeline.hpp`.

## Population algorithm (each dispatch)

`Pipeline::dispatch_canvas()` computes:

| Term | Source |
|------|--------|
| `fieldWork` | Fabric diffusion, wave work, coupling integrals |
| `probeDissipation` | Visual probe / swapchain / RT irreversibility |
| `prevCost` | Prior frame boundary maintenance (`prevMaintCost` history) |
| `boundaryThermo` | Sampled from `fieldThermo` or proxy when fabric idle |
| `freeE` | `TotalTime` sealed clock + input activity metrics |

Logged line (debug builds):

```
DISPATCH THERMO: entropyThisFrame calc — fieldWork=… probeDiss=… +prev => entropyProd=…
```

Written fields: `acct->entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost`, `freeEnergyIncome`, `steps++`.

Host heat on x86 includes `FieldX86Emu::hostCyclesLastFrame()` plus field work and Tesla entropy terms—guest CPU work is not invisible to the ledger.

## Data bus mirror

The accountant duplicates key scalars into `FieldSocket` / `Options::Canvas::DataBus` for HUD hex dumps and grep-friendly mirrors:

| Slot | Field |
|------|-------|
| `[24]` | `entropyThisFrame` (packed float bits) |
| `[25]` | `avgBoundaryThermo` |
| `[26]` | `prevMaintCost` |
| `[27]` | `freeEnergyIncome` |
| `[28]` | `steps` (integer) |

`packDataBus()` in AmouranthOS and classic paths copies the host array into push constants each frame so GPU and stderr agree.

## Operator observability

**Windowed** — Status block updates approximately every 5 seconds with `entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost`, `freeEnergyIncome`, `steps`. Early-trigger paths exist for short runs.

**F4** — Toggles honest maintenance cost display in HUD (documented in engine options).

**stderr grep**:

```bash
./linux.sh run 2>&1 | tee run.log
grep -E 'entropy|Boundary|prevMaint|THERMO' run.log
```

**Headless acceptance**:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ./linux.sh run 2>&1 | tee run.log
grep STATUS run.log
```

`LOG_SUCCESS_CAT("THERMO", "5s-status THERMO …")` fires when accountant pointers are non-null—valid CI signal alongside `STATUS` lines.

## Relationship to fabric and RTXProbe

| System | Binding | Interaction |
|--------|---------|-------------|
| Field fabric | 8–10 | Seeds and feeds `boundaryThermo` |
| Thermo Accountant | 2 | Aggregates fabric + probe + maintenance |
| RTXProbe | separate buffer | GPU ms timestamps when `RTX_PROBES=1` |

Expert analysis correlates accountant entropy with `RTXProbe::gpuMsCompute` on classic HW RT runs—not required for default x86 `./linux.sh run` acceptance.

Landauer/Bennett framing appears in header comments as interpretive context; numbers in logs are engineering proxies (field work integrals, probe costs), not laboratory calorimetry.

## Lifecycle events

| Event | Log category | Effect |
|-------|--------------|--------|
| Constructor | `CTOR THERMO` | Buffer create + descriptor bind |
| Field clear | `CLEAR THERMO` | Re-seed fabric entropy floor |
| F10 reset | `F10 THERMO` | User-triggered field zero |
| Resize | `ONRESIZE THERMO` | Fabric recreate, accountant rebound |
| First frame | `FIRSTFRAME THERMO` | `TotalTime` sealed entropy logged |

`install_apocalypse_handler()` in `navigator_main` (via `ELLIE.hpp`) ensures fatal signals dump context—accountant state may appear in apocalypse stderr.

## Source map

| Piece | Path |
|-------|------|
| Struct + populate | `Navigator/engine/Pipeline.hpp` |
| Descriptor bind | `Navigator/engine/RayCanvas.hpp` → `updateDescriptorSet()` |
| Logging macros | `Navigator/engine/ELLIE.hpp` (`LOG_*_CAT`, `THERMO_PINK`) |
| Status block | `RayCanvas::maybeUpdateCanvas()` ~5 s timer |
| Shader read | `Navigator/shaders/compute/x86.comp`, `CANVAS.comp` binding 2 |
| Time seal | `ELLIE.hpp` → `TotalTime` |

## Mastery tiers

**Beginner** — Run `./linux.sh run`, watch status block for thermo lines. Run the grep pattern above; confirm `entropyThisFrame` is non-zero after moving the mouse on a classic canvas.

**Intermediate** — Map slots `[24–28]` to accountant fields while reading `DISPATCH THERMO` debug lines. Toggle F4 maintenance display. Compare headless `MAX_FRAMES` log output with windowed 5 s status—they should match scalar magnitudes within float noise.

**Expert** — Verify binding 2 is `readonly` in shader and `host-visible` in Vulkan—layout mismatch is a validation error. Trace `prevMaintCost` accumulation across HDR clears (`clearHDRImages` resets boundary negentropy state). Cite Bennett/Landauer only when log numbers match integrals you can reproduce from `fieldWork` and `probeDissipation` terms. Classic FCC harmonics guard runs before dispatch when required by canvas kind—accountant still populates even if shader early-outs visually.

---

<p align="center"><img src="images/pages/12-09-thermo-accountant.png" width="100%" alt="Thermo Accountant" /></p>

**Next:** [10-Observability](10-Observability)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.