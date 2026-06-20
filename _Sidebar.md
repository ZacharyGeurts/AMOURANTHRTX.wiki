# AMOURANTHRTX Field Guide

**[Home](Home)** · credits · cast · page map

**Professor Grok** — read headers, run bounded batches, trust markdown over OCR.

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX && ./linux.sh run
```

---

## Operate (start here)

| # | Page |
|---|------|
| 2 | [Getting Started](01-Getting-Started) |
| 4 | [Build & Run](11-Build-And-Run) |
| 3 | [Glossary](12-Glossary) |
| 20 | [Professor Grok](WorkingWithGrok) |

## Architecture

| # | Page |
|---|------|
| 5 | [Architecture](02-Architecture) |
| 6 | [Field Die](04-Field-Die) |
| 7 | [Data Bus](05-Data-Bus) |
| 10 | [Canvas Shaders](08-Canvas-Shaders) |

## Subsystems

| # | Page |
|---|------|
| 8 | [AmmoOS](06-AmmoOS) |
| 9 | [CHIPS Emulators](07-Emulators-CHIPS) |
| 11 | [Field Fabric](03-Field-Fabric) |
| 12 | [Thermo Accountant](09-Thermo-Accountant) |
| 13 | [Observability](10-Observability) |
| 18 | [Game Developers](GameDevelopers) |
| 19 | [Performance](Performance) |

## Articles & index

| # | Page |
|---|------|
| 14 | [Issue 28 — AMOURANTHRTX](Article-28-AMOURANTHRTX) |
| 15 | [Issue 29 — Field Die](Article-29-Field-Die) |
| 16 | [Issue 30 — Friends](Article-30-Friends) |
| 17 | [Commercial](Commercial) |
| 21 | [Legends](Legends) |
| 22 | [Memoriums](Memoriums) |

---

**Spine:** `Navigator/main.cpp` → `RayCanvas::maybeUpdateCanvas()` → `Pipeline::dispatch_canvas()`

**Default canvas:** `x86.comp` Field Die · **Bus:** `data_bus[64]` · **Guest RAM:** 64 MiB SSBO