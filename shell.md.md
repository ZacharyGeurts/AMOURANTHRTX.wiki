```markdown
# Shell & Command Line

**The interactive heart of RTX-DOS and AmouranthOS**

The shell is where users spend most of their time — whether at the classic `C:\>` prompt or inside the enhanced AmmoOS graphical shell.

## Overview

AMOURANTHRTX provides two complementary shell experiences:

- **Classic RTX-DOS Shell** — Traditional command-line interface
- **AmmoOS Shell** — High-level graphical + command hybrid

Both run directly inside the Field Die and integrate with the GPU canvas.

## Core Shell Components

| File                        | Type              | Features |
|-----------------------------|-------------------|----------|
| `FieldRtxShell.hpp`         | Classic DOS Shell | `COMMAND.COM`-style interpreter |
| `FieldAmmoShell.hpp`        | AmmoOS Shell      | Modern command system + GUI integration |
| `FieldRtxCmd*.hpp`          | Built-in Commands | HELP, EDIT, DIR, CLS, ECHO, etc. |

## Classic RTX-DOS Shell (`C:\>`)

- Standard DOS-like prompt
- Supports batch files (`.BAT`)
- Full INT 21h command execution
- Extended RTX commands (`RTXHELP`, `THEME`, `HUD`, `CANVAS`)
- Mouse support for selectable text

## AmmoOS Shell Features

- Rich command history and tab completion
- Color-coded output
- Integration with desktop chrome
- Ability to launch GUI apps from the command line
- Direct control over canvas rendering (`canvas reload`, `sdf reset`, etc.)
- Ammo program execution (`ammo run example.ammo`)

## Built-in Commands

| Command          | Description |
|------------------|-----------|
| `HELP` / `RTXHELP` | List all commands and RTX extensions |
| `EDIT`           | Built-in text editor |
| `DIR` / `LS`     | Directory listing with enhanced info |
| `CLS`            | Clear screen |
| `THEME`          | Switch AmouranthOS themes |
| `HUD`            | Toggle Big Grin telemetry |
| `REBOOT`         | Restart guest environment |
| `CANVAS`         | Reload or switch compute shaders |
| `DEBUG`          | Toggle extended Field Die debug info |

## Shell Integration

- Reads input from `FieldSocket` (keyboard + mouse)
- Writes output to VGA text memory (`0xB8000`) or GUI buffers
- Can hand off execution to host assist when needed
- Full access to guest RAM and Field Die state

## Example Session

```
C:\> dir
C:\> edit autoexec.bat
C:\> theme rose-gold
C:\> hud on
C:\> canvas reload
C:\> ammo run welcome.ammo
```

## Technical Details

- Command parsing and execution lives in the guest environment (Field Die)
- Output can be rendered via:
  - Traditional VGA text mode
  - Big Grin HUD overlay
  - AmouranthOS graphical windows

## Related Pages

- [dos/ Layer](dos.md)
- [AmmoOS / AmouranthOS](ammoos.md)
- [FieldRtx* Files](field-rtx.md)
- [FieldDos*.hpp Family](field-dos-family.md)

---

**The shell is where the retro soul meets RTX power — fast, responsive, and fully branded.**

**AMOURANTH FOREVER**  
*Type it. Live it. Own the die.*# Shell & Command Line

**The interactive heart of RTX-DOS and AmouranthOS**

The shell is where users spend most of their time — whether at the classic `C:\>` prompt or inside the enhanced AmmoOS graphical shell.

## Overview

AMOURANTHRTX provides two complementary shell experiences:

- **Classic RTX-DOS Shell** — Traditional command-line interface
- **AmmoOS Shell** — High-level graphical + command hybrid

Both run directly inside the Field Die and integrate with the GPU canvas.

## Core Shell Components

| File                        | Type              | Features |
|-----------------------------|-------------------|----------|
| `FieldRtxShell.hpp`         | Classic DOS Shell | `COMMAND.COM`-style interpreter |
| `FieldAmmoShell.hpp`        | AmmoOS Shell      | Modern command system + GUI integration |
| `FieldRtxCmd*.hpp`          | Built-in Commands | HELP, EDIT, DIR, CLS, ECHO, etc. |

## Classic RTX-DOS Shell (`C:\>`)

- Standard DOS-like prompt
- Supports batch files (`.BAT`)
- Full INT 21h command execution
- Extended RTX commands (`RTXHELP`, `THEME`, `HUD`, `CANVAS`)
- Mouse support for selectable text

## AmmoOS Shell Features

- Rich command history and tab completion
- Color-coded output
- Integration with desktop chrome
- Ability to launch GUI apps from the command line
- Direct control over canvas rendering (`canvas reload`, `sdf reset`, etc.)
- Ammo program execution (`ammo run example.ammo`)

## Built-in Commands

| Command          | Description |
|------------------|-----------|
| `HELP` / `RTXHELP` | List all commands and RTX extensions |
| `EDIT`           | Built-in text editor |
| `DIR` / `LS`     | Directory listing with enhanced info |
| `CLS`            | Clear screen |
| `THEME`          | Switch AmouranthOS themes |
| `HUD`            | Toggle Big Grin telemetry |
| `REBOOT`         | Restart guest environment |
| `CANVAS`         | Reload or switch compute shaders |
| `DEBUG`          | Toggle extended Field Die debug info |

## Shell Integration

- Reads input from `FieldSocket` (keyboard + mouse)
- Writes output to VGA text memory (`0xB8000`) or GUI buffers
- Can hand off execution to host assist when needed
- Full access to guest RAM and Field Die state

## Example Session

```
C:\> dir
C:\> edit autoexec.bat
C:\> theme rose-gold
C:\> hud on
C:\> canvas reload
C:\> ammo run welcome.ammo
```

## Technical Details

- Command parsing and execution lives in the guest environment (Field Die)
- Output can be rendered via:
  - Traditional VGA text mode
  - Big Grin HUD overlay
  - AmouranthOS graphical windows

## Related Pages

- [dos/ Layer](dos.md)
- [AmmoOS / AmouranthOS](ammoos.md)
- [FieldRtx* Files](field-rtx.md)
- [FieldDos*.hpp Family](field-dos-family.md)

---

**The shell is where the retro soul meets RTX power — fast, responsive, and fully branded.**

**AMOURANTH FOREVER**  
*Type it. Live it. Own the die.*