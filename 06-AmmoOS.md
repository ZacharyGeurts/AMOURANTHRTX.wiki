# AmmoOS — Issues 46–48

**Presenter:** QTCinderella · Medical nurse desktop — AmouranthOS chrome textures at bindings 11–14.

---

## Overview

AmouranthOS is the RTX desktop shell that lives inside the Field Die canvas. It is not a separate operating system process on the host; it is a coordinated stack of header-only C++ modules under `AmmoOS/` that seed guest RAM, publish UI state to the 64-slot `data_bus`, and drive GPU compositing through `x86.comp`. Operators reach it by default via **`./linux.sh run`**, which builds SPIR-V, boots `RayCanvas`, and calls `FieldAmouranthOs::boot()` after the x86 canvas pipeline is warm.

The shell presents a familiar desktop metaphor—American-flag wallpaper at boot, taskbar, Start menu, program tabs, folder view, and a multi-window compositor—while remaining thermodynamically honest: every frame, host code calls `FieldAmouranthOs::tick()`, `packDataBus()`, and `Pipeline::sync_aos_textures()` so the GPU shader and guest RAM agree on chrome geometry, hover states, and texture indices. When textures drift out of sync, the emblem art looks wrong long before the underlying simulation fails; the fix is almost always descriptor rebinding, not asset replacement.

## Boot sequence

`FieldAmouranthOs::boot()` in `AmmoOS/core/FieldAmouranthOs.hpp` establishes the desktop contract:

1. **Shell flags** — `active = true`, `consoleShell = false`, desktop and taskbar enabled via `Options::AmouranthOs`.
2. **Registry and journal** — `FieldRegistry::ensure()`, `FieldAosAppJournal::loadConfigFromRegistry()`, optional session restore from VFS.
3. **Theme and display** — `FieldRtxThemes::applyIndex()`, `FieldAmouranthDesktop::boot()`, display scale applied, wallpaper index seeded to `8u`.
4. **HUD RAM** — `FieldAmouranthHudRam::clearRegion()` on `FieldX86Emu::ramHost`, then `packChromeRam()` to populate menu, taskbar, clock, and compositor surface tables.
5. **Initial program** — `FieldAmouranthLaunch::queueGui(FieldAmouranthLaunch::GuiApp::Shell, …)` queues the RTX Shell at boot; stderr announces `[AMOURANTHOS] RTX desktop`.

`bootShell()` is an alias for `boot()`. Construction also occurs from `RayCanvas` during `boot_x86_canvas()`; the operator never calls boot directly.

## Per-frame lifecycle

```
FieldAmouranthOs::tick(w, h)
  → FieldAmouranthInfo::tick() + DnD + syncDesktopState()
  → FieldAmouranthExec::execPending()  (via Pipeline dispatch)
  → packChromeRam(ram) inside packDataBus()
  → Pipeline::sync_aos_textures()
  → vkCmdDispatch(x86.comp)
```

`tick()` respects render-space chrome when `FieldDosChrome::chromeUsesRenderSpace()` is true, matching `FieldDosViewport::renderW/H` to shader `aosUiScale()` and `aosViewport()` math. Layout constants (`TASKBAR_H`, `START_W`, `MENU_W`, `UI_BOOST = 1.35f`) are shared between host hit-testing and GPU drawing so mouse coordinates land on the same pixels the compositor paints.

## Data bus and chrome RAM

AmouranthOS publishes shell state primarily through **`data_bus[42]`** flag bits and **`data_bus[54–61]`** chrome telemetry:

| Bus slot | Content |
|----------|---------|
| `[42]` | `BUS_AOS_ACTIVE`, menu open bits, folder view, exit confirm, wallpaper index nibble |
| `[54]` | Menu hover row, taskbar tab hover, visible menu rows, focused title index |
| `[55–56]` | Panel glow / sharpen (`FieldDosViewport`) |
| `[57–58]` | Conventional memory KB, extended MB, DOS HUD height |
| `[59]` | HD free bytes |
| `[60–61]` | Compositor surface count, focused tab, outer W/H, stack revision, surface flags |

`packDataBus()` clears stale AOS bits on `[42]`, re-sets them from live shell state, delegates to `FieldAmouranthWm::packIntoBus()`, `FieldRtxThemes::packBus()`, and `FieldAmouranthDesktop::packDataBus()`, then calls `packChromeRam()` to mirror taskbar tabs, Start labels, folder view, search flyout, and per-app journal snapshots into guest RAM offsets documented in the header.

`SURFACE_RAM @ 0xB9000` stores per-window rects (stride 16) for the multi-window compositor; `FieldAmouranthWm::packSurfaceRam()` keeps this table current.

## GPU texture bindings (11–14)

Chrome art is not painted by the host SDL surface. It is sampled inside `x86.comp` (and shared `aos_chrome.inc`) at fixed descriptor slots:

| Binding | Texture | Host creator |
|---------|---------|--------------|
| 11 | Portrait (`ammoTex`) | `Pipeline::create_ammo_texture()` |
| 12 | Wallpaper (`aosWallTex`) | `Pipeline::set_aos_wallpaper(index)` |
| 13 | Start icons (`aosStartTex`) | `Pipeline::create_aos_start_texture()` |
| 14 | RTX font SDF (`rtxFontSdf`) | `Pipeline::create_rtx_font_sdf_texture()` |

`Pipeline::sync_aos_textures()` ensures start/ammo/font images exist, then uploads the wallpaper matching `FieldAmouranthOs::wallpaperIndex` when `shellChromeActive()`. `RayCanvas::updateDescriptorSet()` binds these views; `aosTextureBindDirty` forces rebinding after resize or hotswap promotion. Sync runs in the constructor, each `maybeUpdateCanvas()` dispatch prep, and after chrome descriptor patches.

## Program launch and execution

The `AppId` enum enumerates every launchable surface: `Shell`, `AmmoCode`, `Nes`, `Genesis`, `Snes`, `Browser`, `Doom`, `Vscodium`, `Monitor`, and setup variants. `FieldAmouranthLaunch` queues GUI apps; `FieldAmouranthExec::execPending()` drains the queue inside `Pipeline::dispatch_canvas()`.

| Control | Value | Meaning |
|---------|-------|---------|
| `ControlAmmoExec` | `1024` | Guest program execution active (shell vs. loaded app) |
| `ProgramsCanvasReady` | host bool | x86 pipeline promoted; emulators may tick |

`emuAdvancesFrames(AppId)` gates CHIPS emulator ticks: the focused panel must be visible, Start/Files menus closed, focused app must match, guest input pumping allowed, and no file dialog active. This prevents NES/SNES cores from advancing while chrome overlays steal focus.

Shutdown flows through `FieldAmouranthExitConfirm` and `FieldAmouranthShutdown::closeAllGuestApps()`.

## Module map

| Piece | Path | Role |
|-------|------|------|
| Core OS | `AmmoOS/core/FieldAmouranthOs.hpp` | Boot, tick, bus packing, hit zones, `AppId` |
| Launch / exec | `FieldAmouranthLaunch.hpp`, `FieldAmouranthExec.hpp` | Queue and run programs |
| Window manager | `AmmoOS/windowing/FieldWm*.hpp` | Compositor, input, dock, status bar |
| Desktop / menu | `FieldAmouranthDesktop.hpp`, `FieldAmouranthMenu.hpp` | Wallpaper, Start, taskbar tabs |
| FAT / drives | `AmmoOS/data/FieldAmmoFat.hpp`, `FieldDrives.hpp` | Guest filesystem |
| HUD RAM | `FieldAmouranthHudRam.hpp` | Fixed offsets for chrome strings |
| RTX Shell | `dos/FieldRtxShell.hpp` | Terminal shell inside die |
| Emulator facades | `FieldAmmoNes.hpp`, `FieldAmmoGenesis.hpp`, … | CHIPS integration |

## Operator workflow

```bash
./linux.sh run          # default path — boots Field Die + AmouranthOS
./linux.sh qa           # AOS/DOS acceptance harness
```

Windowed run proves: splash → RTX Shell tab → Start menu opens NES or Browser → taskbar tabs reflect `programs[]` → status block shows thermo lines from the same dispatch clock.

Environment knobs used in tests: `AMOURANTHRTX_AOS_TEST` forces chrome texture creation even during pipeline warm-up.

## Mastery tiers

**Beginner** — Run `./linux.sh run`, confirm `[AMOURANTHOS] RTX desktop` on stderr, open Start menu, launch one program, and verify the taskbar tab title matches guest RAM. If wallpaper or Start icons are black, check that dispatch is running (headless still dispatches; only present is skipped).

**Intermediate** — Trace one click: SDL event → `FieldAmouranthOs` hit zone → `packDataBus()` bit on `[42]` → next `FieldSocket` push constant → `x86.comp` chrome draw. Grep `sync_aos` and `aosWall` in logs when wallpaper index changes. Understand `ControlAmmoExec` (1024) separating shell chrome from guest execution.

**Expert** — Map full `AppId` dispatch through `FieldAmouranthLaunch::GuiApp` to `FieldAmmoExec` and emulator `tick()` paths. Correlate `ProgramsCanvasReady` with `mark_programs_canvas_ready()` and x86 hotswap promotion. Read `data_bus[54–61]` alongside `SURFACE_RAM` during multi-window resize. Internal warm-up may compile `aos_load.comp` SPIR-V in the background; operators always enter through `./linux.sh run`, not that compile artifact.

---

<p align="center"><img src="images/pages/08-06-ammoos.png" width="100%" alt="AmmoOS" /></p>

**Next:** [07-Emulators-CHIPS](07-Emulators-CHIPS)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.