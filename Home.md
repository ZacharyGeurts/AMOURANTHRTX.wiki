# AMOURANTHRTX — BIG GRIN Field Guide

**Presenter card:** Amouranth · `AMOURANTHRTX.hpp` · engine host · Issue 28 ranch brand
**Documentation:** twenty-two pages, one presenter cover each · [Cast Cards](md/meta/CAST_CARDS.md)

---

## Overview

AMOURANTHRTX is a hybrid Vulkan 1.4 field computer: a C++23 host process drives SDL3, owns the swapchain, and dispatches compute (and optional hardware ray tracing) shaders that simulate an x86 guest environment inside a single GPU storage buffer—the Field Die. The product name on the desktop shell is RTX-DOS 7.0 with AmouranthOS chrome; the default runtime canvas is `Navigator/shaders/compute/x86.comp`, not a detached demo executable. This wiki is the operator’s manual for that stack: how to build it, how each frame is scheduled, and where state lives in headers you can grep.

The repository is dual-licensed (GPL v3+ non-commercial, or commercial terms). The engine entry point is `navigator_main()` in `Navigator/Navigator.hpp`, invoked from `Navigator/main.cpp`. Session timing, categorized logging, and crash diagnostics are centralized in `Navigator/engine/ELLIE.hpp`—the debugger persona on presenter cards. Vulkan device selection, extension enablement, memory budgeting, and the global `rtx()` fabric are defined in `Navigator/engine/AMOURANTHRTX.hpp`—the engine-host persona. Every interactive frame ultimately passes through `RayCanvas::maybeUpdateCanvas()` and `Pipeline::dispatch_canvas()`.

This Home page is the credits hub and canonical map. Technical prose on child pages is written for engineers who will read source, not cover art. Presenter illustrations are homage cards at the foot of each article; markdown and headers remain authoritative.

## What the binary ships

On a default Linux debug build (`./linux.sh run`), the following subsystems are active together:

| Subsystem | Implementation | Notes |
|-----------|----------------|-------|
| Field Die | `FieldX86Die` SSBO, `x86.comp` | 64 MiB guest linear map, VGA text at `0xB8000`, C: mirror at `0x01000000` |
| Launch | `./linux.sh run` | Builds shaders + binary, auto-runs `./linux.sh dos` if images missing, opens Field Die (`x86.comp`) |
| RTX-DOS guest | `dos/FieldDos.hpp`, `assets/dos/rtx_dos_hd.img` | Installed via `./linux.sh dos` when images are missing |
| AmouranthOS | `AmmoOS/core/FieldAmouranthOs.hpp` | Taskbar, Start menu, texture bindings 11–14 |
| Telemetry bus | `data_bus[64]` in `OptionsMenu.hpp` | Packed each dispatch into `FieldSocket` push constants |
| Thermo accountant | `ThermoAccountant`, Vulkan binding 2 | Host-written entropy and boundary metrics per frame |
| Analog fabric | Phi / Thermo / Flow images, bindings 8–10 | Created in `RayCanvas::createAnalogFieldFabric()` |
| Classic canvases | `CANVAS.comp`, swipe list in Options | Optional; Field Die remains default index 0 |

Build orchestration is `./linux.sh` at the repository root: icon atlas generation, shader sync, SPIR-V compile, CMake configure, and optional pipeline cache restore. Binary output: `build/bin/Linux/AMOURANTHRTX`.

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX && ./linux.sh run
```

## Reading order

The sidebar groups pages by operator concern:

1. **Operate** — clone, build, glossary, Grok read order  
2. **Architecture** — frame spine, Field Die, data bus, shaders  
3. **Subsystems** — AmouranthOS, CHIPS emulators, fabric, thermo, observability, performance  
4. **Articles** — Issues 28–30 magazine arc, licensing, legends index  

Start at [Getting Started](01-Getting-Started) if you have not built the tree. Use [Working with Grok](WorkingWithGrok) for a header walk order before diving into `Pipeline.hpp`.

## Credits

**Zachary Robert Geurts** MCSE+I — architect, BIG GRIN, Gladstone Michigan.

| Resource | Link |
|----------|------|
| Engine | [github.com/ZacharyGeurts/AMOURANTHRTX](https://github.com/ZacharyGeurts/AMOURANTHRTX) |
| Covers / magazine lineage | [NextGeneration](https://github.com/ZacharyGeurts/NextGeneration) |
| Content rating | [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md) |

Presenter cover art is stylized homage—not commissioned likenesses. Do not OCR speech bubbles for API facts.

## In memoriam

| Dedication | For |
|------------|-----|
| **The Tide Temple** | Every `./linux.sh` banner, every clean thermo run |
| **Big Grin** | Guest RAM — the moment `C:\>` answers inside Vulkan |
| **Rosa Parks & the Bus** | Human at the wheel; logic rides shotgun; Never -1 |
| **The Golden Era** | MS-DOS, QBASIC, COMMAND.COM, the 486 that lived to see Vulkan |
| **Captain Ellie** | `ELLIE.hpp` at 3 AM — structured logs and grep discipline |
| **The Numbers** | Landauer · Bennett · entropy recorded in the log |

Full lineage: [Legends](Legends) · [Memoriums](Memoriums)

## Cast personas (code ↔ presenter)

| Header | Presenter | Role in documentation |
|--------|-----------|------------------------|
| `AMOURANTHRTX.hpp` | Amouranth | Vulkan host, device fabric, engine extensions |
| `ELLIE.hpp` | Captain Ellie | `TotalTime`, `LOG_*_CAT`, THERMO_PINK diagnostics |

Additional presenter cards (Emiru, Maya, Valkyrae, and others) introduce individual topics on the whiteboard covers—see [CAST_CARDS.md](md/meta/CAST_CARDS.md).

## Twenty-two pages

| # | Page | Topic |
|---|------|-------|
| **1** | [Home](Home) | credits hub |
| **2** | [Getting Started](01-Getting-Started) | 31–33 |
| **3** | [Glossary](12-Glossary) | 34–36 |
| **4** | [Build & Run](11-Build-And-Run) | 64–66 |
| **5** | [Architecture](02-Architecture) | 37–39 |
| **6** | [Field Die](04-Field-Die) | 40–42 |
| **7** | [Data Bus](05-Data-Bus) | 43–45 |
| **8** | [AmmoOS](06-AmmoOS) | 46–48 |
| **9** | [Emulators (CHIPS)](07-Emulators-CHIPS) | 49–51 |
| **10** | [Canvas Shaders](08-Canvas-Shaders) | 52–54 |
| **11** | [Field Fabric](03-Field-Fabric) | 55–57 |
| **12** | [Thermo Accountant](09-Thermo-Accountant) | 58–60 |
| **13** | [Observability](10-Observability) | 61–63 |
| **14** | [AMOURANTHRTX](Article-28-AMOURANTHRTX) | Issue 28 |
| **15** | [The Field Die](Article-29-Field-Die) | Issue 29 |
| **16** | [AMOURANTH FOREVER](Article-30-Friends) | Issue 30 |
| **17** | [Commercial Licensing](Commercial) | 73–75 |
| **18** | [Game Developers](GameDevelopers) | 67–69 |
| **19** | [Performance](Performance) | 70–72 |
| **20** | [Working with Grok](WorkingWithGrok) | read order |
| **21** | [Legends](Legends) | 28–75 index |
| **22** | [Memoriums & Credits](Memoriums) | credits |

---

<p align="center"><img src="images/pages/01-home.png" width="100%" alt="Amouranth ranch brand — Issue 28 Field Guide — Hostess 7 · EVERYTHING RTX" /></p>

**Next:** [01-Getting-Started](01-Getting-Started)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.