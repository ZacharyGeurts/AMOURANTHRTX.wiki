# Performance — Issues 70–72

**Presenter:** Captain Ellie · `Navigator/engine/ELLIE.hpp` · Military metrics officer persona for GPU timing, VRAM reality, and probe discipline.

---

## Overview

Performance work on AMOURANTHRTX is measurement-first: structured ELLIE logs, optional GPU timestamp probes, and bounded headless batches—not subjective frame feel. Captain Ellie is the documentation persona for the status block that reports FPS, GPU milliseconds, and VRAM every ~5 seconds in interactive mode via `RayCanvas` and `Memory::measureReality()`.

The Issues 70–72 cover frames military metrics presentation. The engineering contract is that the same hard numbers appear at 3 AM with `AMOURANTHRTX_HEADLESS=1` as during a windowed `./linux.sh run` session. Cover-art OCR is not a profiler.

Field Die cost on consumer RTX is dominated by `x86.comp` dispatch plus `FieldLayer::pumpAll()` guest pumps. Classic canvas paths add hardware ray tracing and sub-micron adaptive FCC guards; disabling those guards without understanding the thermo coupling can cause global frame collapse on the classic path—a separate concern from default x86 operator performance.

## Measurement surfaces

| Signal | Source | Access |
|--------|--------|--------|
| Frame time | Status block / `TotalTime` delta | stderr `STATUS` category |
| FPS | `RayCanvas` rolling estimate | stderr ~5 s interval |
| GPU load | `GPUFabric` summary | stderr `STATUS` |
| VRAM | `Memory::measureReality()` | `VRAMReality` struct in `AMOURANTHRTX.hpp` |
| GPU probes | `Pipeline::RTXProbe` | `RTX_PROBES=1` or `AMOURANTHRTX_RTX_PROBES=1` |
| Guest CPU | `FieldX86Emu::hostCyclesLastFrame()` | Bus slot 1; Ammo exec slot 30 |
| Thermo cost | `ThermoAccountant` | Binding 2; bus slots 24–28; `THERMO` logs |

`RTX_PROBES` enables timestamp queries and pipeline statistics with **zero overhead when off**—no probe pools, no extra command inserts, no feature enablement until explicitly requested. `AMOURANTHRTX.hpp` also supports automagic probe enablement on capable cards when environment variables are set.

## Baseline capture workflow

Establish reproducible baselines before A/B shader or bus changes:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=300 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee perf.log
```

Compare runs with:

- Fixed `AMOURANTHRTX_MAX_FRAMES` (same dispatch count)
- Same `AMOURANTHRTX_BENCH_W` / `AMOURANTHRTX_BENCH_H` if set (≥ 640×480)
- Same canvas index (default 0 = `x86.comp`)
- Same RTX-DOS media state (`./linux.sh dos` installed or not)

```bash
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint|hostCycles' perf.log
```

Fast iteration during tuning:

```bash
./linux.sh single    # -j1 rebuild + launch for shader edit loop
```

## Field Die vs classic cost model

| Path | Primary cost | Probe recommendation |
|------|--------------|----------------------|
| `X86Fields` (`x86.comp`) | SSBO guest interpret + layer pumps + AmouranthOS blit | `STATUS` + bus slot 1; `FIELD_DEBUG=1` for HUD bands |
| `Classic` (`CANVAS.comp`) | Thermo fields + optional HW RT | `RTX_PROBES=1` for timestamp breakdown |

Default operator path (`./linux.sh run`) stays on Field Die. Enable `RTX_PROBES=1` on classic/HW RT study runs to inspect `RTXProbe` ring buffers without conflating results with x86 guest pump timing.

## Adaptive render scale

`RayCanvas` adjusts render scale based on measured refresh via `Swapchain::updateRefreshEstimate()`. Status logs report adaptive decisions—grep `adaptive` alongside `GPU load` when investigating frame pacing. Sub-micron adaptive paths on classic canvases interact with FCC guards; correlate thermo accountant steps (bus slots 24–28) when adaptive changes coincide with entropy spikes.

## VRAM budgeting

`Memory::measureReality()` queries `VK_EXT_memory_budget` when available and reports:

| Field | Meaning |
|-------|---------|
| `total` | Device-local heap total |
| `driver_footprint` | Driver-resident allocation |
| `usable` | Budget minus safety margin |
| `remaining` | Headroom for growth |
| `max_alloc_size` | Largest single allocation attempt |

The Field Die SSBO (64 MiB guest + tail), analog field images, AmouranthOS texture bindings 11–14, and HDR output target all compete for the same device budget. Status-block VRAM lines are the operator-facing summary; `measureReality()` is the host-side source.

## Headless performance testing

Headless mode (`AMOURANTHRTX_HEADLESS=1` or `AMOURANTHRTX_MAX_FRAMES=N`) skips swapchain acquire/present waits but **still dispatches**—making it valid for CI performance regression without GPU presentation overhead:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=600 ./build/bin/Linux/AMOURANTHRTX 2>&1 | \
  rg 'STATUS|TotalTime|GPU'
```

`AMOURANTHRTX_SKIP_HOTSWAP=1` removes background pipeline compile variance from first-frame timing in automated runs.

## Mastery tiers

**Beginner** — Read GPU ms and FPS in the status block during windowed `./linux.sh run`. Learn three grep patterns: `STATUS`, `THERMO`, `GPU load`.

**Intermediate** — Run headless A/B batches with fixed `MAX_FRAMES` before and after shader edits. Use `./linux.sh single` for iteration. Compare bus slot 1 (`CyclesPerFrame` request) against guest cycle logs.

**Expert** — Correlate `RTXProbe` ring buffer with thermo accountant steps on classic paths. Watch for global frame collapse when disabling FCC guards. Use `FieldRuntimeInfo` env mirrors for CI. Separate x86 dispatch cost from HW RT cost by canvas kind before optimizing the wrong pipeline.

---

<p align="center"><img src="images/pages/19-performance.png" width="100%" alt="Presenter card — Performance" /></p>

**Next:** [Commercial](Commercial)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.