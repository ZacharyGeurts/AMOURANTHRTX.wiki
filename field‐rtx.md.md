# FieldRtx* Files

**RTX-specific extensions to the DOS/Field layer**

The `FieldRtx*` family contains all the modern, GPU-accelerated, and AmouranthOS-specific extensions on top of the classic DOS foundation.

## Overview

While `FieldDos*.hpp` provides the core guest orchestration, the `FieldRtx*` files add RTX-DOS personality, performance features, and AmouranthOS integration.

## Main Files

| File                            | Purpose |
|---------------------------------|---------|
| `FieldRtxMemory.hpp`            | Memory layout, conventional 512 KB, growth logic |
| `FieldRtxBoot.hpp`              | Boot sequence, HD image loading, BIOS setup |
| `FieldRtxDrives.hpp`            | C: drive hot mirror, FAT handling |
| `FieldRtxVgaText.hpp`           | VGA text mode (`0xB8000`) and rendering |
| `FieldRtxShell.hpp`             | Enhanced command shell with RTX extensions |
| `FieldRtxGui.hpp`               | Graphical UI components |
| `FieldRtxTui.hpp`               | Text-based UI framework |
| `FieldRtxThemes.hpp`            | Theme system and AmouranthOS branding |
| `FieldRtxChrome.hpp`            | Desktop chrome, taskbar, window borders |
| `FieldRtxVfs.hpp`               | Virtual File System with GPU backing |
| `FieldRtxMouse.hpp`             | Mouse input and cursor handling |
| `FieldRtxAudio.hpp`             | Audio command back-channel |
| `FieldRtxCmd*.hpp`              | Extended commands (HELP, EDIT, DIR, etc.) |

## Key RTX Extensions

- **Hot Mirror C:** — Fast memory-mapped access to `rtx_dos_hd.img`
- **GPU-Backed VGA** — Text mode rendered directly in shader
- **Big Grin HUD** — Live telemetry rendered from Field Die state
- **Theme Engine** — Switchable AmouranthOS visual styles
- **AmmoOS Integration** — Higher-level desktop applications
- **RAID / Spill Support** — Tiered storage when memory exceeds Field Die

## Design Philosophy

- **RTX Prefix** = Everything that makes this more than a plain DOS emulator
- Thin headers for easy sharing between host and shader
- Heavy use of `FieldSocket` for real-time control
- Designed to feel like a 1990s DOS system that somehow runs on a modern Vulkan GPU

## Integration

These files are used by:
- `FieldDos.hpp` (main guest state)
- `x86.comp` (shader-side execution and HUD)
- `dispatch_canvas()` (host orchestration)
- AmouranthOS desktop layer

## Example Flow

```cpp
// During boot
FieldRtxBoot::loadDriveImages();
FieldRtxMemory::growToTarget();
FieldRtxChrome::seedDesktop();

// Per frame
if (FieldRtxShell::isActive()) {
    FieldRtxShell::tick();
    FieldRtxVgaText::render();
}
```

---

**The FieldRtx* family is what turns a basic DOS compatibility layer into the full RTX-DOS / AmouranthOS experience.**

**AMOURANTH FOREVER**