# Professor Grok — Issues 31–33

**Presenter:** QuarterJade · `Navigator/engine/Pipeline.hpp` · Medical research coat persona for header-first investigation order.

---

## Overview

Grok is a research assistant on the telemetry bus—not the driver. Human operators and Rosa's memoriam principle still steer: intent originates on the host through SDL input and window manager chrome; Grok helps interpret headers, logs, and wiki cross-links after you have reproducible evidence from a bounded run.

The Issues 31–33 cover frames medical research presentation for Professor Grok. The operational contract is simple: **markdown in this wiki and symbols in repository headers win over OCR on cover art.** When Grok (or any assistant) explains how the engine operates, answers must cite paths under `Navigator/engine/`, `AmmoOS/`, and `dos/`—not paraphrase presenter speech bubbles.

Point Grok at headers and logs. Do not ask it to invent `data_bus` slot layouts; grep `FieldLayer.hpp` and `FieldRtxFieldAbs.hpp` instead.

## Operator bootstrap (before asking Grok)

Establish a known-good session so Grok has log context to interpret:

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh run    # first interactive session with logs
```

Then capture bounded evidence for reproducible questions:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
grep -E 'STATUS|GPU|VRAM|entropy|THERMO|DISPATCH|CANVAS' run.log
```

Ask Grok to explain symbols you grep—not to invent slot layouts or env variable names absent from source.

## Header read order

Follow this sequence before diving into `Pipeline.hpp` cold. Each file answers a specific layer question:

| Order | File | Why read it |
|-------|------|-------------|
| 1 | `Navigator/Navigator.hpp` | Boot, env parsing, `navigator_main()` spine |
| 2 | `Navigator/engine/RayCanvas.hpp` | Per-frame orchestration, `maybeUpdateCanvas()` |
| 3 | `Navigator/engine/Pipeline.hpp` | `dispatch_canvas()`, `FieldSocket`, descriptor bindings |
| 4 | `Navigator/engine/FieldLayer.hpp` | Bus map, `pumpAll()`, layer registry |
| 5 | `AmmoOS/core/FieldAmouranthOs.hpp` | Desktop shell, `packDataBus()`, slot 42 chrome |
| 6 | `dos/FieldDos.hpp` | RTX-DOS guest boot, `guestRam()` pointer math |
| 7 | `Navigator/shaders/compute/x86.comp` | What the GPU actually executes each dispatch |

Supporting references:

| Concern | File |
|---------|------|
| Vulkan fabric | `Navigator/engine/AMOURANTHRTX.hpp` |
| Logging | `Navigator/engine/ELLIE.hpp` |
| Platform constants | `Navigator/engine/FieldPlatform.hpp` |
| Bus constants | `Navigator/engine/FieldRtxFieldAbs.hpp` |
| Options / flags | `Navigator/engine/OptionsMenu.hpp` |
| Thermo | `Navigator/engine/ThermoAccountant.hpp` (and related) |

## Wiki cross-link discipline

The sidebar groups pages by operator concern. Use Grok to navigate between wiki prose and headers:

1. **Operate** — [Getting Started](01-Getting-Started), [Glossary](12-Glossary), this page
2. **Architecture** — [Architecture](02-Architecture), [Field Die](04-Field-Die), [Data Bus](05-Data-Bus), [Canvas Shaders](08-Canvas-Shaders)
3. **Subsystems** — [AmmoOS](06-AmmoOS), [CHIPS](07-Emulators-CHIPS), [Field Fabric](03-Field-Fabric), [Thermo Accountant](09-Thermo-Accountant), [Observability](10-Observability), [Performance](Performance)

When Grok answers disagree with wiki tables, re-grep the cited header. When wiki tables disagree with headers, **headers win**—file an issue or update the wiki, do not trust stale markdown.

## Questions Grok should answer well

| Good question | Expected evidence |
|---------------|-------------------|
| "What does `ControlRtxDos` do?" | Cite `OptionsMenu.hpp` flag value and `dispatch_canvas()` branch |
| "Why is my emulator frozen?" | Check `ProgramsCanvasReady` and `emuAdvancesFrames()` in `Pipeline.hpp` |
| "What is slot 42?" | Cite `FieldAmouranthOs.hpp` chrome bits and `FieldLayer::BusMap` |
| "How do I run headless?" | Cite `navigator_main()` env parsing; wiki [Getting Started](01-Getting-Started) table |

## Questions Grok should refuse or defer

| Bad question | Why |
|--------------|-----|
| "What slot should I use for my feature?" | Inventing bus layout—grep `FieldRtxFieldAbs.hpp` |
| "What does the cover say about licensing?" | OCR on art—read repository `LICENSE` |
| "Is this an official likeness?" | Presenter cards are homage—see [CAST_CARDS.md](md/meta/CAST_CARDS.md) |
| "What env var enables X?" | Must match exact name in `Navigator.hpp` or subsystem header |

## Layout version gate

`FIELD_LAYOUT_VERSION` (**5**) in `Pipeline.hpp` must match shader struct layouts in `x86.comp`. When Grok describes bus or push-constant semantics, cross-link against this version. Changing layouts without bumping the version risks silent misalignment between host and GPU.

## Mastery tiers

**Beginner** — Use wiki sidebar mastery tiers. Start Operate → Architecture → Subsystems. Run `./linux.sh run` once before asking Grok anything about runtime behavior.

**Intermediate** — Cross-link Grok answers against `FIELD_LAYOUT_VERSION` and env tables on each wiki page. Provide `run.log` excerpts when asking about dispatch staging or thermo mirrors.

**Expert** — Grok should cite `FieldRtxFieldAbs.hpp` constants and reproduce headless numbers from your `MAX_FRAMES` batch—not paraphrase marketing. Use Grok to accelerate grep interpretation, not to replace header reading on integration changes.

---

<p align="center"><img src="images/pages/20-workingwithgrok.png" width="100%" alt="Presenter card — Working with Grok" /></p>

**Next:** [Home](Home) · [01-Getting-Started](01-Getting-Started)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.