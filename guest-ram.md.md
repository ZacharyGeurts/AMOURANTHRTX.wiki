# Guest RAM

**How guest memory is managed in AMOURANTHRTX**

## Overview

**Guest RAM** is the memory visible to the emulated x86 environment (RTX-DOS, AmouranthOS, and guest programs). It is layered:

- Starts small for maximum DOS compatibility
- Expands into larger fast regions
- Ultimately lives inside the unified **Field Die** GPU buffer

## Memory Breakdown

| Region                     | Size              | Address Range          | Status                  | Notes |
|----------------------------|-------------------|------------------------|-------------------------|-------|
| Conventional RAM           | 512 KB (boot)     | `0x00000` – `0x7FFFF`  | Active (default)        | Classic DOS base |
| Upper Memory Block (UMB)   | Up to 128 KB      | `0xA0000` – `0xFFFFF`  | Partially available     | For drivers / TSRs |
| Guest Fast RAM (Boot)      | **1 MB**          | Starts at 1 MB         | Active                  | Primary working memory at boot |
| Extended Memory (XMS)      | 8 MiB (planned)   | Above 1 MB             | Field Die expansion     | XMS 3.0 compatible |
| **Full Linear Guest RAM**  | **64 MiB**        | `0x00000000` – `0x03FFFFFF` | Target (Field Die) | Main arena for modern guest code |
| Reported to BIOS (E820)    | **4 GiB**         | Full address space     | Reported               | Compatibility layer |

## Boot Behavior

At startup (`FieldDos::bootGuest()`):

1. Conventional memory is initialized to **512 KB**
2. Memory from `0x00080000` (512 KiB) is cleared
3. Guest fast RAM becomes available starting at **1 MB**
4. The full **Field Die** buffer is mapped and ready for expansion

## Field Die Guest RAM

The ultimate goal is a single contiguous **64 MiB** linear guest RAM block inside the `FieldX86Die` SSBO.

- Accessed by both host C++ and `x86.comp` shader
- Supports direct pointer math via `FieldDos::guestRam()`
- Contains not just program data but also:
  - Page tables
  - Interrupt Descriptor Table (IDT)
  - Global Descriptor Table (GDT)
  - Fabric tiles (`ZMM1024`)

## Accessing Guest RAM

### From Host Code
```cpp
uint8_t* ram = FieldDos::guestRam(fieldX86DieMapped);
ram[0xB8000] = 'H';  // Write directly to VGA text memory
```

### From Shader (`x86.comp`)
```glsl
layout(std430, binding = 0) buffer FieldX86Die {
    DieHeader header;
    uint RAM[0x4000000 / 4];  // 64 MiB
    // ... tail structures
};
```

## Current vs Target

| Feature                    | Current Implementation       | Target (Field Die)      |
|----------------------------|------------------------------|-------------------------|
| Conventional RAM           | 512 KB                       | 512 KB (unchanged)      |
| Guest Working RAM          | 1 MB fast                    | 64 MiB linear           |
| Unified GPU Buffer         | Partial                      | Full `FieldX86Die`      |
| Shader Direct Access       | Limited                      | Full read/write         |

## Related Files

- `dos/FieldRtxMemory.hpp` — Core constants and layout
- `Navigator/engine/FieldPlatform.hpp` — Field Die offsets
- `dos/FieldDos.hpp` — Guest RAM access helpers
- `Navigator/shaders/compute/x86.comp` — Shader-side RAM access

---

**Key Takeaway**:  
Everything starts at **512 KB conventional** for compatibility, then expands into the full 64 MiB Guest RAM inside the **Big Grin Field Die**.

**AMOURANTH FOREVER**