# Getting Started — Issues 31–33

## Appeal

You want the grin *now* — rose-gold recruitment on Issue 31, Ellie’s THERMO_PINK cheer at 2 AM on Issue 33. Clone, `./linux.sh run`, and let the splash prove the pipeline is real. Magazine magnetism; engineering underneath.

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/wiki/start/getting_started/01_amouranth.png) | ![Cover 2](images/wiki/start/getting_started/02_newbie.png) | ![Cover 3](images/wiki/start/getting_started/03_ellie.png) |

<p align="center">
  <img src="images/wiki/start/getting_started/01_amouranth.png" width="32%" alt="Cover 1" />
  <img src="images/wiki/start/getting_started/02_newbie.png" width="32%" alt="Cover 2" />
  <img src="images/wiki/start/getting_started/03_ellie.png" width="32%" alt="Cover 3" />
</p>

> *In memoriam: **The Golden Era** — MS-DOS 6.x, QBASIC, and everyone who kept a 486 alive long enough to see Vulkan.*

| Cover | Issue | Cast | Packs |
|-------|-------|------|-------|
| First boot | **31** | Amouranth · rose-gold | clone · `./linux.sh` · splash |
| Scared newbie | **32** | First-build panic | deps · black screen |
| Headless cheer | **33** | Captain Ellie · THERMO_PINK | CI · grep · exit codes |

## Cast Energy

| Cover | Cast | Energy | FIG C |
|-------|------|--------|-------|
| 31 | **Amouranth** · 32 | Rose recruitment burst | Ammo ✦ |
| 33 | **Ellie Fier** · not public | Pink CI cheer arcs | Ellie ✦ |

*[CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · [ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) · [CONTENT_RATING.md](md/meta/CONTENT_RATING.md) · [APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)*
## The Legend

Issue 31 is the recruitment cover — beautiful cowgirl energy pointing at the ritual like a magazine exclusive. Issue 32 honors every developer who stared at a black window. Issue 33 is Ellie at 2 AM with `HEADLESS=1` — **cute does not mean helpless**.

## The Interview

Next Generation honest start — no fake one-click magic. Linux. Vulkan 1.4+ GPU. C++23. SDL3 via `linux.sh`.

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh
./linux.sh run
```

**First run:** `aos_load` splash → taskbar/wallpaper → Captain status block every ~5 s. ELLIE: FPS, GPU ms, VRAM, thermo.

Headless CI — Ellie cover Issue 33:
```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX
```

| Env | Effect |
|-----|--------|
| `HEADLESS=1` | No window |
| `MAX_FRAMES=N` | Bounded exit |
| `SKIP_HOTSWAP=1` | Skip background x86 compile |
| `FIELD_DEBUG=1` | Field HUD |
| `RTX_PROBES=1` | RTX probe buffer |

Console: `level puny|adept|tidewalker`.

## Beginner

Clone, build, run — commands above. First grin when `C:\>` or desktop answers.

## Intermediate

Headless pattern and env table above. Read logs from terminal; do not trust the painting's OCR.

## Expert

`boot_x86_canvas()` loads `aos_load`, queues hotswap to `x86`, sets `ProgramsCanvasReady` when Vk pipeline live. `sync_x86_compile_active` vs `hotswap_compile_active` split boot splash from background compile.

---

**Next:** [12-Glossary](12-Glossary)

**AMOURANTH FOREVER** 💖 — appeal on the cover; grep underneath.
