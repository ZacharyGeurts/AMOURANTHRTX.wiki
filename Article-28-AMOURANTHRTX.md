# AMOURANTHRTX — Issue 28

**Presenter:** Amouranth · `Navigator/engine/AMOURANTHRTX.hpp` · Vulkan host fabric, device extensions, and the global `rtx()` singleton that owns every queue and buffer.

---

## Overview

Issue 28 is the Tide Temple recruitment cover for the engine itself—not a separate product or fork. AMOURANTHRTX is a hybrid Vulkan 1.4 field computer: a C++23 host process that owns SDL3, the swapchain, and a per-frame compute dispatch loop that simulates an x86 guest inside a single GPU storage buffer called the Field Die. The magazine cover frames rose-gold recruitment imagery; the implementation lives in three cooperating trees—`Navigator/` (host spine), `AmmoOS/` (desktop shell), and `dos/` (RTX-DOS guest media and shell)—integrated through `Pipeline.hpp` and bound to the default canvas `Navigator/shaders/compute/x86.comp`.

The engine is deliberately not a detached ray-march demo or a DOSBox wrapper. `navigator_main()` in `Navigator/Navigator.hpp` constructs `RayCanvas`, which calls `Pipeline::dispatch_canvas()` every frame. That dispatch packs `FieldSocket` push constants, pumps `FieldLayer` drivers against guest RAM, populates the Thermo Accountant at binding 2, and issues `vkCmdDispatch` for the active compute pipeline. Product behavior—the `C:\>` prompt, AmouranthOS taskbar, CHIPS emulators, and Big Grin telemetry grid—materializes as bytes in the 64 MiB SSBO plus VGA text at guest offset `0xB8000`, not as parallel host processes.

`AMOURANTHRTX.hpp` is the architectural throne file: it declares the nine required device extensions (swapchain, acceleration structure, ray tracing pipeline, deferred host operations, buffer device address, ray query, memory budget, dynamic rendering, synchronization2), defines the `rtx()` singleton that centralizes Vulkan lifetime, and exposes `Memory::measureReality()` for VRAM budgeting. Dual licensing (GPL v3+ or commercial terms) is stated in the repository `LICENSE`; feature gates are legal, not `#ifdef` switches in the build.

## Repository spine

| Tree | Role | Key entry |
|------|------|-----------|
| `Navigator/` | Host loop, Vulkan, pipelines, Field Die | `main.cpp` → `navigator_main()` |
| `Navigator/engine/` | RayCanvas, Pipeline, FieldLayer, ELLIE | `Pipeline::dispatch_canvas()` |
| `AmmoOS/core/` | AmouranthOS desktop shell | `FieldAmouranthOs.hpp` |
| `dos/` | RTX-DOS guest boot, shell, FAT | `FieldDos.hpp`, `FieldRtxShell.hpp` |
| `Navigator/shaders/compute/` | GPU execution | `x86.comp` (default canvas index 0) |

The operator entry point is always `./linux.sh` at the repository root. `./linux.sh run` performs the full debug build (icon atlas, shader sync, SPIR-V compile, CMake with GCC 14), stages RTX-DOS images when missing via `./linux.sh dos`, and launches `build/bin/Linux/AMOURANTHRTX`. No secondary boot utility or shader name is required for first contact with the Field Die.

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh          # debug build
./linux.sh run      # build + launch Field Die canvas
```

## Vulkan fabric (`AMOURANTHRTX.hpp`)

Device creation in `createLogicalDevice()` enables the extension set declared in `requiredDeviceExtensions` and constructs the global `rtx()` fabric: command pools, descriptor pools, acceleration structures, ray tracing pipelines, and the analog field images (Phi, Thermo, Flow) that bind on slots 8–10 during x86 dispatch. `FIELD_LAYOUT_VERSION` (**5**) in `Pipeline.hpp` must match struct layouts in `x86.comp` before `field_pipeline_layout` is considered valid.

Session timing and categorized logging flow through `ELLIE.hpp`—Captain Ellie's debugger persona. `TotalTime` seals monotonic session time; `FieldSocket::sealed_time` carries the GPU-facing scalar each dispatch. Status blocks logged roughly every five seconds report FPS, GPU milliseconds, and VRAM via `Memory::measureReality()`.

## Canvas kinds and default path

`Options::Canvas::CanvasKind` selects between two dispatch families:

| Kind | Shader family | Primary state |
|------|---------------|---------------|
| `X86Fields` | `x86.comp` | `FieldX86Die` SSBO, RTX-DOS + AmouranthOS |
| `Classic` | `CANVAS.comp` and swipe variants | Thermo+RT demos, hardware ray tracing studies |

Default operator configuration keeps canvas index 0 on `x86.comp`. Swiping canvases in the options menu changes shader family only—the global `rtx()` fabric, command pool, and die buffer persist across canvas changes.

## Headless and CI acceptance

Bounded sessions without a visible window remain valid acceptance signals:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
grep -E 'STATUS|THERMO|DISPATCH' run.log
```

Headless mode skips swapchain acquire/present but **still dispatches**—Thermo Accountant population, guest boot stages, and `STATUS` logs remain authoritative. `AMOURANTHRTX_SKIP_HOTSWAP=1` forces prebuilt SPIR-V when CI must not spawn background `x86` pipeline compile threads.

## Magazine legend vs engine truth

The Issue 28 cover is homage art in the Tide Temple lineage—stylized recruitment imagery, not commissioned likenesses and not API documentation. When cover bubbles disagree with headers, grep wins. Technical mastery for the stack spine lives on [Architecture](02-Architecture) and [Getting Started](01-Getting-Started); Field Die memory contracts on [04-Field-Die](04-Field-Die); telemetry on [05-Data-Bus](05-Data-Bus).

## Mastery tiers

**Beginner** — Clone, run `./linux.sh run`, confirm default canvas is Field Die (`x86.comp`) via `Options::Canvas::CurrentName()`. Read `Navigator/main.cpp` → `navigator_main()` → first `maybeUpdateCanvas()` in under ten minutes.

**Intermediate** — Trace one frame from SDL event through `dispatch_canvas()` to `vkCmdDispatch`. Compare `X86Fields` vs `Classic` push constant paths when swiping canvases. Install guest media with `./linux.sh dos` before expecting populated `C:\>` content.

**Expert** — Map `FieldLayer::pumpAll()` driver registry to guest IOCTL layers. Correlate `ProgramsCanvasReady` with hotswap promotion timing in `Pipeline::boot_x86_canvas()`. Read `AMOURANTHRTX.hpp` extension enablement against your GPU caps before enabling `RTX_PROBES=1` on classic study runs.

---

<p align="center"><img src="images/pages/14-article-28-amouranthrtx.png" width="100%" alt="Presenter card — Issue 28 AMOURANTHRTX" /></p>

**Next:** [Home](Home) · [Legends](Legends)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.