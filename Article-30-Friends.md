# AMOURANTH FOREVER — Issue 30

**Presenter:** Amouranth · `Navigator/engine/FieldLayer.hpp` · Medical THERMO PINK bus persona—the 64-slot telemetry spine shared by cast motifs and engine subsystems.

---

## Overview

Issue 30 is the Friends cover: Phi, Thermo, and Flow riding the bus together with Rosa's memoriam and the engineering rule **Never -1**. In engine terms, "friends" means every subsystem—AmouranthOS chrome, RTX-DOS shell, CHIPS emulators, analog field fabric, Thermo Accountant—publishes honest state into `data_bus[64]` each frame without inventing parallel simulations or shadow copies that diverge from guest RAM.

`data_bus[64]` is not a physical DMA bus. It is a `uint32_t[64]` array owned by `Options::Canvas::DataBus` on the CPU, copied wholesale into `FieldSocket::data_bus` immediately before `vkCmdDispatch`, and read by `x86.comp` as packed status, analog parameters, and UI flags. Human operators steer through SDL input and window manager chrome; subsystem layers publish into bus slots; dispatch merges analog and thermodynamic overlays on top. The design principle documented in memoriam as *humans at the wheel* keeps intent on the host and execution in the die.

Captain Ellie (`ELLIE.hpp`) provides structured logging discipline; Amouranth (`AMOURANTHRTX.hpp`) owns the Vulkan fabric. Horses, birds, Big Grin, and presenter cast cards on the cover are documentation motifs—they do not denote separate engine binaries. One canvas, one die, one bus.

## Data path (one frame)

```
FieldLayer::pumpAll(guestRam, DataBus)
    → per-layer syncFromGuest + tick + packToDataBus
    → DataBus[0] = pump generation tag
    → DataBus[1] = cycles per frame

dispatch_canvas()
    → memcpy(DataBus → FieldSocket.data_bus)
    → overlay slots 16–23 (analog FCC floats, bitcast)
    → overlay slots 24–28 (ThermoAccountant mirrors)
    → patch slot 42 (AmouranthOS desktop vs console shell flags)
    → vkCmdDispatch(x86.comp)
```

`address_bus[16]` travels in parallel—host `Options::Canvas::AddressBus` mirrored into `FieldSocket::address_bus` for guest address-side telemetry.

## Analog friends: Phi · Thermo · Flow

The analog field fabric created in `RayCanvas::createAnalogFieldFabric()` binds on Vulkan descriptor slots 8–10 during x86 dispatch. Each frame, `dispatch_canvas()` bitcasts analog parameters into bus slots 16–23:

| Slot region | Content |
|-------------|---------|
| `[16–23]` | `TimeScale`, `ThermoAlpha`, `WaveSpeed`, `GateFidelity`, `EntropyFloor`, `InjectStrength`, `PropalacticScale`, `FieldCoupling` |
| `[24–28]` | Thermo mirrors — `entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost`, `freeEnergyIncome`, `steps` |

The Thermo Accountant at binding 2 is written host-side each dispatch; its fields are mirrored into the bus so `x86.comp` can render THERMO_PINK telemetry bands in the Big Grin HUD without a second entropy simulation. Landauer and Bennett inform the accounting model documented on [09-Thermo-Accountant](09-Thermo-Accountant).

## Layer registry (ten friends)

Ten composable layers register through `FieldLayer::FieldLayer` structs in `FieldRtxFieldAbs.hpp`:

| Layer | `findByName` | Driver (.SYS) | Bus base |
|-------|--------------|---------------|----------|
| Ram | `ram` | RTXKERNEL / RTXDRV | `[2–7]` |
| Vga | `vga` | RTXVGA | `[8–11]` |
| Fat | `fat` | AMMOFAT | `[12–15]` |
| Mscdex | `mscdex` | RTXCD | (overlaid by thermo at 24–28) |
| Audio | `audio` | RTXSB | `[57–59]` |
| Io | `io` | RTXHOST | `[62]` |
| Bios | `bios` | RTXAPI | `[60–61]` |

`FieldLayer::pumpAll()` iterates layers against guest RAM each dispatch. Input lands at `[32–41]`; viewport and AmouranthOS chrome at `[42–56]`; drives at `[63]`.

### Slot 42 — AmouranthOS chrome

`FieldAmouranthOs::packDataBus()` cooperates with `dispatch_canvas()` on viewport slot **42**:

| Bit / flag | Meaning |
|------------|---------|
| `4096` (`BUS_AOS_ACTIVE`) | Desktop shell active |
| `1 << 29` (`BUS_AOS_CONSOLE_SHELL`) | Console-style taskbar chrome |

The shader uses these flags to choose taskbar anchoring against `viewport_w` / `viewport_h` in `FieldSocket`.

## Rosa memoriam · Never -1

The Rosa Parks & the Bus dedication encodes an operator invariant: human intent steers; packed telemetry rides shotgun. Bus slots are **telemetry**, not guest RAM aliases. Slot values use unsigned `uint32_t` packing—**Never -1** means do not treat bus words as signed guest pointers or expect negative sentinel semantics to survive the host→GPU copy.

When a status label confuses you, find the slot in `FieldLayer::BusMap` and `FieldRtxFieldAbs.hpp`—do not invent slot numbers from cover art OCR.

## Operator commands

```bash
./linux.sh run                              # full stack: die + bus + AmouranthOS
FIELD_DEBUG=1 ./linux.sh run                # bus-driven HUD bands in x86.comp
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=5 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | rg 'DISPATCH|data_bus|THERMO'
```

Cross-check WM publishes: after a Start-menu click, `FieldAmouranthOs::packDataBus()` should update slot 42 on the **next** dispatch.

Full bus reference: [05-Data-Bus](05-Data-Bus) · analog fabric: [03-Field-Fabric](03-Field-Fabric).

## Mastery tiers

**Beginner** — Treat the bus as telemetry, not guest RAM. Read slot **1** (`CyclesPerFrame`) alongside cycle logs. Confirm AmouranthOS chrome bits appear in slot 42 after UI interaction.

**Intermediate** — Trace one Start-menu click: SDL → `FieldAmouranthOs::onMouseDown` → `packDataBus` → next `FieldSocket` → shader taskbar branch. Correlate thermo mirrors in slots 24–28 with `THERMO` log lines.

**Expert** — Extend a layer by registering in `FieldLayer` and bumping `FIELD_LAYOUT_VERSION` if struct layouts change. Map `emuAdvancesFrames()` gating in `dispatch_canvas()` to CHIPS emulator tick eligibility. Never write `-1` into bus slots expecting shader signed interpretation.

---

<p align="center"><img src="images/pages/16-article-30-friends.png" width="100%" alt="Presenter card — Issue 30 Friends" /></p>

**Next:** [Home](Home) · [Legends](Legends)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.