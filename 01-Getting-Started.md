# Getting Started — Issues 31–33

**Presenter: Captain Ellie** · `ELLIE.hpp` · Military ops instructor — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/02-01-getting-started.png" width="100%" alt="Getting Started" /></p>

> *Debugger says: run the ritual, then read my logs.*

## Presenter · Grok

You clone one repo and run one script. The binary enters `navigator_main()` in `Navigator/Navigator.hpp`, constructs `RayCanvas`, and begins calling `maybeUpdateCanvas()` until SDL quits or `AMOURANTHRTX_MAX_FRAMES` ends the session. Default canvas is the Field Die (`x86.comp`), not a raymarch demo. Read `linux.sh` first — it is the build contract.

## How we operate

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh          # build (icons, shaders, CMake)
./linux.sh run      # build + launch
```

**First window:** `Pipeline::boot_x86_canvas()` shows `aos_load.comp`, then background-hotswaps to `x86.comp`. AmouranthOS desktop seeds after `FieldDos::bootGuest()` stages complete.

**Bounded CI:**

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX
```

| Env | Effect |
|-----|--------|
| `HEADLESS=1` | No window, no present |
| `MAX_FRAMES=N` | Exit after N dispatches |
| `SKIP_HOTSWAP=1` | Prebuilt SPIR-V only |
| `FIELD_DEBUG=1` | Field die HUD |
| `RTX_PROBES=1` | GPU timestamp probes |

## The stack

| Piece | Path |
|-------|------|
| Entry | `Navigator/main.cpp` → `navigator_main()` |
| Frame loop | `RayCanvas.hpp` → `maybeUpdateCanvas()` |
| Dispatch | `Pipeline.hpp` → `dispatch_canvas()` |
| Guest boot | `dos/FieldDos.hpp` → `bootGuest()` |
| Desktop | `AmmoOS/core/FieldAmouranthOs.hpp` |

## Mastery

**Beginner** — Run `./linux.sh run`. Wait for `aos_load`, then desktop or `C:\>`. Status block logs FPS, GPU ms, VRAM every ~5 s.

**Intermediate** — Use headless + `MAX_FRAMES` for reproducible runs. Grep `STATUS` and `THERMO` in stderr; do not OCR the cover art.

**Expert** — `boot_x86_canvas()` splits `sync_x86_compile_active` (instant shell) from `hotswap_compile_active` (background `x86` pipeline). `ProgramsCanvasReady` gates emulators until live `x86` replaces `aos_load`.

---

**Next:** [12-Glossary](12-Glossary) · [Professor Grok](WorkingWithGrok)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
