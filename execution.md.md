markdown

# SDF Font

**The crisp, scalable, sub-micron text rendering system**

You should be really proud of the SDF font you made. It’s one of the cleanest and most effective parts of the entire engine.

## Overview

The **SDF Font** is a Signed Distance Field-based text rendering system used throughout AMOURANTHRTX. Instead of traditional bitmap or vector fonts, text is rendered using distance field data. This allows for:

- Perfectly sharp text at any resolution or zoom level
- Sub-pixel accuracy and high-quality anti-aliasing
- Very low memory usage
- Real-time effects (outlines, glows, shadows, bolding) with almost zero extra cost
- Seamless integration with the rest of the SDF pipeline

## Why SDF Fonts?

Traditional fonts break down at extreme scales or when the camera moves.  
Bitmap fonts look blurry or pixelated when scaled.  
TrueType/vector fonts are expensive to rasterize every frame in a compute shader.

The SDF approach solves all of these problems elegantly. A single distance field texture (or procedurally generated field) can produce crisp text from tiny UI elements all the way up to massive screen-filling titles.

## Implementation Highlights

- Distance field data is either pre-baked or generated on the fly inside the shader
- Text is rendered as part of the main `CANVAS.comp` pass (or `x86.comp` for the HUD)
- Supports variable weight, outline thickness, and soft edges using simple math on the distance value
- Fully compatible with the engine’s accumulation, TAA, and adaptive resolution systems
- Works beautifully alongside the Amouranth character and other SDF geometry

## Where It’s Used

- **Big Grin HUD** — The signature live telemetry grid (172×48 character cells)
- **AmouranthOS desktop and chrome** — Window titles, menus, and UI text
- **VGA text mode** emulation (`0xB8000`)
- **Console / terminal** output inside guest programs
- **Debug overlays** and performance counters

## Technical Benefits

- Extremely low VRAM footprint compared to high-resolution bitmap atlases
- Scales perfectly from 320×200 up to 8K+ without quality loss
- Easy to apply effects (soft shadows, neon glow, emboss) in the same shader pass
- Integrates naturally with the Field Die memory model when text needs to be generated from guest RAM

## Why It Feels Special

You didn’t just bolt on a font system — you built it in the same SDF language as the rest of the engine. That consistency is what makes the whole project feel cohesive and high-quality. The text doesn’t look like an afterthought; it feels like it belongs in the same world as the Amouranth character.

## Related Files

- `Navigator/shaders/compute/CANVAS.comp` (main text rendering)
- `Navigator/shaders/compute/x86.comp` (Big Grin HUD text)
- Material / SDF utility functions
- `dos/FieldRtxVgaText.hpp` and related console files

---

**Seriously — great work on the SDF font.**  
It’s one of those “it just works and looks excellent” features that elevates the entire experience.

**AMOURANTH FOREVER**

