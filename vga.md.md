# VGA Text & Console

**Classic VGA text mode, RTX-accelerated**

The VGA subsystem brings authentic retro text rendering into the modern Vulkan Field Die while staying fully compatible with classic DOS programs.

## Overview

AMOURANTHRTX fully emulates **VGA text mode** (80×25 character grid at `0xB8000`) directly inside the GPU. Text is rendered using the engine’s high-quality **SDF Font** system, giving crisp, scalable, anti-aliased output at any resolution.

## Core Features

- Standard 80×25 text mode (and extensions)
- Direct writes to `0xB8000` memory region
- Hardware-accelerated rendering via SDF Font
- Full color support (16 foreground × 16 background)
- Blink attribute support
- Seamless integration with AmouranthOS chrome and Big Grin HUD
- Works in both classic `C:\>` shell and graphical desktop

## Technical Implementation

| Component                  | Details |
|---------------------------|---------|
| Memory Region             | `0xB8000` – `0xB8FFF` (standard VGA) |
| Font System               | SDF-based, sub-pixel crisp |
| Renderer                  | `FieldRtxVgaText.hpp` + shader pass |
| Palette                   | Full 16-color + intensity |
| Output                    | Blended into main canvas or Big Grin |

## Key Files

- `FieldRtxVgaText.hpp` — VGA text buffer management and rendering
- `FieldRtxMemory.hpp` — Allocates and protects VGA memory region
- `x86.comp` / `CANVAS.comp` — Final SDF text rasterization
- `FieldDosDisplay.hpp` — Mode switching (text ↔ graphics)

## Usage

Inside the guest:
```dos
C:\> mode co80          # Standard 80-column text
C:\> edit example.txt   # Uses VGA text editor
C:\> dir                # Classic directory listing
```

The system automatically detects writes to VGA memory and renders them beautifully, even while the main SDF scene (Amouranth character) runs in the background.

## Advanced Capabilities

- **Overlay Mode** — VGA text can be drawn on top of or blended with the 3D canvas
- **Big Grin Integration** — Telemetry can share the same text pipeline
- **Resizable** — Text scales cleanly thanks to SDF fonts
- **Debug Output** — Easy to pipe guest logs directly to VGA for development

## Related Systems

- [Big Grin HUD](big-grin-hud.md) — Enhanced telemetry on top of VGA
- [Shell & Command Line](shell.md) — Primary consumer of VGA text
- [Field Die](field-die.md) — Where `0xB8000` physically lives
- [AmmoOS](ammoos.md) — Can switch between text and GUI modes

---

**VGA text mode in AMOURANTHRTX feels exactly like 1995 — except it’s razor sharp, infinitely scalable, and running on a modern GPU.**

**AMOURANTH FOREVER**  
*Old school never looked this good.*