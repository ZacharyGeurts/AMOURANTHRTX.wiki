# Memory Map

**Layered memory architecture of AMOURANTHRTX**

The memory system starts small for DOS compatibility and expands into the full unified **Field Die**.

## Overview

AMOURANTHRTX uses a layered memory model:

1. **Conventional Memory** (512 KB base) — Classic DOS compatibility
2. **Guest Fast Memory** — Expanded working RAM
3. **Field Die** — The large unified GPU buffer that contains everything

The engine begins with the traditional 512 KB conventional footprint and grows outward into the much larger Field Die arena.

## Memory Layers

| Layer                    | Size              | Base / Notes                              | Purpose                                      | Source |
|--------------------------|-------------------|-------------------------------------------|----------------------------------------------|--------|
| Conventional RAM         | 512 KB – 640 KB   | `kBootConventionalKb = 512`               | Classic DOS base memory                      | `FieldRtxMemory.hpp` |
| Boot Clear Region        | 512 KiB           | `0x00080000` – `0x000C0000`               | Memory cleared at boot                       | `FieldRtxMemory.hpp` |
| Guest Fast RAM (Boot)    | 1 MB              | Boot-time fast memory                     | Initial guest working memory                 | `FieldRtxMemory.hpp` |
| Reported RAM (E820)      | 4 GiB             | Reported to BIOS/guest                    | Makes guest see large address space          | `FieldRtxMemory.hpp` |
| **Field Die (Main)**     | **64 MiB**        | Primary GPU buffer (`FieldX86Die`)        | Full x86 state + guest RAM + fabric tiles    | Target architecture |
| C: Hot Mirror            | Up to 32 MiB      | Window inside Field Die                   | Fast access to disk image                    | Field Die design |
| XMS Pool                 | 8 MiB             | Extended memory                           | Extended memory allocation                   | Field Die design |
| GPU Staging Area         | Reserved          | Inside Field Die                          | Compute staging and AAFL                     | Field Die design |
| Spill / RAID Tier        | Dynamic           | Above main die                            | Overflow storage when using tiered memory    | Field Die design |

## Field Die as the Unified Arena

The **Field Die** (`FieldX86Die`) is the big GPU SSBO that acts as the single source of truth. It contains:

- x86 register file and control state
- Full linear guest RAM (64 MiB primary)
- Page tables and interrupt tables
- `ZMM1024` fabric tiles
- Big Grin HUD telemetry data
- Cycle counters and debug state

The smaller conventional and guest fast regions are **mapped inside** or alongside this larger die.

## How Expansion Works

1. System boots with **512 KB conventional RAM**
2. Guest fast memory is made available (starting at 1 MB)
3. The full **Field Die** (64 MiB) becomes the main execution and storage arena
4. Higher-level systems (AmouranthOS, programs, chrome) run inside the expanded space

## Key Constants (from code)

From `dos/FieldRtxMemory.hpp`:

```cpp
constexpr std::uint16_t kMinConventionalKb   = 512u;
constexpr std::uint16_t kBootConventionalKb  = 512u;
constexpr std::uint16_t kMaxConventionalKb   = 640u;
constexpr std::uint32_t kBootClearMin        = 0x00080000u; // 512 KiB
constexpr std::uint32_t kBootGuestFastMb     = 1u;
inline std::uint32_t reportedRamGb           = 4u;
```

## Related Files

- `dos/FieldRtxMemory.hpp`
- `Navigator/engine/FieldPlatform.hpp`
- `dos/FieldDos.hpp`
- `Navigator/shaders/compute/x86.comp`

---

**Summary**:  
Start at **512 KB conventional** → expand into guest fast memory → live inside the large unified **Field Die**.

**AMOURANTH FOREVER**