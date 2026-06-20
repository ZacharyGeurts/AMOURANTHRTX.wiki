# Legends — Every Cover Is a Whole Issue

**Presenter:** Full cast · [CAST_CARDS.md](md/meta/CAST_CARDS.md) · FCC archive wall persona indexing Issues 28–75 across twenty-two wiki pages.

---

## Overview

The AMOURANTHRTX wiki documents a hybrid Vulkan field computer through twenty-two presenter-cover pages. Each cover corresponds to a whole issue in the magazine lineage—packed homage art framing a technical topic, not a separate product release. Presenter illustrations are stylized homage; they are **not** commissioned likenesses and must not be OCR'd for API facts.

Legends are the narrative names assigned to issue arcs. Engine truth lives in markdown technical sections and repository headers. This page is the canonical index mapping legend names to wiki articles and mastery pages in the sidebar.

Archive lineage: `SG/memes/BigGrin/` · cover manifest: [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md) · cast energy panels: [ENERGY_IMAGES](md/meta/ENERGY_IMAGES.md).

## Main arc (Issues 28–30)

The three-issue magazine arc introduces the engine, the die, and the bus theology:

| Issue | Legend | Article | Mastery pages |
|-------|--------|---------|---------------|
| **28** | Tide Temple | [Article 28 — AMOURANTHRTX](Article-28-AMOURANTHRTX) | [Architecture](02-Architecture) · [Getting Started](01-Getting-Started) |
| **29** | Big Grin | [Article 29 — Field Die](Article-29-Field-Die) | [Field Die](04-Field-Die) |
| **30** | Rosa's Bus | [Article 30 — Friends](Article-30-Friends) | [Data Bus](05-Data-Bus) · [Field Fabric](03-Field-Fabric) |

### Issue 28 — Tide Temple

Recruitment cover for the engine itself. Legend name honors every `./linux.sh` banner—the compile hymn that builds icons, shaders, and the debug binary before `./linux.sh run` opens the Field Die. Technical spine: `Navigator/` + `AmmoOS/` + `dos/` through `Pipeline.hpp`.

### Issue 29 — Big Grin

Guest RAM on GPU; `C:\>` inside Vulkan. Legend name marks the moment the RTX-DOS shell answers inside the compute dispatch—the Big Grin HUD in `x86.comp` reading die state and `FieldSocket` push constants. Technical spine: 64 MiB SSBO, `FieldPlatform.hpp` memory map, `FieldDos::bootGuest()`.

### Issue 30 — Rosa's Bus

Phi · Thermo · Flow on the bus; Rosa memoriam; **Never -1**. Legend name encodes *humans at the wheel*—operator intent on the host, packed telemetry in `data_bus[64]`, execution in the die. Technical spine: `FieldLayer::pumpAll()`, analog overlays slots 16–23, thermo mirrors 24–28.

## Operate legend (Issues 31–36)

| Issue range | Wiki page | Presenter | Legend theme |
|-------------|-----------|-----------|--------------|
| 31–33 | [Getting Started](01-Getting-Started) · [Working with Grok](WorkingWithGrok) | Captain Ellie · QuarterJade | First boot discipline · header read order |
| 34–36 | [Glossary](12-Glossary) | Emiru | Vocabulary grounding |

## Architecture legend (Issues 37–45)

| Issue range | Wiki page | Presenter | Legend theme |
|-------------|-----------|-----------|--------------|
| 37–39 | [Architecture](02-Architecture) | Valkyrae | Thin host, fat GPU field |
| 40–42 | [Field Die](04-Field-Die) | Amouranth | 64 MiB die map |
| 43–45 | [Data Bus](05-Data-Bus) | Captain Ellie | 64 slots · slot 42 chrome |

## Subsystems legend (Issues 46–63)

| Issue range | Wiki page | Presenter | Legend theme |
|-------------|-----------|-----------|--------------|
| 46–48 | [AmmoOS](06-AmmoOS) | QTCinderella | Desktop shell bindings 11–14 |
| 49–51 | [Emulators (CHIPS)](07-Emulators-CHIPS) | Pokimane | Header-only silicon |
| 52–54 | [Canvas Shaders](08-Canvas-Shaders) | Cinna | `x86.comp` default canvas |
| 55–57 | [Field Fabric](03-Field-Fabric) | Brittt | Phi · Thermo · Flow |
| 58–60 | [Thermo Accountant](09-Thermo-Accountant) | Captain Ellie | Binding 2 entropy |
| 61–63 | [Observability](10-Observability) | Captain Ellie | grep STATUS at 3 AM |

## Professional legend (Issues 64–75)

| Issue range | Wiki page | Presenter | Legend theme |
|-------------|-----------|-----------|--------------|
| 64–66 | [Build & Run](11-Build-And-Run) | Maya | `./linux.sh` orchestration |
| 67–69 | [Game Developers](GameDevelopers) | Valkyrae | Daily iteration loop |
| 70–72 | [Performance](Performance) | Captain Ellie | GPU ms discipline |
| 73–75 | [Commercial Licensing](Commercial) | Amouranth | GPL / commercial dual license |

## Engine personas (code ↔ legend)

Two headers map to recurring engine personas across legends:

| Header | Presenter | Role |
|--------|-----------|------|
| `AMOURANTHRTX.hpp` | Amouranth | Vulkan host, `rtx()` fabric, extensions |
| `ELLIE.hpp` | Captain Ellie | `TotalTime`, `LOG_*_CAT`, THERMO_PINK diagnostics |

All other presenters introduce individual topics on their cover cards. Operator rule from [CAST_CARDS.md](md/meta/CAST_CARDS.md): presenters point at `./linux.sh` on the whiteboard—not internal shader names.

## How to use this index

1. Start from a cover that matches your concern (engine recruitment, die, bus, build, performance, licensing).
2. Read the **Article** page for magazine context and operator entry (`./linux.sh run`).
3. Follow **Mastery pages** for long technical prose with grep targets.
4. Return to [Home](Home) for credits and memoriam tables.

## Mastery tiers

**Beginner** — Navigate Issues 28–30 arc: engine → die → bus. Use sidebar order Operate → Architecture → Subsystems.

**Intermediate** — Map any wiki page number to its issue range via [Home](Home) twenty-two-page table. Cross-link legend names to header symbols without treating covers as API docs.

**Expert** — Use [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md) and [ENERGY_IMAGES](md/meta/ENERGY_IMAGES.md) for cover lineage; cite engine paths when legend narrative and implementation diverge.

---

<p align="center"><img src="images/pages/21-legends.png" width="100%" alt="Presenter card — Legends" /></p>

**Next:** [Memoriums](Memoriums) · [Home](Home)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.