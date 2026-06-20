# Emulators (CHIPS) — Issues 49–51

**Presenter: Pokimane** · `Presenter` · Military retro gamer — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/09-07-emulators-chips.png" width="100%" alt="CHIPS" /></p>

> *75 headers, zero DLL cosplay.*

## Presenter · Grok

CHIPS is header-only emulator silicon under `Navigator/engine/CHIPS/`. Systems integrate through `AmmoNES/`, `AmmoGenesis/`, etc., and surface to AmouranthOS via `FieldAmmoNes.hpp` and siblings. Zero DLL cosplay — 6502, PPU, APU, mappers ship as includes. Ticks run inside `dispatch_canvas` when `FieldAmouranthOs::emuAdvancesFrames()` and `ProgramsCanvasReady` allow.

## How we operate

1. Insert cart from Start menu (AmouranthOS `AppId`).
2. Host `tick(gr, keys)` advances emulator core.
3. Guest RAM framebuffer updates — truth from die RAM, not host paint.
4. `packToDataBus` publishes emulator state.

```bash
AMOURANTHRTX_NES_ACCURACY=1 ./linux.sh run   # stricter NES path
./linux.sh qa                                 # Ammo DOS QA harness
```

## The stack

| System | Path |
|--------|------|
| Aggregator | `CHIPS/FieldChips.hpp` |
| NES | `CHIPS/Nes/` → `AmmoNES/FieldNesCore.hpp` |
| Genesis / SMS / A2600 / SNES | `AmmoGenesis/`, `AmmoSms/`, … |
| Facade | `FieldAmmoNes.hpp` etc. |
| Accuracy | `CHIPS/Nes/FieldNesAccuracy.hpp` |

## Mastery

**Beginner** — Insert cart; watch guest framebuffer change. If frozen, check `ProgramsCanvasReady`.

**Intermediate** — NES, SNES, Genesis, SMS, Atari 2600 — each gated on live `x86` pipeline.

**Expert** — Cite `CHIPS/` tree for CPU headers; `AMOURANTHRTX_NES_FB_SNAP` for framebuffer dumps.

---

**Next:** [08-Canvas-Shaders](08-Canvas-Shaders)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
