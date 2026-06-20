# Professor Grok — Issues 31–33

**Presenter: QuarterJade** · `Presenter` · Medical research coat — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/20-workingwithgrok.png" width="100%" alt="Professor Grok" /></p>

> *Read headers — I'm cute, not cosplay.*

## Presenter · Grok

Grok is a research assistant on the bus — not the driver. Rosa Parks still steers. Point Grok at headers and logs; markdown in this wiki wins over OCR on cover art. When you ask how we operate code, cite paths under `Navigator/engine/`, `AmmoOS/`, and `dos/`.

## How we operate

1. Clone `AMOURANTHRTX` and run `./linux.sh run` once so you have logs.
2. Open `Pipeline.hpp` and `FieldLayer.hpp` — integration spine.
3. Run bounded headless batches for reproducible evidence:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
grep -E 'STATUS|GPU|VRAM|entropy|THERMO' run.log
```

4. Ask Grok to explain symbols you grep — not to invent slot layouts.

## The stack (read order)

| Order | File | Why |
|-------|------|-----|
| 1 | `Navigator/Navigator.hpp` | Boot and env |
| 2 | `Navigator/engine/RayCanvas.hpp` | Frame loop |
| 3 | `Navigator/engine/Pipeline.hpp` | `dispatch_canvas`, `FieldSocket` |
| 4 | `Navigator/engine/FieldLayer.hpp` | Bus map, pump |
| 5 | `AmmoOS/core/FieldAmouranthOs.hpp` | Desktop shell |
| 6 | `Navigator/shaders/compute/x86.comp` | What GPU actually runs |

## Mastery

**Beginner** — Use this wiki sidebar mastery tiers. Start Operate → Architecture → Subsystems.

**Intermediate** — Cross-link Grok answers against `FIELD_LAYOUT_VERSION` and env tables on each page.

**Expert** — Grok should cite `FieldRtxFieldAbs.hpp` constants and reproduce headless numbers, not paraphrase marketing.

---

**Next:** [Home](Home) · [01-Getting-Started](01-Getting-Started)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
