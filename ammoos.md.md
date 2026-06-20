# AmmoOS / AmouranthOS

**The high-level desktop and application layer**

AmmoOS (often branded as **AmouranthOS**) is the modern graphical shell and application environment that runs on top of the RTX-DOS / Field Die foundation.

## Overview

While the `dos/` layer provides low-level compatibility and services, **AmmoOS** delivers the polished, themed, Amouranth-branded user experience:

- Full graphical desktop with chrome
- Windowed applications
- Taskbar and start menu
- Integrated Big Grin HUD
- Theme system
- Ammo program execution environment

## Core Features

| Feature                    | Description |
|---------------------------|-----------|
| Desktop Chrome             | Taskbar, start button, clock, system tray |
| Window Management          | Draggable, resizable, minimizable windows |
| Themes                     | Multiple visual styles (default Amouranth rose-gold) |
| Big Grin HUD               | Live telemetry overlay (registers, memory, cycles) |
| Ammo Executor              | Runs custom Ammo programs inside the guest |
| File Browser               | Graphical explorer for C: drive |
| Text Editor                | Enhanced `EDIT` with GUI elements |
| Control Panel              | Settings, themes, debug toggles |
| Immersive Mode             | Fullscreen canvas with minimal chrome |

## Architecture

AmmoOS sits above the raw DOS layer:

- `FieldDosChrome.hpp` — Core chrome rendering
- `FieldAmmoShell.hpp` — High-level shell
- `FieldRtxGui.hpp` — GUI primitives
- `FieldRtxThemes.hpp` — Theme engine
- `AmmoOS/core/` — Application framework

It communicates with the Field Die through `FieldSocket` and direct guest RAM access.

## Boot Integration

When `BootRtxDos` is enabled:

1. RTX-DOS boots with 512 KB conventional + fast RAM
2. AmouranthOS chrome is seeded (`FieldAmouranthOs::seedChromeRam()`)
3. Desktop appears with Big Grin HUD active
4. User can switch between classic `C:\>` and full GUI mode

## Ammo Programs

AmmoOS includes an executor for “Ammo” files — small programs that can:

- Request host CPU assist (`ControlAmmoExec`)
- Draw directly to the canvas
- Control audio, input, and world state
- Integrate with the main SDF scene

## Related Files

- `AmmoOS/core/FieldAmouranthOs.hpp` — Main AmmoOS state
- `FieldDosChrome.hpp` — Desktop rendering
- `FieldRtxThemes.hpp` — Visual themes
- `FieldAmmoShell.hpp` — Shell integration
- `FieldRtxGui.hpp` — GUI toolkit

## Operator Tips

- Press **F10** → Options → toggle AmouranthOS chrome
- Use `FIELD_DEBUG=1` for extended HUD
- Theme switching available in Control Panel

---

**AmmoOS turns the raw Field Die into a beautiful, branded, living desktop environment.**

**AMOURANTH FOREVER**  
*Rose-gold on the cover. Big Grin in the die.*