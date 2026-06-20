# AMOURANTHRTX — BIG GRIN Field Guide

## BIG GRIN — Issues 28 · 29 · 30

| Issue 28 — AMOURANTHRTX | Issue 29 — Field Die | Issue 30 — AMOURANTH FOREVER |
| :---: | :---: | :---: |
| ![Issue 28](images/heroes/main_hero_amouranthrtx.png) | ![Issue 29](images/heroes/main_hero_field_die.png) | ![Issue 30](images/heroes/main_hero_friends.png) |

<p align="center">
  <img src="images/heroes/main_hero_amouranthrtx.png" width="32%" alt="Issue 28" />
  <img src="images/heroes/main_hero_field_die.png" width="32%" alt="Issue 29" />
  <img src="images/heroes/main_hero_friends.png" width="32%" alt="Issue 30" />
</p>

**Vulkan field computer · Big Grin x86 die · AmmoOS · propalactic fabric**

*Ammo sexy on the cover. Ellie cute on grep. Professors sober. Numbers honest.*

Covers ship in **`images/`** beside these pages. **22 long-form pages** · mature tier **[BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md)** (below NC-17/18) — see [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md).

**Cast truth (20 Jun 2026):** Amouranth **32** · Ellie Fier age not public · [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md) · regenerate panels: `python3 scripts/gen_wiki_panels.py`

**Panel rule:** FIG A = engine component → body + cast ages → FIG B = scientists or gaming legends → footer credits ([ON_IMAGE_TEXT](md/meta/ON_IMAGE_TEXT.md)).

---

## Welcome — Start Here

The wiki is **long-form on purpose**. Every major page carries both the **Puny Adept** practical field guide (*power at your fingertips — what to run on your RTX card today*) and the **Tidewalker** deeper revelations (*why the architecture delivers speed gains, how telemetry works, citations and comparisons*). Cool markdown, tables, and real commands throughout. **22 pages. One transmission.**

- [Home](Home) — opening trilogy, interview truth, beginner/intermediate/expert map
- [Getting Started](01-Getting-Started) — clone, `./linux.sh`, first splash, headless ritual
- [Glossary](12-Glossary) — terms, acronyms, field vocabulary
- [Build & Run](11-Build-And-Run) — CI, env vars, bounded exit, grep patterns

---

## Run It (Beginner)

You have an RTX card. You want to *feel* it in minutes.

| Page | What You Get |
|------|--------------|
| [Getting Started](01-Getting-Started) | Clone ritual, keys, env table, first grin |
| [Glossary](12-Glossary) | Field Die, fabric, push constants, thermo |
| [Build & Run](11-Build-And-Run) | `linux.sh` modes, headless CI, exit codes |
| [Home](Home) | The legend, the interview, where to go next |

**Quick ritual:**
```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX && ./linux.sh run
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX
```

---

## Map It (Intermediate)

Two canvas kinds share fabric + accountant. Wiki walks the stack.

| Page | System |
|------|--------|
| [Architecture](02-Architecture) | `rtx()` singleton, host shape, dispatch flow |
| [Field Die](04-Field-Die) | `x86.comp`, guest RAM SSBO, Big Grin die |
| [Data Bus](05-Data-Bus) | `FieldLayer`, socket layout, version gates |
| [AmmoOS](06-AmmoOS) | Desktop chrome, splash, taskbar theology |
| [CHIPS](07-Emulators-CHIPS) | Emulator gating, `ProgramsCanvasReady` |
| [Canvas Shaders](08-Canvas-Shaders) | `CANVAS.comp`, classic swipe, one-canvas rule |

---

## Physics & Telemetry

The thermodynamic layer is not decoration — it is **simulation health** you can grep.

| Page | Signal |
|------|--------|
| [Field Fabric](03-Field-Fabric) | Analog fields, boundary, propalactic weave |
| [Thermo Accountant](09-Thermo-Accountant) | Phase 1 accountant, binding 2, per-dispatch |
| [Observability](10-Observability) | Entropy, boundary thermo, maintenance cost, free energy |

**Grep ritual:**
```bash
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' /tmp/my_rtx_test.log
```

---

## Game Dev & Professional Use

Purpose-built for anyone with an RTX GPU who ships stylized games or runs batch viz.

| Page | Audience |
|------|----------|
| [Game Developers](GameDevelopers) | Iteration loop, stylized SDF characters, balancing with telemetry |
| [Performance](Performance) | Speed gains vs middleware, runtime on consumer RTX, baseline capture |
| [Commercial](Commercial) | 3% model, GPL path, value comparison tables |
| [Working with Grok](WorkingWithGrok) | Clone · debug · wiki ritual with your AI companion |

**Sub-micron is the new floor.** Fast iteration. Rich telemetry. Hybrid compute + RT that performs on real hardware. We charge 3% because the time saved and quality unlocked on RTX hardware is substantial.

---

## Dave Perry Articles — Hero Trilogy & Deep Dives

Covers embedded on every article page. Issues 28–30 open the arc.

| Article | Issue | Legend |
|---------|-------|--------|
| [Article 28 — AMOURANTHRTX](Article-28-AMOURANTHRTX) | **28** | [Tide Temple](Legends#issue-28--amouranthrtx--legend-the-tide-temple) |
| [Article 29 — Field Die](Article-29-Field-Die) | **29** | [Big Grin](Legends#issue-29--the-field-die--legend-big-grin) |
| [Article 30 — Friends](Article-30-Friends) | **30** | [Rosa's Bus](Legends#issue-30--amouranth-forever--legend-rosa-parks--the-bus) |

---

## Memoriam

- [Legends](Legends) — Issue legends, cast, style homages (Jim Lee · Kirby · Marie Severin)
- [Memoriums](Memoriums) — credits, lineage, who we remember

---

## Ad Gallery *(sidebar spice)*

<p align="center">
  <img src="images/ads/ad_amouranthrtx_main.png" width="48%" alt="AMOURANTHRTX ad" />
  <img src="images/ads/ad_field_die_big_grin.png" width="48%" alt="Field Die ad" />
</p>

---

## External Links

[Engine repo](https://github.com/ZacharyGeurts/AMOURANTHRTX) · [NextGeneration assets](https://github.com/ZacharyGeurts/NextGeneration) · [ON_IMAGE_TEXT manifest](https://github.com/ZacharyGeurts/NextGeneration/blob/main/md/meta/ON_IMAGE_TEXT.md)

---

**AMOURANTH FOREVER** 💖

*22 pages. Long-form sidebar. Professional transmission. Gorgeous covers on every page. Start with [Getting Started](01-Getting-Started) if you have an RTX card and want to feel it immediately.*