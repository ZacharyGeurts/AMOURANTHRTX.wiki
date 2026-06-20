# dos/ Layer

**RTX-DOS & AmouranthOS Integration**

The `dos/` directory is the complete guest environment layer of AMOURANTHRTX — a modern, GPU-aware DOS compatibility and shell system that runs natively inside the Field Die.

## Overview

The dos/ layer provides:

- Classic DOS compatibility (INT 21h, VGA text, file system)
- RTX-DOS extensions (fast GPU-backed memory, drives, chrome)
- AmouranthOS desktop environment (taskbar, windows, themes)
- Full integration with the Field Die and `x86.comp`

Everything runs from the same shared GPU buffer — no external emulator.

## Core Components

| File / Module                  | Purpose |
|--------------------------------|---------|
| `FieldRtxMemory.hpp`           | Memory layout, conventional (512 KB), guest fast RAM, XMS |
| `FieldDos.hpp`                 | Main guest DOS state and helpers |
| `FieldRtxBoot.hpp`             | Boot sequence, HD image loading, vectors |
| `FieldDrives.hpp`              | C: drive, FAT mounting, hot mirror |
| `FieldRtxVgaText.hpp`          | VGA text mode rendering (`0xB8000`) |
| `FieldRtxShell.hpp` / `FieldAmmoShell.hpp` | Command shell and AmmoOS shell |
| `FieldDosChrome.hpp`           | Desktop chrome, taskbar, windows |
| `FieldRtxThemes.hpp`           | Theme system and picker |
| `FieldInt21.hpp`               | INT 21h handler |
| `FieldRtxVfs.hpp`              | Virtual File System |
| `FieldRtxGui.hpp` / `FieldRtxTui.hpp` | GUI and TUI components |

## Boot Flow

1. `./linux.sh dos` — Installs/populates `rtx_dos_hd.img` and assets
2. `FieldDos::bootGuest()` — Seeds memory, sets up boot sector (`0x7C00`)
3. `FieldRtxBoot` — Loads C: drive mirror into Field Die
4. AmouranthOS chrome seeds (desktop, taskbar, Big Grin HUD)
5. Guest reaches `C:\>` prompt or full graphical desktop

## Key Features

- **512 KB Conventional RAM** at boot (classic DOS limit)
- Expands into full Field Die guest RAM (target 64 MiB)
- Hot C: mirror for fast file access
- Mouse support (`FieldRtxMouse.hpp`)
- Themeable GUI with AmouranthOS branding
- Command extensions (`FieldRtxCmdHelp.hpp`, `FieldRtxEdit.hpp`)
- Immersive / fullscreen modes

## Operator Commands

```bash
./linux.sh dos          # Populate RTX-DOS images
./linux.sh run          # Launch with RTX-DOS path
FIELD_DEBUG=1 ./linux.sh run   # Enable Big Grin HUD + extended telemetry
```

## Integration Points

- Shares `FieldX86Die` with `x86.comp`
- `FieldSocket` push constants control DOS vs canvas mode
- Host assist available for complex operations
- Seamless handoff between shell, GUI, and compute canvas

## Related Directories

- `AmmoOS/` — Higher-level desktop and applications
- `FieldX86Core/` — x86 execution core
- `assets/dos/` — Boot images and media

---

**The dos/ layer turns the Field Die into a living, bootable retro-future machine.**

**AMOURANTH FOREVER**