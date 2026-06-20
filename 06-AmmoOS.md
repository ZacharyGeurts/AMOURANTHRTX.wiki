# AmmoOS — Issues 46–48

**Presenter: QTCinderella** · `Presenter` · Medical nurse desktop — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/08-06-ammoos.png" width="100%" alt="AmmoOS" /></p>

> *Start menu true — sync textures first.*

## Presenter · Grok

AmouranthOS is the RTX window manager over guest VGA — taskbar, Start menu, wallpaper, and program launcher inside the Field Die. `FieldAmouranthOs::boot()` runs after `RayCanvas` construction; chrome textures bind at slots 11–14 in `x86.comp`. Desktop state publishes back through `packDataBus()` so the GPU compositor and host agree.

## How we operate

```
FieldAmouranthOs::boot()
  → seed chrome RAM / registry / journal
  → queue RTX Shell or desktop
  → each frame: tick() + packDataBus() + sync_aos_textures()
```

| Binding | Texture |
|---------|---------|
| 11 | Portrait (`ammoTex`) |
| 12 | Wallpaper (`aosWallTex`) |
| 13 | Start icons (`aosStartTex`) |
| 14 | RTX font SDF (`rtxFontSdf`) |

Launch path: `FieldAmouranthLaunch` → `FieldAmouranthExec::execPending()`. Shutdown: `FieldAmouranthExitConfirm`.

## The stack

| Piece | Path |
|-------|------|
| Core | `AmmoOS/core/FieldAmouranthOs.hpp` |
| WM | `AmmoOS/windowing/FieldAmouranthWm.hpp` |
| FAT | `AmmoOS/data/FieldAmmoFat.hpp` |
| HUD RAM | `FieldAmouranthHudRam` offsets |
| Shell | `dos/FieldRtxShell.hpp` |

## Mastery

**Beginner** — Boot proves chrome: splash → desktop → status block. Start menu opens programs.

**Intermediate** — `ControlAmmoExec` (1024) separates shell from guest program execution. Grep texture sync before blaming the emblem art.

**Expert** — `AppId` dispatch (NES, Doom, Browser, Monaco, …); `emuAdvancesFrames()` gates CHIPS ticks with `ProgramsCanvasReady`.

---

**Next:** [07-Emulators-CHIPS](07-Emulators-CHIPS)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
