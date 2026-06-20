# Observability — Issues 61–63

**Presenter:** Captain Ellie · Military hawk-eye — `ELLIE` logging, GPU probes, and grep-friendly `STATUS` lines.

---

## Overview

Observability in AMOURANTHRTX is the discipline of making the engine legible at 3 AM: structured categories in `ELLIE.hpp`, repeating status blocks in the window and on stderr, optional GPU timestamp probes, and environment-driven dumps that never require attaching a GUI debugger to accept a build. The debugger persona **Captain Ellie** maps directly to `ELLIE.hpp`—not a separate tool, but the logging fabric (`TotalTime`, `LOG_*_CAT`, `THERMO_PINK`, `install_apocalypse_handler()`) wrapped around every dispatch, Vulkan call, and AmouranthOS chrome tick.

The operator contract is simple: **`./linux.sh run`** for interactive truth, or **`AMOURANTHRTX_HEADLESS=1`** with frame limits for CI. Do not trust cover-art OCR or screenshot pixels for thermo numbers; trust `grep STATUS` and `grep THERMO` on captured stderr. Headless mode still runs `dispatch_canvas()`—only swapchain acquire/present are skipped—so accountant population, fabric evolution, and guest simulation remain valid acceptance signals.

## ELLIE logging system

`Navigator/engine/ELLIE.hpp` provides level- and category-tagged macros built on `std::source_location::current()`:

| Macro family | Example categories |
|--------------|-------------------|
| `LOG_DEBUG_CAT(cat, …)` | `RAYCANVAS`, `PIPELINE`, `VULKAN`, `THERMO` |
| `LOG_SUCCESS_CAT(cat, …)` | `ELLIE`, `AMOURANTH`, `THERMO` |
| `LOG_INFO_CAT(cat, …)` | `MAIN`, `NAVIGATOR` |
| `LOG_ERROR_CAT(cat, …)` | Fatal-adjacent paths |

Startup sequence logs:

```
ELLIE ONLINE — AMOURANTH RTX ENGINE AWAKENED
Session entropy: 0x… | TotalTime sealed
THERMO category online (THERMO_PINK=…)
Apocalypse handler installed
```

`TotalTime` seals monotonic session time; `FieldSocket::sealed_time` carries the GPU-facing scalar. Every `LOG_*_CAT` line includes file, line, and function for pinpointing—critical when hotswap threads interleave with main-loop dispatch.

Color constants (`THERMO_PINK`, `AMOURANTH`, `ELECTRIC_BLUE`) format stderr for human scanning; automation should still grep plain text tokens, not ANSI codes.

## Status block and grep patterns

`RayCanvas::maybeUpdateCanvas()` emits aggregated status on a ~5 second cadence (with early-trigger for short runs):

| Token | Meaning |
|-------|---------|
| `STATUS` | Frame spine summary |
| `entropyThisFrame` | Accountant entropy proxy |
| `avgBoundaryThermo` / `Boundary` | Fabric boundary temperature |
| `prevMaint` / `prevMaintCost` | Coherence maintenance cost |
| `freeEnergyIncome` | Input + time throughput |
| `GPU load` | Adaptive render scale / GPU ms hints |
| `VRAM` | `Memory::measureReality` budget read |
| `adaptive` | Render scale decisions |
| `entropy` | Session / fabric entropy markers |

**Primary operator grep**:

```bash
./linux.sh run 2>&1 | tee run.log
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' run.log
```

**Thermo-focused grep**:

```bash
grep -E 'entropy|Boundary|prevMaint|THERMO' run.log
```

**Headless CI capture**:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./linux.sh run 2>&1 | tee run.log
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' run.log
```

Note: CI examples may invoke the built binary directly under `build/bin/Linux/AMOURANTHRTX` after `./linux.sh` build; operator entry remains `./linux.sh run` for day-to-day work.

## Environment instrumentation

| Variable | Effect |
|----------|--------|
| `AMOURANTHRTX_HEADLESS=1` | Offscreen SDL; skip present; dispatch continues |
| `AMOURANTHRTX_MAX_FRAMES=N` | Bounded run for automation |
| `AMOURANTHRTX_RTX_PROBES=1` | Enable `Pipeline::RTXProbe` GPU timestamps |
| `AMOURANTHRTX_SKIP_HOTSWAP=1` | Prebuilt SPIR-V only; predictable CI logs |
| `AMOURANTHRTX_SNAP_OUT` / `SNAP_FRAME` | HDR framebuffer dump |
| `AMOURANTHRTX_NES_FB_SNAP` | NES guest framebuffer dump |
| `AMOURANTHRTX_AOS_TEST` | AmouranthOS chrome test drivers |

`RTXProbe` (`Pipeline.hpp`) mirrors the accountant pattern: host-visible buffer with `gpuMsCompute`, `gpuMsRT`, invocation counts, AS compaction size—zero overhead when disabled (no pools, no extra command inserts).

## Apocalypse handler

`install_apocalypse_handler()` in `navigator_main` registers signal handlers before engine lifetime begins. Fatal faults dump contextual stderr (including recent `ELLIE` state) instead of silent exit—essential when debugging Vulkan validation layers or guest RAM corruption from CHIPS cores.

## QA and test harnesses

```bash
./linux.sh qa    # full DOS/Windows/AOS QA suite
```

Notable test sources:

| Script | Validates |
|--------|-----------|
| `scripts/qa_amouranthos_test.cpp` | AmouranthOS chrome, `ProgramsCanvasReady` |
| `scripts/qa_rtx_ammos_test.cpp` | RTX widget + AmmoOS integration |
| `scripts/qa_nes_cpu_test.cpp` | CHIPS 6502 opcode paths |
| `scripts/qa_app_journal_test.cpp` | Session journal persistence |

`FieldAosTest.hpp` provides env-driven AOS acceptance without manual clicking.

## Telemetry surfaces (quick reference)

| Surface | Location | Carries |
|---------|----------|---------|
| `ELLIE` stderr | `ELLIE.hpp` | All categorized logs |
| Status block | `RayCanvas.hpp` | 5 s thermo + GPU summary |
| `ThermoAccountant` | binding 2 + `data_bus[24–28]` | Entropy ledger |
| `RTXProbe` | `Pipeline.hpp` | GPU ms when probes on |
| `FieldRuntimeInfo` | `FieldRuntimeInfo.hpp` | CI mirrors, build stamps |
| VRAM | `Memory::measureReality` | Budget + pressure |
| AmouranthOS stderr | `[AMOURANTHOS]` prefix | Boot and chrome events |

## Source map

| Piece | Path |
|-------|------|
| Logging core | `Navigator/engine/ELLIE.hpp` |
| GPU probes | `Navigator/engine/Pipeline.hpp` → `RTXProbe` |
| VRAM measure | `Navigator/engine/Memory.hpp` (via `measureReality`) |
| Status emission | `Navigator/engine/RayCanvas.hpp` |
| Main entry | `Navigator/main.cpp` → `navigator_main()` |
| AOS tests | `AmmoOS/core/FieldAosTest.hpp` |
| Runtime mirrors | `Navigator/engine/FieldRuntimeInfo.hpp` |

## Mastery tiers

**Beginner** — Run `./linux.sh run`, learn three grep tokens: `STATUS`, `THERMO`, `AMOURANTHOS`. Watch the in-window status block; confirm it matches stderr every ~5 seconds. Do not use screenshots as test artifacts.

**Intermediate** — Run headless `MAX_FRAMES=120` in CI; require non-empty `grep STATUS` output. Enable `RTX_PROBES=1` on classic canvas study runs; read `gpuMsCompute` vs adaptive scale lines. Use `./linux.sh qa` before tagging releases.

**Expert** — Correlate `RTXProbe` buffer with `ThermoAccountant` and `data_bus[24–28]` in the same log window. Read `FieldRuntimeInfo` mirrors for CI reproducibility. Trace `LOG_DEBUG_CAT("DISPATCH THERMO"…)` volume vs `ENABLE_DEBUG` compile flags. Parse apocalypse handler output after forced `SIGSEGV` in dev builds. Map `ProgramsCanvasReady` log transitions to hotswap promotion timestamps—emulator silence before promotion is expected, not failure.

---

<p align="center"><img src="images/pages/13-10-observability.png" width="100%" alt="Observability" /></p>

**Next:** [Performance](Performance)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.