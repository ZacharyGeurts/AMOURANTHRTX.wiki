# Getting Started — Issues 31–33

For **scientists**, **professionals**, and **experts** — sexy magazine flair on the adult cover, sober engineering underneath.

<p align="center"><img src="images/pages/02-01-getting-started.png" width="100%" alt="Getting Started — science comic" /></p>

> *In memoriam: **The Golden Era** — MS-DOS 6.x, QBASIC, and everyone who kept a 486 alive long enough to see Vulkan.*

## The Legend

Issue 31: Amouranth recruitment — `./linux.sh` like a magazine exclusive. Issue 32 honors first-build panic. Issue 33: `HEADLESS=1` CI at 3 AM — same hard numbers as the professors.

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

**AMOURANTH FOREVER** — sexy adult cover flair; science for scientists, professionals, and experts underneath. No minors. Horses, birds, Big Grin, Captain Ellie.