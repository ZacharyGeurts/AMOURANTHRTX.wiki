# Emulators (CHIPS) — Issues 49–51

**Presenter:** Pokimane · Military retro gamer — header-only silicon under `Navigator/engine/CHIPS/`.

---

## Overview

CHIPS is AMOURANTHRTX's emulator silicon library: dozens of CPU, PPU, APU, and mapper headers compiled directly into the engine translation unit. There are no external emulator DLLs, no forked libretro cores, and no hidden host-side framebuffer blits. When a NES cart runs inside AmouranthOS, the 6502, 2C02 PPU, 2A03 APU, and mapper logic execute in C++ on the host dispatch path, writing guest VGA RAM inside `FieldX86Die` that `x86.comp` composites on the next GPU dispatch.

Systems integrate through per-platform facades (`FieldAmmoNes.hpp`, `FieldAmmoGenesis.hpp`, `FieldAmmoSms.hpp`, `FieldAmmoA2600.hpp`, `FieldAmmoSnes.hpp`) and surface to the Start menu via `FieldAmouranthOs::AppId`. The aggregator header `Navigator/engine/CHIPS/FieldChips.hpp` documents the tree: **Common/** for shared Golden Era CPUs and audio chips, plus platform folders for NES, Atari 2600, SMS, Genesis, SNES, and scaffold targets (Apple II, C64, Spectrum, MSX, Game Boy).

Operators launch emulators from `./linux.sh run` → Start menu → system icon. Accuracy and QA paths are environment-driven, not separate binaries.

## Architecture: silicon vs. product layer

```
Start menu (AppId::Nes)
  → FieldAmouranthLaunch queues panel
  → FieldAmmoNes::tick(gr, keys) each eligible frame
  → CHIPS/Nes/* + Common/FieldChips6502.hpp advance state
  → Guest framebuffer → FieldX86Die RAM (VGA layer)
  → FieldLayer::pumpAll() + packToDataBus()
  → x86.comp composites guest + chrome
```

The **silicon layer** (`CHIPS/`) holds cycle-accurate or pragmatic chip implementations. The **product layer** (`AmmoNES/`, `AmmoGenesis/`, etc.) wires ROM load, menus, audio mix, thermo governor, save states, and AmouranthOS window chrome. `FieldAmmoEmuCommon.hpp` shares pad bindings, file dialogs, and snapshot hooks across systems.

## CHIPS directory map

| Directory | Silicon | Product integration |
|-----------|---------|---------------------|
| `CHIPS/Common/` | 6502, Z80, 68000, SN76489, YM2612, SID, … | Included by all active systems |
| `CHIPS/Nes/` | 2A03, 2C02, mappers (`FieldNesChip6502.hpp`, …) | `AmmoNES/FieldNesCore.hpp` |
| `CHIPS/Atari2600/` | 6507, TIA, RIOT 6532 | `AmmoA2600/FieldA2600Core.hpp` |
| `CHIPS/Sms/` | Z80, VDP, SN76489 | `AmmoSms/FieldSmsCore.hpp` |
| `CHIPS/Genesis/` | 68000, Z80, YM2612, VDP | `AmmoGenesis/FieldGenesisCore.hpp` |
| `CHIPS/Snes/` | SNES scaffold silicon | `AmmoSnes/FieldSnesCore.hpp` |
| `CHIPS/Apple2/`, `C64/`, … | Scaffold headers | Future facades |

`FieldChips.hpp` is the single include point for documentation and dependency ordering; product code typically includes the specific `Ammo*/Field*Core.hpp` directly.

## Frame gating

Emulator cores do not run unconditionally. Two host gates must pass:

1. **`ProgramsCanvasReady`** — Set by `Pipeline::mark_programs_canvas_ready()` when the x86 compute pipeline is live and `is_runtime_x86_canvas()` is true. Until hotswap promotes `x86.comp`, program panels may open but silicon ticks are withheld.

2. **`FieldAmouranthOs::emuAdvancesFrames(AppId)`** — Requires focused visible panel, matching `focusedApp`, closed Start/Files menus, active guest input pump, and no `FieldEmuFileDialog`. Prevents advancing CPU while UI chrome owns the event loop.

Inside `Pipeline::dispatch_canvas()`, `ControlAmmoExec` (1024) on `Options::Canvas::ControlFlags` marks when guest execution—not shell idle—owns the frame budget.

## NES path (reference integration)

`FieldAmmoNes.hpp` is the deepest integration today:

- **Config** — `FieldAmmoNesConfig::Options` mirrors FCEUX-style flags: region, sprite limits, audio style, thermo governor, pad bindings.
- **ROM quality** — `FieldNesRomQuality.hpp` scores dumps before insert.
- **Core** — `AmmoNES/FieldNesCore.hpp` includes `CHIPS/Nes/FieldNes.hpp` and drives `tick()` against guest RAM.
- **Audio** — SDL3_mixer path with per-channel volumes; shader audio command drain remains available for die-integrated sound.
- **Window** — `FieldWmNesMenu.hpp` for in-panel menus; journal snapshots via `FieldAosAppJournal`.

Stricter timing: `AMOURANTHRTX_NES_ACCURACY=1` selects the accuracy-oriented path documented in `CHIPS/Nes/FieldNesAccuracy.hpp`.

Framebuffer debug: `AMOURANTHRTX_NES_FB_SNAP` dumps guest FB for diffing against reference emulators.

## Data bus and layers

Emulator state reaches the GPU through the same `FieldLayer` pump as DOS drivers:

| Mechanism | Location |
|-----------|----------|
| `packToDataBus` | Per-layer function pointers in `FieldLayer.hpp` |
| VGA base | `BusMap::VGA_BASE` offset into `data_bus` |
| RAM mirror | `BusMap::RAM_BASE` for die SSBO coherence |
| Input | `BusMap::INPUT_BASE` for pad keys routed from SDL |

Truth is always guest RAM inside binding **1** (`FieldX86Die` SSBO), not a host SDL texture.

## Operator commands

```bash
./linux.sh run                              # insert cart from Start menu
AMOURANTHRTX_NES_ACCURACY=1 ./linux.sh run  # stricter NES timing path
./linux.sh qa                               # DOS + AmouranthOS + emulator QA harness
```

QA sources: `scripts/qa_nes_cpu_test.cpp`, `scripts/qa_snes_test.cpp`, `scripts/qa_amouranthos_test.cpp` (sets `ProgramsCanvasReady` explicitly in test harnesses).

## Supported AmouranthOS AppId targets

| AppId | Core header | CHIPS tree |
|-------|-------------|------------|
| `Nes` / `NesSetup` | `FieldAmmoNes.hpp` | `CHIPS/Nes/` |
| `A2600` / `A2600Setup` | `FieldAmmoA2600.hpp` | `CHIPS/Atari2600/` |
| `Sms` / `SmsSetup` | `FieldAmmoSms.hpp` | `CHIPS/Sms/` |
| `Genesis` / `GenesisSetup` | `FieldAmmoGenesis.hpp` | `CHIPS/Genesis/` |
| `Snes` / `SnesSetup` | `FieldAmmoSnes.hpp` | `CHIPS/Snes/` |

`workloadHeavy(AppId)` in `FieldAmouranthOs.hpp` marks these apps for adaptive render scaling and thermo governor attention.

## Mastery tiers

**Beginner** — `./linux.sh run`, Start → NES, insert a ROM, confirm guest framebuffer updates in the panel. If frozen at boot logo, wait for `ProgramsCanvasReady` (x86 hotswap) and ensure Start menu is closed so `emuAdvancesFrames` returns true.

**Intermediate** — Compare five systems' `tick()` signatures and shared `FieldAmmoEmuCommon` pad routing. Run `./linux.sh qa` and read which CHIPS tests pass. Enable `AMOURANTHRTX_NES_ACCURACY=1` only when diagnosing timing-sensitive ROMs.

**Expert** — Cite exact `CHIPS/Nes/FieldNesChip6502.hpp` (and siblings) for CPU opcode behavior; trace mapper selection in `AmmoNES/FieldNesMappers.hpp`. Correlate `FieldLayer::pumpAll()` VGA pack with PPU write patterns. Use `NES_FB_SNAP` for pixel-level regression against hardware capture. Scaffold folders (`Apple2/`, `C64/`) are headers only—do not expect Start menu entries until facades land.

---

<p align="center"><img src="images/pages/09-07-emulators-chips.png" width="100%" alt="CHIPS emulators" /></p>

**Next:** [08-Canvas-Shaders](08-Canvas-Shaders)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.