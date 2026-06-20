# FieldDos*.hpp Family

**The core guest DOS orchestration layer**

The `FieldDos*.hpp` family forms the central nervous system of the RTX-DOS / AmouranthOS guest environment. These headers work together to manage state, boot, interaction, and integration with the Field Die.

## Overview

This family provides a clean, modular abstraction over the guest x86 environment. It bridges the low-level memory model (`FieldRtxMemory.hpp`) with high-level features like chrome, shell, and immersive modes.

## Main Files

| File                        | Responsibility |
|-----------------------------|----------------|
| `FieldDos.hpp`              | Core guest state, initialization, and high-level API |
| `FieldDosChrome.hpp`        | Desktop chrome, taskbar, window management |
| `FieldDosConfig.hpp`        | Configuration and options persistence |
| `FieldDosDisplay.hpp`       | Display modes, resolution, and viewport handling |
| `FieldDosEmbed.hpp` / `.cpp`| Embedded resources and asset handling |
| `FieldDosImmersive.hpp`     | Fullscreen / immersive mode controls |
| `FieldDosInt.hpp`           | Interrupt handling infrastructure |
| `FieldDosRaid.hpp`          | RAID / spill-tier storage integration |
| `FieldDosViewport.hpp`      | Camera / viewport management for guest |

## Key Responsibilities

### `FieldDos.hpp` (The Heart)
- Main guest context structure
- Boot coordination (`bootGuest()`)
- State machine for AmouranthOS desktop vs classic `C:\>` shell
- Integration point for `FieldSocket` and Field Die

### Chrome & UI Layer (`FieldDosChrome.hpp`)
- Renders AmouranthOS desktop elements
- Taskbar, start menu, window chrome
- Theme integration (`FieldRtxThemes.hpp`)

### Boot & Drives (`FieldRtxBoot.hpp` + `FieldDrives.hpp`)
- Loads `rtx_dos_hd.img`
- Sets up boot sector and BIOS data
- Manages C: hot mirror inside Field Die

### Interrupt & Shell Support
- `FieldInt21.hpp` — DOS INT 21h services
- `FieldRtxShell.hpp` / `FieldAmmoShell.hpp` — Command interpreter
- `FieldRtxVgaText.hpp` — Text mode rendering

## Architecture Pattern

Most files follow a consistent pattern:
- `FieldDos*` prefix for core guest orchestration
- `FieldRtx*` prefix for RTX-specific extensions
- Thin, header-only design for fast compilation and easy GPU/host sharing

## Integration with Field Die

- All state lives inside or alongside `FieldX86Die`
- Direct pointer access via `FieldDos::guestRam()`
- Seamless handoff between GPU compute (`x86.comp`) and host assist

## Usage Example

```cpp
// In dispatch_canvas()
if (FieldDos::isActive()) {
    FieldDos::pump();                    // Update chrome, shell, etc.
    FieldDosChrome::renderBigGrinHud();  // Telemetry overlay
}
```

## Related Modules

- `FieldRtxMemory.hpp` — Memory layout
- `FieldRtxBoot.hpp` — Boot sequence
- `FieldDrives.hpp` — File system
- `FieldRtxVfs.hpp` — Virtual filesystem
- `FieldRtxGui.hpp` / `FieldRtxTui.hpp` — UI components

---

**The FieldDos*.hpp family turns raw memory and compute into a living, bootable retro-futuristic operating system.**

**AMOURANTH FOREVER**