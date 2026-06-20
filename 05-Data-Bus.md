# Data Bus — Issues 43–45

**Presenter:** Captain Ellie · `ELLIE.hpp` · telemetry discipline for the 64-slot host–GPU spine.

---

## Overview

`data_bus[64]` is the per-frame telemetry contract between host subsystems and the Field Die compute shader. It is **not** a physical DMA bus or PCI fabric—it is a `uint32_t[64]` array owned by `Options::Canvas::DataBus` on the CPU, copied wholesale into `FieldSocket::data_bus` immediately before `vkCmdDispatch`, and read by `x86.comp` (and related canvases) as packed status, analog parameters, and UI flags.

Human operators steer through SDL input, window manager chrome, and RTX shell widgets; subsystem layers publish state into bus slots; dispatch merges analog and thermodynamic overlays on top. The design principle—documented in memoriam as *humans at the wheel*—keeps intent on the host and execution in the die, with grep-friendly slot names in `FieldLayer.hpp` and `FieldRtxFieldAbs.hpp`.

## Data path (one frame)

```
FieldLayer::pumpAll(guestRam, DataBus)
    → per-layer syncFromGuest + tick + packToDataBus
    → DataBus[0] = pump generation tag
    → DataBus[1] = cycles per frame (dispatch_canvas)

dispatch_canvas()
    → memcpy(DataBus → FieldSocket.data_bus)
    → overlay slots 16–23 (analog FCC floats, bitcast)
    → overlay slots 24–28 (ThermoAccountant mirrors)
    → patch slot 42 (AmouranthOS desktop vs console shell flags)
    → vkCmdDispatch(x86.comp)
```

`address_bus[16]` travels in parallel—host `Options::Canvas::AddressBus` mirrored into `FieldSocket::address_bus` for guest address-side telemetry (see `FieldLayer` IO packing).

## Slot map (authoritative bases)

`FieldLayer::BusMap` in `Navigator/engine/FieldLayer.hpp` defines layer regions. `FieldRtxFieldAbs.hpp` documents stable constants for tools and DevKit headers. **Do not invent slot numbers**—grep these files when extending layers.

| Slots | Base constant | Owner / content |
|-------|---------------|-----------------|
| `[0]` | `REGISTRY_TAG` | Layer pump generation counter (`++pumpGeneration`) |
| `[1]` | — | `CyclesPerFrame` (default **131072**); written in `dispatch_canvas` |
| `[2–7]` | `RAM_BASE` | HD ready, mirror bytes, boot vector, floppy size, guest RAM size, mirror offset |
| `[8–11]` | `VGA_BASE` | Video mode, DAC, cursor, BDA-derived flags |
| `[12–15]` | `FAT_BASE` | AMMOFAT geometry and cluster hints |
| `[16–23]` | — | **Analog field FCC** — overwritten each dispatch: `TimeScale`, `ThermoAlpha`, `WaveSpeed`, `GateFidelity`, `EntropyFloor`, `InjectStrength`, `PropalacticScale`, `FieldCoupling` |
| `[24–28]` | — | **Thermo mirrors** — `entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost`, `freeEnergyIncome`, `steps` (overwrites MSCDEX base when accountant runs) |
| `[32–41]` | `INPUT_BASE` | Keyboard status (`KEY_BUS_SLOT` / `KEY_STAT_SLOT` in shader), mouse, joystick |
| `[42–56]` | `VIEW_BASE` | Viewport rects, font scale, DOS panel flags; **also** AmouranthOS chrome bits |
| `[57–59]` | `AUDIO_BASE` | Audio rack status |
| `[60–61]` | `BIOS_BASE` | Shell active, boot settled flags |
| `[62]` | `IO_BASE` | Port hub / joystick aggregate |
| `[63]` | `DRIVES_BASE` | Drive ready mask, current drive letter |

### Slot 42 — AmouranthOS chrome

`FieldAmouranthOs::packDataBus()` and `dispatch_canvas()` cooperate on viewport slot **42**:

| Bit / flag | Meaning |
|------------|---------|
| `4096` (`BUS_AOS_ACTIVE`) | Desktop shell active |
| `1 << 29` (`BUS_AOS_CONSOLE_SHELL`) | Console-style taskbar chrome |
| Additional bits | Start menu, file menu, info panel, exit confirm, folder view (see `FieldAmouranthOs.hpp`) |

The shader uses these flags to choose taskbar anchoring against `viewport_w` / `viewport_h` in `FieldSocket`.

## Layer registry

Ten composable layers (`LAYER_RAM` … `LAYER_BIOS` in `FieldRtxFieldAbs.hpp`) register through `FieldLayer::FieldLayer` structs:

| Layer | `findByName` | Driver (.SYS) |
|-------|--------------|---------------|
| Ram | `ram` | RTXKERNEL / RTXDRV |
| Vga | `vga` | RTXVGA |
| Fat | `fat` | AMMOFAT |
| Mscdex | `mscdex` | RTXCD |
| Audio | `audio` | RTXSB |
| Io | `io` | RTXHOST |
| Bios | `bios` | RTXAPI |

`FieldLayer::pumpAll()` iterates layers against guest RAM each dispatch; `packAllLayers()` fills bus slots before analog/thermo overlays.

## Layout version gate

`FIELD_LAYOUT_VERSION` (**5**) in `Pipeline.hpp` must match shader struct layouts. Changing bus semantics without bumping layout version risks silent descriptor or push-constant misalignment between host and `x86.comp`.

## Debugging practice

```bash
# Field HUD shows bus-driven telemetry bands in x86.comp
FIELD_DEBUG=1 ./linux.sh run

# Grep dispatch packing
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=5 ./build/bin/Linux/AMOURANTHRTX 2>&1 | rg 'DISPATCH|data_bus|THERMO'
```

Use `FieldLayer::findByName("vga")` (and siblings) in host debugging CLIs. Cross-check WM publishes via `FieldAmouranthOs::packDataBus()` after mouse handling—chrome changes should appear in slot 42 on the **next** dispatch.

## Mastery tiers

**Beginner** — Treat the bus as **telemetry**, not guest RAM. When a status label confuses you, find the slot in [Glossary](12-Glossary) and `BusMap`—do not expect PCI DMA semantics.

**Intermediate** — Trace one Start-menu click: SDL → `FieldAmouranthOs::onMouseDown` → `packDataBus` → next `FieldSocket` → shader taskbar branch. Read slot **1** alongside guest cycle logs to correlate host request vs shader `MAX_CYCLES_PER_FRAME` cap.

**Expert** — Reconcile `BusMap::MSCDEX_BASE` (24) with thermo mirror writes at 24–28 in `dispatch_canvas()`—understand overlay order when adding layers. Extend `FieldRtxFieldAbs.hpp` when documenting new stable slots for AMMOCC/ASM tooling.

*In memoriam: **Rosa Parks & the Bus** — human intent at the wheel; packed words ride shotgun.*

---

<p align="center"><img src="images/pages/07-05-data-bus.png" width="100%" alt="Presenter card — Data Bus" /></p>

**Next:** [06-AmmoOS](06-AmmoOS)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.