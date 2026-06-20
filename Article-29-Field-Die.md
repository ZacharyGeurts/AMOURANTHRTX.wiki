# The Field Die — Issue 29

**Presenter:** Amouranth · `Navigator/engine/FieldPlatform.hpp` · Military Big Grin persona for the 64 MiB guest arena rendered inside Vulkan compute.

---

## Overview

Issue 29 is the die—the central memory and execution model that makes `C:\>` appear inside Vulkan. The Field Die is a single GPU storage buffer (`FieldX86Die`) holding x86 register file state, 64 MiB of linear guest RAM, page tables, interrupt tables, and extended fabric tiles. It is updated every frame by `x86.comp` and by host-side pumps in `Pipeline::dispatch_canvas()`. It is **not** a separate OS process, container, or DOSBox instance. Host C++ maps the same buffer as the compute shader; coherence is achieved through dispatch ordering and explicit guest pointer math via `FieldDos::guestRam()`.

The Big Grin HUD rendered in `x86.comp` is a telemetry and control console—a 172×48 character grid at 16:9 that reads die state and `FieldSocket` push constants. When the console answers with a live `C:\>` prompt, that is guest RAM at the correct offsets plus VGA text at `0xB8000`, not a host-side terminal emulator painting over the framebuffer independently.

Product operators reach the die through `./linux.sh run`, which boots canvas index 0 (`x86.comp`) after building shaders and staging RTX-DOS media. The magazine cover frames Military Big Grin imagery; the byte-level contract is in `FieldPlatform.hpp` and the GLSL struct in `x86.comp`.

## Memory map

`Navigator/engine/FieldPlatform.hpp` defines the host–shader contract:

| Region | Constant / offset | Size / role |
|--------|-------------------|-------------|
| Guest linear RAM | `GUEST_RAM_BYTES` | **64 MiB** (`0x04000000`) — primary fast RAM |
| OS-reported RAM | `REPORTED_RAM_BYTES` | **4 GiB** visible to BIOS/E820 inside guest |
| C: hot mirror | `HD_MIRROR_BYTE` **0x01000000** | Up to 32 MiB fast window; full image from `rtx_dos_hd.img` |
| XMS pool | `XMS_POOL_BYTE` **0x03000000** | 8 MiB fast extended memory in die |
| GPU data staging | `GPU_DATA_BYTE` **0x03800000** | AAFL staging below 64 MiB cap |
| VGA palette RAM | `VGA_PAL_RAM_BYTE` **0x00098000** | Palette region for guest VGA path |
| VGA text | `0xB8000` | Standard color text mode buffer |

SSBO layout in `Pipeline.hpp`:

- `DIE_HEADER_UINTS` = **39** — register/control header matching `x86.comp` `die` struct prefix
- `DIE_RAM_UINTS` = `GUEST_RAM_BYTES / 4`
- `DIE_TAIL_UINTS` — GDT, IDT, paging, TLB, `ZMM1024` fabric tiles, cycle counters
- `FIELD_X86_DIE_CYCLE_OFFSET` — host write location for cycle accounting at buffer tail

The GLSL side declares the identical struct: general-purpose registers, segment selectors, control registers, `RAM[0x800000/4]`, page tables, `ZMM1024[32][32]`, and `cycle_count` / `irq_vector` / `video_mode`.

## FieldSocket every dispatch

Every x86 dispatch receives `FieldSocket` push constants copied from host state immediately before `vkCmdDispatch`:

| Field | Source | Role |
|-------|--------|------|
| `sealed_time` | `TotalTime` | Session monotonic scalar |
| `control` | `Options::Canvas::ControlFlags` | `ControlRtxDos`, `ControlAmmoExec`, `ControlHostCpu`, etc. |
| `data_bus[64]` | `Options::Canvas::DataBus` | Per-frame telemetry spine |
| `address_bus[16]` | `Options::Canvas::AddressBus` | Guest address-side telemetry |
| Mouse / viewport | SDL input + WM chrome | Pointer coords, viewport dimensions |

Host flags in `OptionsMenu.hpp` include:

| Flag | Value | Meaning |
|------|-------|---------|
| `ControlRtxDos` | 64 | RTX-DOS guest path active |
| `ControlAmmoExec` | 1024 | Ammo program executor owns CPU cycles |
| Default `CyclesPerFrame` | 131072 | Written to `data_bus[1]` each dispatch |

**F10** (options) can request `DieResetRequested`—triggers re-seed path in dispatch. `FIELD_DEBUG=1` (maps to `AMOURANTHRTX_FIELD_DEBUG` paths) enables extended die HUD bands in shader and host.

## Guest boot and C: drive

RTX-DOS media installs with `./linux.sh dos`, populating `assets/dos/rtx_dos_hd.img`. `FieldDos::bootGuest()` maps HD content into guest RAM and sets boot vectors (`BOOT_VECTOR` **0x7C00**, signature **0xAA55**).

`dispatch_canvas()` runs staged boot when `Options::Canvas::BootRtxDos` is set:

| Stage | Action |
|-------|--------|
| 0 | `FieldDos::bootGuest()` — seed guest RAM from HD image; set `ControlRtxDos` |
| 1 | Chrome seed — `FieldAmouranthOs::seedChromeRam()`, HUD clear, audio init, FAT mount |
| ≥2 | Steady-state — per-frame cycles, `FieldLayer::pumpAll()`, shell ticks |

If HD images are missing, logs emit: *run `./linux.sh dos`*—the die still constructs but guest shell content will be empty.

## Execution model

Two cooperating CPUs touch the die:

1. **GPU compute** — `x86.comp` interprets guest instructions, updates VGA, renders Big Grin telemetry, samples Phi/Thermo/Flow bindings 8–10, and reads `ThermoAccountant` at binding 2.
2. **Host assist** — `FieldX86Emu.hpp` / `FieldCpuHost.hpp` pump when `ControlHostCpu` is set; CHIPS emulators and Ammo exec paths gate on `ProgramsCanvasReady` after `./linux.sh run` brings the full `x86` pipeline live.

`MAX_CYCLES_PER_FRAME` in shader caps per-dispatch instruction budget (**8192** in `x86.comp`); host `CyclesPerFrame` provides the requested guest cycle target via the data bus.

## Operator commands

```bash
./linux.sh dos          # install RTX-DOS images if missing
./linux.sh run          # launch with default x86 canvas
FIELD_DEBUG=1 ./linux.sh run   # extended die HUD telemetry bands
```

Headless die verification without window:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX 2>&1 | rg 'bootGuest|DISPATCH|data_bus'
```

Full slot maps, layer registry, and bus overlay semantics: [04-Field-Die](04-Field-Die) · [05-Data-Bus](05-Data-Bus).

## Mastery tiers

**Beginner** — Run `./linux.sh run` after `./linux.sh dos`. Confirm `C:\>` or AmouranthOS desktop appears. Understand the die is one SSBO, not a second process.

**Intermediate** — Read `x86.comp` die struct alongside `FieldPlatform.hpp` offsets. Trace `FieldSocket` packing in `dispatch_canvas()`. Use `FIELD_DEBUG=1` to correlate HUD bands with bus slots.

**Expert** — Map `FieldLayer::pumpAll()` IOCTL layers to guest drivers in `FieldRtxDrivers.hpp`. Correlate `MAX_CYCLES_PER_FRAME` shader cap with host `CyclesPerFrame` in slot 1. Diagnose framebuffer stalls by checking both `ProgramsCanvasReady` and `FieldAmouranthOs::emuAdvancesFrames()` before blaming VGA pump timing.

---

<p align="center"><img src="images/pages/15-article-29-field-die.png" width="100%" alt="Presenter card — Issue 29 Field Die" /></p>

**Next:** [Home](Home) · [Legends](Legends)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.