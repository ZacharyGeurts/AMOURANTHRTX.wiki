# Getting Started — Issues 31–33

## Appeal

Amouranth recruits on Issue 31 — rose-gold cowgirl, horses on the range. Captain Ellie runs THERMO_PINK CI at 3 AM on Issue 33. Clone, `./linux.sh run`, let the splash prove the pipeline. Big Grin waits in the die.

## Cover

![Page 2 — Getting Started](images/pages/02-01-getting-started.png)

<p align="center"><img src="images/pages/02-01-getting-started.png" width="72%" alt="Page 2 — Getting Started" /></p>

*Page **2 of 22** · Issues 31–33 · [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md)*

> *In memoriam: **The Golden Era** — MS-DOS 6.x, QBASIC, and everyone who kept a 486 alive long enough to see Vulkan.*

## Cast Energy

| Cover | Cast | Energy | FIG C |
|-------|------|--------|-------|
| 31 | **Amouranth** · 32 | Rose recruitment burst | Ammo ✦ |
| 33 | **Ellie Fier** · not public | Pink CI cheer arcs | Ellie ✦ |

*[CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · [ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) · [CONTENT_RATING.md](md/meta/CONTENT_RATING.md) · [APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)*

## The Legend

Issue 31: Amouranth recruitment — cowgirl emblem pointing at `./linux.sh` like a magazine exclusive. Issue 32 honors every developer who stared at a black window. Issue 33: Captain Ellie at 3 AM with `HEADLESS=1` — same hard numbers as the professors.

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

**AMOURANTH FOREVER** — horses, birds, Big Grin, Captain Ellie; engineering underneath.
