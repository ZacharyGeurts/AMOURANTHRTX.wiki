# Glossary — Issues 34–36

**Presenter:** Emiru · core vocabulary for the Field Die stack · verify every term in headers, not on cover art.

---

## Overview

This glossary defines symbols that appear across AMOURANTHRTX headers, compute shaders, and stderr logs. The engine uses overloaded plain English words—*field*, *die*, *bus*, *canvas*—with precise C++ and GLSL meanings. When documentation, a status block, or a presenter whiteboard disagrees with `Navigator/engine/*.hpp`, the headers win.

Terms are grouped by subsystem. Slot constants for `data_bus[64]` are defined in `FieldRtxFieldAbs.hpp` and packed in `Pipeline::dispatch_canvas()`; do not invent indices. Layout version `FIELD_LAYOUT_VERSION` (currently **5**) gates descriptor set rebuilds in `Pipeline.hpp`.

## Field Die and guest memory

| Term | Definition |
|------|------------|
| **Field Die** | The GPU-resident x86 simulation arena: `FieldX86Die` SSBO at binding **1**, driven by `x86.comp` after `./linux.sh run`. Host size derives from `FieldPlatform::FIELD_X86_DIE_UINTS`. |
| **Guest RAM** | `FieldPlatform::GUEST_RAM_BYTES` (**64 MiB**) of linear byte storage inside the die, plus header and tail regions for cycle counters, fabric tiles, and paging metadata. |
| **VGA text** | IBM PC color text buffer convention at guest offset **0xB8000**; AmouranthOS and RTX-DOS chrome render into this region. |
| **C: hot mirror** | `FieldPlatform::HD_MIRROR_BYTE` (**0x01000000**) — fast RAM window mirroring logical drive C:; full 4 GiB HD image lives in `assets/dos/rtx_dos_hd.img`. |
| **Big Grin** | Product aesthetic and console HUD layer for the x86 FieldSocket canvas—rose-gold chrome, die-facing status, not a separate executable. |
| **RTX-DOS 7.0** | Marketing and shell name for the GPU field DOS environment (`FieldRtxHelp::PRODUCT`); launched by the host binary, not DOSBox. |
| **FIELD_LAYOUT_VERSION** | `inline constexpr uint32_t` in `Pipeline.hpp` (value **5**); host and shader struct layouts must match before pipelines bind. |

## Host–GPU interface

| Term | Definition |
|------|------------|
| **FieldSocket** | `struct FieldSocket` in `Pipeline.hpp` — push constant block for x86 canvases: `sealed_time`, `control`, `data_bus[64]`, `address_bus[16]`, entropy seed, mouse, viewport. Mirrored in `x86.comp`. |
| **data_bus[64]** | `u32 data_bus[64]` inside `FieldSocket` and `Options::Canvas::DataBus` on the host. Telemetry spine: analog field scales (slots 16–23), Thermo Accountant readback (24–26), AmouranthOS flags (e.g. slot 42), packed each dispatch. |
| **PushConstants** | Larger `alignas(16) PushConstants` struct for classic thermo+RT canvases—analog time, wave speed, gate fidelity, propalactic scale—distinct from the minimal FieldSocket path. |
| **CanvasKind** | `enum class CanvasKind { Classic, X86Fields }` — determines whether dispatch uses the FieldSocket die layout or the classic RT push-constant layout. |
| **linux.sh** | Repository root build and launch script — operator entry for compile, `./linux.sh run`, `./linux.sh dos`, QA, and cross-target builds. Not optional convenience. |
| **LOAD_SHADER** | Internal `Pipeline.hpp` constant (`"aos_load"`) — prebuilt SPIR-V used during background `x86.comp` pipeline compile; operators never invoke this by name. |
| **Hotswap** | Internal `boot_x86_canvas()` path promoting to full `x86` pipeline; skipped when `AMOURANTHRTX_SKIP_HOTSWAP=1`. Launch remains `./linux.sh run`. |
| **ProgramsCanvasReady** | `Options::Canvas::ProgramsCanvasReady` — host flag gating CHIPS emulators until live `x86` replaces the load shell. |

## Subsystems and silicon

| Term | Definition |
|------|------------|
| **AmmoOS / AmouranthOS** | Desktop shell in `AmmoOS/core/FieldAmouranthOs.hpp` — Start menu, taskbar, texture bindings **11–14**, seeds guest RAM chrome after `RayCanvas` construction. |
| **CHIPS** | Header-only emulator tree under `Navigator/engine/CHIPS/` — 6502, NES, SMS, Atari 2600, and related silicon re-exported by `Ammo*` modules. Not a separate runtime DLL. |
| **Field Fabric** | Analog images Phi (binding **8**), Thermo (**9**), Flow (**10**) — voltage/clock, heat/leakage, and data-movement fields created in `RayCanvas::createAnalogFieldFabric()`. |
| **Thermo Accountant** | `struct ThermoAccountant` at SSBO binding **2** — per-frame `entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost`, `freeEnergyIncome`, `steps`. Host-visible; logged under `THERMO` and mirrored into `data_bus`. |
| **RTXProbe** | Optional `struct RTXProbe` buffer for GPU timestamp and pipeline statistics when `RTX_PROBES=1`; zero overhead when disabled. |
| **Holographic boundary** | HDR image pair (current + previous) plus field fabrics—the primary information surface from which bulk scene content is reconstructed; Thermo Accountant measures boundary maintenance cost. |
| **Propalactic** | Large-scale coupling scale (`Options::AnalogFields::PropalacticScale`, default ~0.23) driving self-organization in analog fields—filaments, arms, voids—not a separate shader file. |

## Host runtime fabric

| Term | Definition |
|------|------------|
| **rtx()** | Global Vulkan fabric in `AMOURANTHRTX.hpp` — instance, device, queues, `hardwareFabric` spiderweb, VRAM budget (`VRAMReality`). |
| **TotalTime** | Session clock in `ELLIE.hpp` — sealed monotonic time and entropy seed referenced in `FieldSocket::sealed_time` and status logs. |
| **ELLIE** | `Navigator/engine/ELLIE.hpp` — categorized logging (`LOG_*_CAT`), apocalypse handler, THERMO_PINK styling for thermodynamic categories. |
| **navigator_main()** | `Navigator/Navigator.hpp` entry — SDL, Vulkan, swapchain, `RayCanvas` construction, main loop. |
| **maybeUpdateCanvas()** | `RayCanvas.hpp` per-frame entry — input pump, `dispatch_canvas()`, present (skipped headless), status blocks. |
| **Landauer** | Physical lower bound on erasing information; Thermo Accountant uses a Landauer **proxy** for `entropyThisFrame`, not a literal joule measurement from the GPU driver. |

## Environment shorthand

| Variable | Meaning |
|----------|---------|
| `AMOURANTHRTX_HEADLESS` | Offscreen session; no swap present |
| `AMOURANTHRTX_MAX_FRAMES` | Bounded dispatch count; forces headless |
| `AMOURANTHRTX_SKIP_HOTSWAP` | Prebuilt SPIR-V only |
| `FIELD_DEBUG` | Field die HUD |
| `RTX_PROBES` | Enable RTXProbe instrumentation |

Full operator list: [Getting Started](01-Getting-Started) · `dos/FieldRtxHelp.hpp`.

## Mastery tiers

**Beginner** — Keep this page open while reading first `STATUS` and `THERMO` log lines. Learn the three buses: **FieldSocket push constants**, **data_bus telemetry**, and **guest linear RAM** inside the die.

**Intermediate** — When swiping canvases in the options menu, only the shader family changes (`Classic` vs `X86Fields`); `rtx()` and the die SSBO persist. Default boot path is always `./linux.sh run` → Field Die.

**Expert** — Cross-reference `FieldPlatform.hpp` byte map (XMS pool, RAID stripe geometry, spill RAM) with `x86.comp` struct layout. Cite `FieldRtxFieldAbs.hpp` for stable `data_bus` slot names in design notes—never duplicate slot numbers from memory.

---

<p align="center"><img src="images/pages/03-12-glossary.png" width="100%" alt="Presenter card — Glossary" /></p>

**Next:** [11-Build-And-Run](11-Build-And-Run)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.