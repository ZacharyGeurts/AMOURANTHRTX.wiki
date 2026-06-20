```markdown
# Field Die — Issues 40–42

**Presenter:** Amouranth · `AMOURANTHRTX.hpp` · engine host persona for the 64 MiB guest arena inside Vulkan.

---

## Overview

The **Field Die** is the central memory and execution model of AMOURANTHRTX: a single GPU storage buffer (`FieldX86Die`) that holds x86 register file state, 64 MiB of linear guest RAM, page tables, interrupt tables, and extended fabric tiles—updated every frame by `x86.comp` and by host-side pumps in `dispatch_canvas()`. It is **not** a separate OS process, container, or DOSBox instance. The host C++ code maps the same buffer as the compute shader; coherence is achieved through dispatch ordering and explicit guest pointer math via `FieldDos::guestRam()`.

Product behavior operators care about—`C:\>`, QBASIC, EDIT, AmouranthOS desktop chrome—materializes as bytes in this buffer plus VGA text at **0xB8000**. The Big Grin HUD in `x86.comp` is a telemetry and control console rendered from die state and `FieldSocket` push constants, not a second simulation.

## Memory map (host constants)

`Navigator/engine/FieldPlatform.hpp` defines the byte-level contract the host and shader share:

| Region              | Constant / offset          | Size / role                          |
|---------------------|----------------------------|--------------------------------------|
| Guest linear RAM    | `GUEST_RAM_BYTES`          | **64 MiB** (`0x04000000`) — primary fast RAM |
| OS-reported RAM     | `REPORTED_RAM_BYTES`       | **4 GiB** visible to BIOS/E820 inside guest |
| C: hot mirror       | `HD_MIRROR_BYTE` **0x01000000** | Up to 32 MiB fast window; full image from `rtx_dos_hd.img` |
| XMS pool            | `XMS_POOL_BYTE` **0x03000000** | 8 MiB fast extended memory in die     |
| GPU data staging    | `GPU_DATA_BYTE` **0x03800000** | AAFL staging below 64 MiB cap        |
| VGA palette RAM     | `VGA_PAL_RAM_BYTE` **0x00098000** | Palette region for guest VGA path    |
| Spill tier          | `SPILL_RAM_BASE`           | Linear spill above die when RAID tiers flush |

**SSBO layout in `Pipeline.hpp`**:
- `DIE_HEADER_UINTS` = **39** — register/control header matching `x86.comp` `die` struct prefix
- `DIE_RAM_UINTS` = `GUEST_RAM_BYTES / 4`
- `DIE_TAIL_UINTS` — GDT, IDT, paging, TLB, `ZMM1024` fabric tiles, cycle counters
- `FIELD_X86_DIE_CYCLE_OFFSET` — host write location for cycle accounting at buffer tail

The GLSL side (`Navigator/shaders/compute/x86.comp`) declares the identical struct: general-purpose registers, segment selectors, control registers, `RAM[0x800000/4]`, page tables, `ZMM1024[32][32]`, and `cycle_count` / `irq_vector` / `video_mode`.

## Guest boot and C: drive

RTX-DOS media is installed with `./linux.sh dos`, which populates `assets/dos/rtx_dos_hd.img` (and related images). `FieldDos::bootGuest()` maps HD content into guest RAM and sets boot vectors (`BOOT_VECTOR` **0x7C00**, signature **0xAA55**).

`dispatch_canvas()` runs a staged boot when `Options::Canvas::BootRtxDos` is set:

| Stage | Action |
|-------|--------|
| 0     | `FieldDos::bootGuest()` — seed guest RAM from HD image; set `ControlRtxDos` |
| 1     | Chrome seed — `FieldAmouranthOs::seedChromeRam()`, HUD clear, audio init, FAT mount |
| ≥2    | Steady-state — per-frame cycles, `FieldLayer::pumpAll()`, shell ticks |

If HD images are missing, logs emit: *run `./linux.sh dos`* — the die still constructs but guest shell content will be empty.

## FieldSocket and control flags

Every x86 dispatch receives `FieldSocket` push constants (time, control bitmask, `data_bus[64]`, mouse, viewport). Host flags in `OptionsMenu.hpp` include:

| Flag                | Value  | Meaning                              |
|---------------------|--------|--------------------------------------|
| `ControlRtxDos`     | 64     | RTX-DOS guest path active            |
| `ControlAmmoExec`   | 1024   | Ammo program executor owns CPU cycles |
| `ControlHostCpu`    | (paired) | Host CPU assist for active Ammo exec |
| Default `CyclesPerFrame` | 131072 | Written to `data_bus[1]` each dispatch |

**F10** (options) can request `DieResetRequested` — triggers re-seed path in dispatch. `AMOURANTHRTX_FIELD_DEBUG=1` enables extended die HUD paths in shader and host.

## Execution model

Two cooperating CPUs touch the die:

1. **GPU compute** — `x86.comp` dispatch interprets guest instructions, updates VGA, renders Big Grin telemetry grid (172×48 character cells at 16:9), samples Phi/Thermo/Flow bindings 8–10, and reads `ThermoAccountant` at binding 2.
2. **Host assist** — `FieldX86Emu.hpp` / `FieldCpuHost.hpp` pump when `ControlHostCpu` is set; CHIPS emulators and Ammo exec paths gate on `ProgramsCanvasReady` after `./linux.sh run` brings the full `x86` pipeline live.

`MAX_CYCLES_PER_FRAME` in shader caps per-dispatch instruction budget (**8192** in `x86.comp`); host `CyclesPerFrame` provides the requested guest cycle target via the data bus.

## Operator commands

```bash
./linux.sh dos          # install RTX-DOS images if missing
./linux.sh run          # launch with default x86 canvas
FIELD_DEBUG=1 ./linux.sh run   # field die HUD (maps to AMOURANTHRTX_FIELD_DEBUG paths)
```

Headless die verification without window:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ./build/bin/Linux/AMOURANTHRTX
```

Grep `CANVAS` for boot stage promotion and `THERMO` for accountant population—evidence the die dispatched even when no pixels are presented.

## Source index

| Concern          | Path |
|------------------|------|
| Byte map         | `Navigator/engine/FieldPlatform.hpp` |
| SSBO mapping     | `Pipeline.hpp` — `fieldX86DieMapped`, `ensure_x86_field_resources()` |
| GPU console      | `Navigator/shaders/compute/x86.comp` |
| Guest DOS        | `dos/FieldDos.hpp`, `dos/FieldRtxBoot.hpp` |
| Host CPU bridge  | `FieldX86Emu.hpp`, `FieldCpuHost.hpp` |
| Chrome RAM       | `AmmoOS/core/FieldAmouranthOs.hpp` |

## Mastery tiers

**Beginner** — Confirm default canvas is `x86.comp` (Field Die), not classic raymarch. After `./linux.sh dos`, expect AmouranthOS desktop or `C:\>` inside the die viewport—not a separate terminal emulator window.

**Intermediate** — Use `FieldDos::guestRam(static_cast<uint8_t*>(fieldX86DieMapped), FIELD_X86_DIE_HEADER_BYTES)` for host-side byte edits. Rebuild with `./linux.sh single` when changing die-facing shaders; use `AMOURANTHRTX_SKIP_HOTSWAP=1` in CI only.

**Expert** — Trace `aos_boot_stage` state machine inside `dispatch_canvas()`. Correlate `die.ZMM1024` fabric tiles with analog field bindings. Study RAID stripe geometry (`RAID_STRIPE_BYTES`, `RAID_TICK_BUDGET`) for spill-tier I/O without breaking the 64 MiB fast-path illusion.

*In memoriam: **Big Grin** — guest RAM, and the moment `C:\>` answers inside Vulkan.*

---

<p align="center"><img src="images/pages/06-04-field-die.png" width="100%" alt="Presenter card — Field Die" /></p>

**Next:** [05-Data-Bus](05-Data-Bus) · [Article 29](Article-29-Field-Die)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
```