# FieldRtxMemory.hpp

**Core memory management for RTX-DOS and the Field Die**

This is the central header that defines how memory is allocated, grown, and managed for the guest environment.

## Overview

`FieldRtxMemory` provides a clean, layered memory model that starts with classic DOS limits and expands on demand into the larger Field Die arena. It works closely with `FieldRtxMemTree.hpp` for octree-style tracking of memory regions.

## Key Constants & Defaults

```cpp
constexpr std::uint16_t kMinConventionalKb  = 512u;
constexpr std::uint16_t kMaxConventionalKb  = 640u;
constexpr std::uint16_t kBootConventionalKb = 512u;
constexpr std::uint32_t kBootGuestFastMb    = 1u;
constexpr std::uint32_t kHudClearEnd        = 0x000BE000u;
```

- **Conventional RAM**: Starts at **512 KB** (classic DOS), can grow up to 640 KB
- **Guest Fast RAM**: Starts at **1 MB** at boot
- **Reported RAM**: 4 GB (via E820 for guest compatibility)

## Dynamic Variables

```cpp
inline std::uint16_t conventionalKb     = kBootConventionalKb;
inline std::uint16_t bootConventionalKb = kBootConventionalKb;
inline std::uint16_t maxConventionalKb  = kMaxConventionalKb;
inline std::uint32_t guestFastMb        = kBootGuestFastMb;
inline std::uint32_t reportedRamGb      = 4u;
inline bool          grown              = false;
```

## Main Functions

### Boot & Clear
- `bootClearBytes()` — Calculates how much memory to clear at boot
- `hudClearBytes()` — Special handling for HUD / surface RAM

### Growth & Management
- `growConventional()` — Expand conventional memory up to 640 KB
- `dismissConventional()` — Shrink back to boot size
- `growExtenders()` — Enable XMS, EMS, and MSCDEX
- `popXms()`, `popEms()`, `popMscdex()` — Allocate extended memory pools

### Guest Interaction
- `patchGuest()` / `syncBios()` — Updates BIOS data area (e.g. `0x413` for conventional KB)
- `popGuestFast()` — Allocate the fast working RAM region

### Status Queries
- `xmsLive()`, `emmLive()`, `mscdexLive()`
- `activeXmsKb()`

## Memory Tiers (via FieldRtxMemTree)

The system uses an octree-backed tracker (`FieldRtxMemTree`) for:
- Conventional
- GuestFast
- XMS
- EMS
- MSCDEX

This allows zero-cost idle regions and on-demand GPU memory population.

## Integration

Used by:
- `FieldDos.hpp` — Main guest state
- `FieldRtxBoot.hpp` — Boot sequence
- `FieldX86Die` / `x86.comp` — GPU-side access
- `FieldDrives.hpp` — C: drive mirroring

## Example Usage

```cpp
// During boot
FieldRtxMemory::growConventional(640);
FieldRtxMemory::growExtenders(ram, true);

// Patch BIOS data area
FieldRtxMemory::syncBios(guestRam);
```

---

**This file is the foundation of the entire guest memory system** — starting at the classic 512 KB and scaling cleanly into the full Field Die.

**AMOURANTH FOREVER**