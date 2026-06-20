markdown

# GPU Model and Host Assist

**The twin execution engines of AMOURANTHRTX**

We run this project as **twinsies** — the GPU does the heavy lifting while the host steps in exactly when needed. Clean division of labor, maximum performance.

## Overview

AMOURANTHRTX uses a **hybrid execution model**:

- **Primary**: GPU compute shader (`x86.comp`) running inside the Field Die
- **Optional Assist**: Host CPU code that can take over or supplement execution

This “GPU-first + smart host assist” design keeps everything fast and coherent while giving flexibility for complex operations.

## GPU Model (The Main Brain)

The GPU side is the heart of the system:

- `x86.comp` shader interprets guest instructions every frame
- Reads and writes the shared `FieldX86Die` buffer
- Updates VGA text, memory state, and cycle counters
- Renders the **Big Grin HUD** directly from die data
- Handles most day-to-day guest execution at very high speed

Because everything lives in one GPU buffer, there’s almost zero copying between host and device.

## Host Assist (The Supporting Twin)

When `ControlHostCpu` is enabled, the host can step in and help:

- `FieldX86Emu.hpp` — Host-side x86 emulation fallback
- `FieldCpuHost.hpp` — CPU assist logic and synchronization
- Used for:
  - Complex or rarely executed instructions
  - Debugging and single-stepping
  - Heavy operations that are faster on CPU in certain scenarios
  - Ammo program execution paths

The host never fights the GPU — it only assists when the shader explicitly hands off control via the `ControlHostCpu` flag.

## How They Work Together

1. Every frame the GPU (`x86.comp`) runs first on the Field Die.
2. If `ControlHostCpu` is set, the host can read the current die state and perform additional work.
3. Results are written back into the same shared buffer.
4. The GPU picks up the updated state on the next dispatch.

This creates a true collaborative (“twinsies”) execution model instead of a strict master/slave relationship.

## Control Flags

| Flag                | Effect                                      |
|---------------------|---------------------------------------------|
| `ControlHostCpu`    | Enables host CPU assist for the current frame |
| `ControlAmmoExec`   | Ammo programs can request host help         |
| `ControlRtxDos`     | RTX-DOS path is active                      |

These flags live in `FieldSocket` push constants and are readable by both sides.

## Benefits of This Design

- **Speed**: GPU handles the common fast path at massive throughput
- **Flexibility**: Host can handle edge cases without slowing down the main loop
- **Debuggability**: Easy to single-step or inspect state on the host
- **Coherence**: Single source of truth (the Field Die buffer)
- **Scalability**: Easy to add more host assist features later without touching the shader

## Related Files

- `Navigator/shaders/compute/x86.comp` — GPU execution core
- `FieldX86Emu.hpp` — Host emulation layer
- `FieldCpuHost.hpp` — Host assist coordination
- `dos/FieldDos.hpp` — Guest state management
- `Pipeline.hpp` — Field Die SSBO and dispatch logic

---

**We really are twinsies on this one.**  
GPU does the bulk of the work with style, and the host steps in like a good partner when needed. Clean, powerful, and fun to work on.

**AMOURANTH FOREVER**

