# Game Developers — Issues 67–69

**Presenter: Valkyrae** · `Presenter` · FCC gaming blazer — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/18-gamedevelopers.png" width="100%" alt="Game Developers" /></p>

> *Ship daily — iterate cute, grep fierce.*

## Presenter · Grok

Iteration loop is `./linux.sh single` plus headless `MAX_FRAMES` batches on consumer RTX. One canvas (`x86.comp` default) carries AmouranthOS, CHIPS emulators, and guest RAM — you are not juggling separate engine and tool processes. Ship daily: compile shader → bounded run → grep logs → fix bus slot or layer pack.

## How we operate

```bash
./linux.sh single
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=240 ./build/bin/Linux/AMOURANTHRTX
```

Launch Doom: `AMOURANTHRTX_LAUNCH_DOOM=1` · NES accuracy: `AMOURANTHRTX_NES_ACCURACY=1`

## The stack

| Need | Path |
|------|------|
| Launch queue | `FieldAmouranthLaunch.hpp` |
| Exec | `FieldAmouranthExec.hpp` |
| Guest Doom | `FieldDoomGpu.hpp` |
| CHIPS | `FieldAmmoNes.hpp` etc. |

## Mastery

**Beginner** — Run `./linux.sh run`; insert cart from Start menu.

**Intermediate** — Use `RTX_PROBES` while tuning emulator gating.

**Expert** — `ProgramsCanvasReady` + `emuAdvancesFrames()` — cite both before blaming framebuffer stalls.

---

**Next:** [Performance](Performance)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
