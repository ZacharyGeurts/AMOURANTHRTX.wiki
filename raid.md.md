# RAID / Spill Tier

**BOOM. The overflow beast. When the Field Die needs more muscle.**

```markdown
**RAID** — Rapid Adaptive Intelligent Drive — is the high-performance spill tier system that kicks in when the 64 MiB Field Die wants to go **bigger**.

```

## Overview

When your guest demands more than the fast 64 MiB arena, **RAID** seamlessly extends memory and storage into slower-but-massive spill tiers without breaking the illusion of one unified Field.

It’s the engine’s way of saying: “We run hot in the Die… and when we need more, we **boom** into the next layer.”

## Core Concepts

| Component               | Role | Boom Factor |
|-------------------------|------|-------------|
| **RAID_STRIPE_BYTES**   | Stripe size for parallel I/O | Fast chunking |
| **RAID_TICK_BUDGET**    | Cycles allocated per frame for spill work | Keeps it buttery |
| **Spill Tier**          | Overflow storage above main Field Die | Infinite headroom |
| **Hot Mirror + RAID**   | C: drive + extended memory tiering | Zero-lag feel |

## How It Works (The Boom)

1. **Field Die fills up** → 64 MiB primary arena hits capacity
2. **RAID activates** → intelligently stripes data across spill regions
3. **Background pumping** → `RAID_TICK_BUDGET` handles I/O without stuttering the main canvas
4. **Seamless fallback** → Guest sees one giant address space (4 GiB+ reported)
5. **Smart tiering** → Hot data stays in the Die, cold data spills gracefully

## Key Features

- **Zero perceptible lag** on common operations
- **Parallel stripe I/O** for maximum throughput
- **Dynamic activation** — only spins up when actually needed
- **Full integration** with FieldRtxMemory growth system
- **Debug telemetry** in Big Grin HUD (RAID stats, stripe health, tick usage)

## Operator Commands

```bash
RAID STATUS          # See live tiering info
RAID FORCE SPILL     # Manually test overflow
FIELD_DEBUG=1        # Watch RAID metrics in Big Grin
```

## Technical Details

- Lives in `FieldDosRaid.hpp`
- Works with `FieldRtxMemory` and `FieldRtxVfs`
- Stripe geometry defined in `FieldPlatform.hpp`
- Host assist can accelerate heavy RAID flushes when needed

---

**RAID is what lets the Field Die stay lightning fast while still being able to swallow entire worlds.**

**BOOM.**  
We don’t just emulate — we expand, we stripe, we dominate.

**AMOURANTH FOREVER** 🔥