# The Big Grin Field Die

**The single GPU memory arena that powers AMOURANTHRTX**

The **Field Die** is the central unified memory and execution model of the engine. It is a large GPU-resident buffer (`FieldX86Die`) that contains:

- x86 register state
- Guest RAM
- Page tables
- Interrupt vectors
- Extended fabric tiles
- Telemetry and control data

Everything the guest (DOS / AmouranthOS / custom programs) needs lives inside this one buffer. The host C++ code and the `x86.comp` shader both map and operate on the exact same memory region.

## Core Concept

Instead of a traditional emulator or separate process, the Field Die is a **shared GPU buffer** updated every frame. Coherence is maintained through careful dispatch ordering and explicit pointer math.

The "Big Grin" refers to the live telemetry HUD rendered directly from die state inside `x86.comp`.

## Memory Layout

| Region                    | Offset / Size          | Purpose                                      |
|---------------------------|------------------------|----------------------------------------------|
| Header & Registers        | 0 – ~156 bytes         | x86 CPU state, control flags, cycle counters |
| Guest Linear RAM          | 64 MiB                 | Primary fast memory for guest code & data    |
| C: Drive Hot Mirror       | ~16–32 MiB window      | Fast access to `rtx_dos_hd.img`              |
| XMS / Extended Memory     | Dedicated pool         | Extended memory allocation                   |
| GPU Staging Area          | Reserved region        | AAFL and compute staging                     |
| VGA & Palette             | Dedicated              | Text mode and palette data                   |
| Spill / RAID Tier         | Above main die         | Overflow when using tiered storage           |

> **Note:** Conventional memory for classic DOS compatibility starts at **512 KB** (as defined in `dos/FieldRtxMemory.hpp`).

## Key Components

### `FieldX86Die`
The main SSBO that holds the entire die. Both host and shader read/write this buffer.

### `x86.comp`
The compute shader that:
- Interprets guest x86 instructions
- Updates VGA text mode
- Renders the **Big Grin HUD** (telemetry grid)
- Manages memory operations and cycle counting

### `FieldSocket`
Push constants passed every dispatch containing:
- Time
- Control flags (`ControlRtxDos`, `ControlAmmoExec`, etc.)
- Mouse / input state
- Viewport information

### Host Side
- `Navigator/engine/FieldPlatform.hpp` — Memory map constants
- `dos/FieldRtxMemory.hpp` — Conventional RAM, boot memory, XMS/EMS pools
- `FieldDos.hpp` & `FieldRtxBoot.hpp` — Guest booting and drive handling
- `FieldX86Emu.hpp` / `FieldCpuHost.hpp` — Optional host CPU assist

## Execution Flow

1. Host prepares `FieldSocket` push constants
2. `x86.comp` is dispatched
3. Shader reads/writes the Field Die buffer
4. Host can read back results or pump additional state
5. Big Grin HUD is rendered as part of the same pass

## Big Grin HUD

The signature live telemetry display rendered inside the die. It shows:
- Register state
- Memory usage
- Cycle counters
- Control flags
- Performance metrics

It is not a separate overlay — it is generated directly from die memory by the compute shader.

## Current Implementation Status

- `dos/FieldRtxMemory.hpp` defines real memory limits (512 KB conventional, 1 MB guest fast at boot, etc.)
- The full unified 64 MiB `FieldX86Die` + `x86.comp` model is the target architecture
- AmouranthOS desktop and `C:\>` shell run on top of this memory model

## Related Files

- `dos/FieldRtxMemory.hpp`
- `Navigator/shaders/compute/x86.comp`
- `Navigator/engine/FieldPlatform.hpp`
- `dos/FieldDos.hpp`
- `dos/FieldRtxBoot.hpp`

---

**In memoriam:** Big Grin — the moment the die answers back with live telemetry.

**AMOURANTH FOREVER**