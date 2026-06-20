# Getting Started — Issues 31–33

**Presenter:** Captain Ellie · `Navigator/engine/ELLIE.hpp` · structured logging, `TotalTime`, and operator discipline for first boot.

---

## Overview

AMOURANTHRTX is not a standalone ray-march toy or a detached DOSBox binary. It is a C++23 host process that owns SDL3, Vulkan 1.4, and a compute dispatch loop simulating an x86 guest inside a GPU storage buffer called the Field Die. The product surface shown to the operator is **RTX-DOS 7.0** with AmouranthOS chrome; the default runtime canvas is `Navigator/shaders/compute/x86.comp`, selected at index 0 in the canvas list.

This page is the minimum path from clone to a running window (or bounded headless session). Every step below maps to symbols you can grep in the repository—presenter cover art is homage only and must not be treated as API documentation.

## Repository and build contract

Clone the engine tree and treat `./linux.sh` at the repository root as the authoritative build orchestrator. The script is not a thin wrapper: it generates the AmouranthOS icon atlas, synchronizes compute shader sources, compiles SPIR-V via the shader Makefile, configures CMake (GCC 14 on Linux debug builds), and optionally restores a warm Vulkan pipeline cache so the first interactive `x86.comp` compile does not block startup for minutes.

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh          # debug Linux build (icons, shaders, CMake)
./linux.sh run      # build + launch AMOURANTHRTX
```

On success the debug binary lands at `build/bin/Linux/AMOURANTHRTX`. Release, Windows cross-compile, and WebAssembly targets are documented on [Build & Run](11-Build-And-Run); the default operator path is debug Linux via `./linux.sh run`.

If RTX-DOS guest images are missing from `assets/dos/`, install them before expecting a populated `C:\>` prompt:

```bash
./linux.sh dos
```

That delegates to `scripts/dos.sh`, which stages `rtx_dos_hd.img` and related assets used by `FieldDos::bootGuest()` inside the die.

## Process entry and session spine

The executable entry is `Navigator/main.cpp`, which forwards to `navigator_main()` in `Navigator/Navigator.hpp`. Startup ordering is deliberate and logged under ELLIE categories (`MAIN`, `VULKAN`, `THERMO`, `RAYCANVAS`):

1. **Help short-circuit** — `-h`, `--help`, `/help` print `FieldRtxHelp::printBinaryHelp()` and exit.
2. **Diagnostics fabric** — apocalypse handler, `Logging::Logger::startup()`, `TotalTime` sealed for the session.
3. **Environment parsing** — headless mode, frame bounds, bench resolution, validation layer policy (see table below).
4. **SDL3** — hidden Vulkan window created first; shown only in non-headless mode. `INPUT.init()` wires keyboard, mouse, and audio.
5. **Vulkan** — instance, surface (optional in headless), logical device with RT extensions from `AMOURANTHRTX.hpp`, transient command pool, swapchain (dummy extent when headless).
6. **RayCanvas** — `std::make_unique<RayCanvas>(width, height, window)` constructs pipelines, boots the Field Die canvas, initializes AmouranthOS, seeds guest RAM, and allocates the analog field fabric (Phi / Thermo / Flow).
7. **Frame loop** — `while (isRunning) { raycanvas->maybeUpdateCanvas(isRunning); }` until SDL quit, destroy, or `AMOURANTHRTX_MAX_FRAMES` exhausts.

Captain Ellie’s logging categories become useful immediately: grep stderr for `STATUS` (roughly every five seconds in interactive mode) and `THERMO` for entropy and boundary metrics populated by the Thermo Accountant on binding 2.

## First window: what `./linux.sh run` delivers

The operator command is **`./linux.sh run`**—not a separate boot utility or shader name. That single invocation builds (if needed), stages RTX-DOS images when missing, and execs `build/bin/Linux/AMOURANTHRTX`. Everything below happens automatically inside the binary after `linux.sh` hands off.

| Stage | What you see | What the engine does |
|-------|--------------|----------------------|
| Build | `linux.sh` banner, shader compile, CMake | Icons, SPIR-V, pipeline cache copy |
| Launch | Window appears (or headless log stream) | `navigator_main()` → `RayCanvas` ctor |
| Field Die live | Big Grin HUD or AmouranthOS desktop | Default canvas `x86.comp` on the 64 MiB SSBO |
| Guest ready | `C:\>` or desktop chrome | `FieldDos::bootGuest()` after `./linux.sh dos` media is present |

On first frames you should see AmouranthOS taskbar or RTX-DOS shell content—not a classic raymarch demo unless you swipe canvases in the options UI. VGA text lands at guest offset `0xB8000`; the C: hot mirror sits at `0x01000000` per `FieldPlatform.hpp`; AmouranthOS textures bind on descriptor slots 11–14.

**Implementation note (grep only):** `Pipeline::boot_x86_canvas()` may compile the full `x86.comp` pipeline in the background while prebuilt SPIR-V serves the first dispatches. That internal hotswap is not an operator step—use `./linux.sh run` and read `CANVAS` logs if you care about promotion timing. CI may set `AMOURANTHRTX_SKIP_HOTSWAP=1` to skip background compile entirely.

## Environment variables (host)

These are read at startup in `navigator_main()` and downstream dispatch paths. Names are exact—copy from source, not from cover bubbles.

| Variable | Effect |
|----------|--------|
| `AMOURANTHRTX_HEADLESS=1` or `HEADLESS=1` | Offscreen SDL driver, dummy audio, hidden window, swap present/acquire skipped |
| `AMOURANTHRTX_MAX_FRAMES=N` (N > 0) | Forces headless and exits after N `maybeUpdateCanvas()` dispatches |
| `AMOURANTHRTX_DEBUG=1` | Same headless hints as above |
| `AMOURANTHRTX_SKIP_HOTSWAP=1` | Prebuilt SPIR-V only; no background `x86` pipeline compile |
| `AMOURANTHRTX_VALIDATION=1` | Enables Vulkan validation layers (disabled by default) |
| `AMOURANTHRTX_BENCH_W` / `AMOURANTHRTX_BENCH_H` | Override default framebuffer dimensions (≥ 640×480) |
| `FIELD_DEBUG=1` | Field die HUD and extended `FieldSocket` debug paths in dispatch |
| `RTX_PROBES=1` | GPU timestamp and pipeline statistics probes (zero cost when off) |

**Bounded CI example** — reproducible dispatch without a visible window:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX
```

A clean run should log canvas promotion, guest boot stages, and at least one `STATUS` block with FPS, GPU milliseconds, and VRAM figures before exit.

## Stack map (where to read next)

| Concern | Primary headers / paths |
|---------|---------------------------|
| Entry + main loop | `Navigator/Navigator.hpp`, `Navigator/main.cpp` |
| Frame scheduling | `Navigator/engine/RayCanvas.hpp` → `maybeUpdateCanvas()` |
| Dispatch + FieldSocket | `Navigator/engine/Pipeline.hpp` → `dispatch_canvas()`, `boot_x86_canvas()` |
| Vulkan host fabric | `Navigator/engine/AMOURANTHRTX.hpp` → `rtx()`, extensions, VRAM budget |
| Logging + timing | `Navigator/engine/ELLIE.hpp` → `LOG_*_CAT`, `TotalTime`, THERMO_PINK |
| Guest DOS | `dos/FieldDos.hpp` → `bootGuest()` |
| Desktop shell | `AmmoOS/core/FieldAmouranthOs.hpp` |
| Die memory layout | `Navigator/engine/FieldPlatform.hpp` |
| Default compute shader | `Navigator/shaders/compute/x86.comp` |

## Mastery tiers

**Beginner** — Run `./linux.sh run` and confirm desktop chrome or `C:\>` inside the die. Read stderr `STATUS` lines for FPS and GPU time; do not infer timings from presenter art.

**Intermediate** — Use `./linux.sh dos` before expecting C: drive content. For scripted smoke tests after build: `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX`. Grep `CANVAS` if boot seems slow on a cold pipeline cache.

**Expert** — Trace `boot_x86_canvas()` and internal `LOAD_SHADER` hotswap deferral (`DEFERRED_HOTSWAP_MIN_FRAMES`, `pending_hotswap_target`) against `ProgramsCanvasReady`. Correlate `FieldSocket::data_bus[64]` packing in `dispatch_canvas()` with `Options::Canvas::DataBus` on the host. Use `RTX_PROBES=1` only when studying GPU timing—not on the default `./linux.sh run` path.

---

<p align="center"><img src="images/pages/02-01-getting-started.png" width="100%" alt="Presenter card — Getting Started" /></p>

**Next:** [12-Glossary](12-Glossary) · [Working with Grok](WorkingWithGrok)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.