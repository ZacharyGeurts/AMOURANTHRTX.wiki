# Observability — Issues 61–63

**Presenter: Captain Ellie** · `ELLIE.hpp` · Military hawk-eye — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/13-10-observability.png" width="100%" alt="Observability" /></p>

> *Amazing debugger on duty — 3 AM approved.*

## Presenter · Grok

Observability is hawk-eye discipline: structured `ELLIE` categories, GPU probes, and grep-friendly stderr. Captain Ellie is the metaphor for the status block — same hard numbers at 3 AM with `HEADLESS=1`. Do not trust cover-art OCR; trust logs.

## How we operate

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log

grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' run.log
```

| Tool | Env |
|------|-----|
| GPU timestamps | `RTX_PROBES=1` |
| HDR dump | `SNAP_OUT` / `SNAP_FRAME` |
| NES FB dump | `NES_FB_SNAP` |
| QA harness | `./linux.sh qa` |

`install_apocalypse_handler()` in `navigator_main` catches fatal signals with context.

## The stack

| Piece | Path |
|-------|------|
| Logging | `ELLIE.hpp` |
| Probes | `Pipeline::RTXProbe` |
| VRAM | `Memory::measureReality` |
| AOS tests | `FieldAosTest.hpp` env drivers |

## Mastery

**Beginner** — Watch status block in windowed run; learn three grep patterns.

**Intermediate** — HEADLESS + MAX_FRAMES for CI; RTX_PROBES for GPU ms breakdown.

**Expert** — Correlate probe buffer with accountant + bus mirrors; `FieldRuntimeInfo` for CI mirrors.

---

**Next:** [Performance](Performance)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
