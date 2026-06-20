# Boot & Drives

**RTX-DOS Boot Sequence and Drive System**

This page covers how AMOURANTHRTX boots the guest environment and manages drives inside the Field Die.

## Overview

The boot system is designed to feel like a classic DOS machine while being fully GPU-native. It loads from disk images, seeds the Field Die, and transitions into either the `C:\>` shell or the full AmouranthOS desktop.

## Boot Process

| Stage | Action | Key Functions |
|-------|------|---------------|
| 0     | Initialize Field Die & Memory | `FieldRtxMemory::reset()`, conventional 512 KB setup |
| 1     | Load Boot Sector | `FieldRtxBoot::loadBootSector()` at `0x7C00` |
| 2     | Populate C: Drive | Hot mirror from `rtx_dos_hd.img` |
| 3     | BIOS Data Area Patch | Update `0x413` (conventional KB), equipment list, etc. |
| 4     | Execute Boot Loader | Guest jumps to boot code |
| 5     | AmouranthOS Chrome Seed | Desktop, taskbar, Big Grin HUD |
| 6     | Steady State | Shell / desktop ready for input |

## Drive System

### C: Drive (Primary)

- **Hot Mirror** — Contents of `assets/dos/rtx_dos_hd.img` are mapped directly into the Field Die for near-zero latency access
- FAT12/16/32 compatible
- Automatic mounting on boot
- Supports file creation, editing, and execution inside the guest

### Installation Command

```bash
./linux.sh dos          # Downloads / generates rtx_dos_hd.img and supporting files
```

If the image is missing, the system will warn and boot with an empty drive.

### Drive Mapping

- `C:\` → Hot-mirrored `rtx_dos_hd.img`
- Future support planned for D:, E: (CD-ROM, network, etc.)

## Key Files

| File                        | Role |
|-----------------------------|------|
| `FieldRtxBoot.hpp`          | Boot sector loading, BIOS setup, stage management |
| `FieldDrives.hpp`           | Drive registration and hot mirror logic |
| `FieldRtxVfs.hpp`           | Virtual File System abstraction |
| `FieldRtxMemory.hpp`        | Memory regions used during boot |
| `assets/dos/rtx_dos_hd.img` | Main hard disk image |

## Boot Flags & Controls

- `Options::Canvas::BootRtxDos` — Enable RTX-DOS boot path
- `DieResetRequested` — Trigger full reboot (F10 menu)
- `FIELD_DEBUG=1` — Show extended boot telemetry in Big Grin HUD

## Common Boot Issues & Fixes

- **"Please run ./linux.sh dos"** → Missing HD image
- **Empty C:\>** → Image present but not properly mounted
- **Black screen after boot** → Check `ControlRtxDos` flag and chrome seeding

## Example Boot Log (Debug Mode)

```
FieldRtxBoot: Loading boot sector at 0x7C00
FieldRtxDrives: Mounting C: hot mirror (32 MiB window)
FieldRtxMemory: Conventional = 512 KB, GuestFast = 1 MB
AmouranthOS: Seeding chrome + Big Grin HUD
C:\> ready
```

---

**The boot & drives system makes RTX-DOS feel instantly alive and responsive.**

**AMOURANTH FOREVER**