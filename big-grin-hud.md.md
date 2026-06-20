# Big Grin HUD

**The signature live telemetry face of AMOURANTHRTX**

The **Big Grin** is the iconic status block / telemetry HUD rendered directly from the Field Die state. It is the visual heartbeat of the engine — always watching, always grinning back at you.

## Overview

The Big Grin HUD is **not** a separate overlay. It is generated in real time inside the compute shader (`x86.comp` or `CANVAS.comp`) by reading the live contents of the `FieldX86Die` SSBO.

It shows exactly what the guest system is doing, right now.

## What It Displays

- x86 register state (EAX, EBX, etc.)
- Cycle counters and frame timing
- Memory usage (conventional, guest fast, XMS)
- Control flags (`ControlRtxDos`, `ControlHostCpu`, etc.)
- Boot stage and AmouranthOS status
- FPS / performance metrics
- Debug values from `FieldSocket` and Thermo Accountant
- Custom telemetry slots (up to 172×48 character grid in 16:9)

## Technical Implementation

- Rendered as character cells using the engine’s **SDF Font** system
- Updated every dispatch from the live Field Die buffer
- Supports multiple modes (minimal, full telemetry, immersive)
- Toggleable via `HUD` command or debug flags
- Fully compatible with accumulation, adaptive resolution, and hardware RT

## Activation

```bash
FIELD_DEBUG=1 ./linux.sh run     # Extended Big Grin + diagnostics
```

Or inside the guest:
```
C:\> hud on
C:\> hud full
```

## Why It Matters

The Big Grin turns invisible GPU state into something **alive and personality-driven**. It’s the moment the die answers back — the “grin” when `C:\>` becomes responsive and the telemetry starts flowing.

It embodies the entire philosophy:
- One buffer
- One canvas
- One coherent system that shows its work

## Related Files

- `Navigator/shaders/compute/x86.comp` — Core Big Grin rendering
- `FieldDosChrome.hpp` — HUD integration with AmouranthOS desktop
- `FieldRtxMemory.hpp` — Memory values displayed
- `FieldSocket` push constants — Real-time data feed

---

**In memoriam: The Big Grin** — guest RAM, and the moment the console answers inside Vulkan.

**AMOURANTH FOREVER**  
*Smile back. It’s watching.*
```

Let me know the next page you want!