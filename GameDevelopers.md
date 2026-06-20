# Game Developers — Issues 67–69

**Presenter:** Valkyrae · `Navigator/engine/Pipeline.hpp` · FCC gaming blazer persona for daily iteration on consumer RTX hardware.

---

## Overview

AMOURANTHRTX is engineered for game-developer iteration velocity: one canvas, one dispatch loop, live telemetry, and bounded headless batches that reproduce without a visible window. The Issues 67–69 cover frames FCC gaming presentation; the daily loop is `./linux.sh single` for shader-edit cycles plus `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=N` batches for acceptance evidence.

You are not juggling separate engine and tool processes. Default canvas index 0 (`x86.comp`) carries AmouranthOS desktop chrome, RTX-DOS shell, CHIPS emulators, and guest RAM inside the Field Die SSBO. CHIPS ticks, Ammo program execution, and VGA updates all gate through `Pipeline::dispatch_canvas()` on the same frame clock as SDL input and status logging.

## Daily iteration loop

| Step | Command / action | Purpose |
|------|------------------|---------|
| 1. Fast rebuild | `./linux.sh single` | `-j1` build + launch for shader edit loop |
| 2. Bounded run | `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=240 ./build/bin/Linux/AMOURANTHRTX` | Reproducible dispatch without window |
| 3. Grep evidence | `grep -E 'STATUS|GPU|FAIL|THERMO' run.log` | Acceptance signals from ELLIE categories |
| 4. Fix | Bus slot, layer pump, or shader constant | Targeted change from log line |
| 5. QA harness | `./linux.sh qa` | Full DOS/Windows QA when touching guest paths |

```bash
./linux.sh single
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=240 ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
```

Environment shortcuts for game-integration testing:

| Variable | Effect |
|----------|--------|
| `AMOURANTHRTX_LAUNCH_DOOM=1` | Auto-queue GPU Doom launch path when exec idle |
| `AMOURANTHRTX_NES_ACCURACY=1` | Stricter NES timing via `FieldNesAccuracy.hpp` |
| `AMOURANTHRTX_RTX_PROBES=1` | GPU timestamp and pipeline statistics |
| `FIELD_DEBUG=1` | Field die HUD and extended bus telemetry |

## Launch and execution stack

AmouranthOS applications queue through the launch subsystem and execute inside guest RAM:

| Need | Header | Role |
|------|--------|------|
| Launch queue | `AmmoOS/core/FieldAmouranthLaunch.hpp` | `queueGui(GuiApp::Shell)` etc. |
| Exec pump | `AmmoOS/core/FieldAmouranthExec.hpp` | `execPending(ram)`, shell GUI paint |
| GPU Doom | `Navigator/engine/FieldDoomGpu.hpp` | Guest Doom framebuffer path |
| NES | `Navigator/engine/FieldAmmoNes.hpp` | CHIPS NES facade |
| Genesis / SMS / SNES | `FieldAmmoGenesis.hpp`, siblings | Per-system CHIPS integration |
| CHIPS core | `Navigator/engine/CHIPS/` | Header-only emulator silicon |

Insert cart from AmouranthOS Start menu (`AppId`), host `tick()` advances emulator core, guest RAM framebuffer updates, and `packToDataBus` publishes emulator state into the telemetry bus.

## Gating: ProgramsCanvasReady and emuAdvancesFrames

Emulator ticks do not run unconditionally. Two gates control CHIPS advancement inside `dispatch_canvas()`:

1. **`Options::Canvas::ProgramsCanvasReady`** — set `true` after `Pipeline::boot_x86_canvas()` promotes the live `x86.comp` pipeline. If frozen after cart insert, check whether hotswap promotion completed (grep `CANVAS` logs).
2. **`FieldAmouranthOs::emuAdvancesFrames(AppId)`** — per-app policy for whether the active AmouranthOS application should advance emulator frames this dispatch.

Before blaming framebuffer stalls, cite **both** gates. A common false diagnosis attributes VGA pump failure to CHIPS when `ProgramsCanvasReady` is still `false` during background pipeline compile.

## One canvas architecture advantage

| Traditional split | AMOURANTHRTX unified path |
|-------------------|---------------------------|
| Separate DOSBox + game engine | Guest in Field Die SSBO |
| Host paint over emulator FB | Truth from die RAM at guest offsets |
| Multiple process IPC | `data_bus[64]` telemetry per dispatch |
| Separate profiler per process | ELLIE `STATUS` + `RTX_PROBE` in one log stream |

Swiping to classic canvases (`CANVAS.comp`) remains available for thermo+RT studies; game-integration work should stay on default `X86Fields` unless explicitly benchmarking classic FCC guards.

## Observability for balancing

Pair iteration runs with structured grep patterns documented on [10-Observability](10-Observability):

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee dev.log
grep -E 'STATUS|GPU load|VRAM|entropy|hostCycles' dev.log
```

Guest CPU load surfaces through `FieldX86Emu::hostCyclesLastFrame()` → bus slot 1 (and slot 30 in Ammo exec paths).

## Mastery tiers

**Beginner** — Run `./linux.sh run`; insert cart from Start menu. Confirm guest framebuffer changes in die RAM. Learn `./linux.sh single` for edit-compile-run cycles.

**Intermediate** — Use `AMOURANTHRTX_RTX_PROBES=1` while tuning emulator gating. Run `./linux.sh qa` after guest path changes. Trace `FieldAmouranthLaunch::queueGui` → `FieldAmouranthExec::execPending` for one GUI app.

**Expert** — Cite `ProgramsCanvasReady` + `emuAdvancesFrames()` together before diagnosing framebuffer stalls. Use `AMOURANTHRTX_NES_FB_SNAP` for framebuffer dumps. Map `CHIPS/` CPU headers for accuracy work under `AMOURANTHRTX_NES_ACCURACY=1`.

---

<p align="center"><img src="images/pages/18-gamedevelopers.png" width="100%" alt="Presenter card — Game Developers" /></p>

**Next:** [Performance](Performance)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.