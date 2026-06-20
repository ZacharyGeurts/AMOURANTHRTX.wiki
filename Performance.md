# Performance — Issues 70–72

**Presenter: Captain Ellie** · `ELLIE.hpp` · Military metrics officer — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/19-performance.png" width="100%" alt="Performance" /></p>

> *ELLIE probes don't lie, sweetheart.*

## Presenter · Grok

Measure performance from logs and probes — not vibes. `RayCanvas` logs FPS, GPU ms, and VRAM via `Memory::measureReality` every ~5 s. `AMOURANTHRTX_RTX_PROBES=1` enables timestamp and pipeline stats. Sub-micron adaptive paths live in classic canvas FCC guards; Field Die cost is mostly `x86.comp` dispatch + guest pump.

## How we operate

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=300 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee perf.log
```

Compare runs with fixed `MAX_FRAMES` and same `BENCH_W`/`BENCH_H` if set.

## The stack

| Signal | Source |
|--------|--------|
| Frame time | Status block / `TotalTime` |
| GPU load | `GPUFabric` summary |
| Probes | `Pipeline::RTXProbe` |
| Guest CPU | `FieldX86Emu::hostCyclesLastFrame()` → bus slot 1 |

## Mastery

**Beginner** — Read GPU ms in status block before tuning options.

**Intermediate** — Headless batches for A/B shader changes; `./linux.sh single` for iteration.

**Expert** — Correlate probe ring with thermo accountant steps; watch for global frame collapse when disabling FCC guards on classic path.

---

**Next:** [Commercial](Commercial)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
