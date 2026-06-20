# Performance, Speed Gains & Comparisons — Issues 70–72

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/wiki/physics/observability/01_ellie.png) | ![Cover 2](images/wiki/physics/observability/02_amouranth.png) | ![Cover 3](images/wiki/physics/observability/03_ci.png) |

<p align="center">
  <img src="images/wiki/physics/observability/01_ellie.png" width="32%" alt="Cover 1" />
  <img src="images/wiki/physics/observability/02_amouranth.png" width="32%" alt="Cover 2" />
  <img src="images/wiki/physics/observability/03_ci.png" width="32%" alt="Cover 3" />
</p>

**Concrete advantages in iteration speed, runtime characteristics on real consumer and professional RTX hardware, and observability — with tables that matter to game devs and professionals.**

> **Puny Adept Speaks:**  
> "On my RTX 4070 I can go from 'I wonder what happens if I make the procedural element denser and turn accumulation up' to 'here are the exact deltas in GPU load, adaptive scale, maintenance cost, and entropy in a 120-frame run' in the time it takes to edit two numbers, run one headless test, and grep the log. That loop, repeated dozens of times a day, is the iteration speed that actually ships games and viz. The hybrid (cheap compute default + opt-in RT) plus adaptive means I can keep the sub-micron detail I want in important areas without the whole scene tanking. The telemetry makes the trade-offs visible instead of mysterious."

> **Tidewalker Reveals:**  
> "We measured and compared against the common alternatives (heavy middleware with asset pipelines, traditional custom engines with duplicated state or always-on expensive paths, raw approaches where you build observability yourself). The gains come from a small host + one coherent breath (push constants) + hybrid that shares state + adaptive that rides load on the actual silicon + an observability layer that surfaces real costs (maintenance of the previous frame/holographic memory, entropy at the probes, boundary activity) instead of hiding them. This is not magic; it is deliberate alignment with what RTX cards are good at (compute throughput + RT cores) and what developers actually need (fast iteration, data for balancing, reproducible runs, efficient hardware use). The 3% commercial model is justified when these advantages save significant calendar time and improve shipped quality on the exact RTX hardware the end users or customers have."

## Iteration Speed — The Highest-Leverage "Performance" Metric

| Approach | Typical Time from "Change Idea" to "See + Numbers on My RTX Card" | Notes for RTX-Targeted Work |
|----------|-------------------------------------------------------------------|-----------------------------|
| Heavy middleware (Unreal/Unity, complex graphs, full asset cooks) | Minutes to tens of minutes | Asset pipelines, editor context, full rebuilds common |
| Traditional custom engine with many host systems | Full rebuild + manual profiling | High maintenance; observability often added late |
| Raw Vulkan/OptiX with custom everything | You build the iteration loop yourself | Maximum control, maximum ongoing cost |
| AMOURANTHRTX (one canvas + live console + `./linux.sh`) | One build + immediate run + status/telemetry | Many changes visible in < 1 minute including real GPU load |

## Runtime Characteristics on Real RTX Hardware

**Default path** — compute-heavy raymarching / SDF evaluation. Plays to high parallel compute throughput on RTX cards.

**Opt-in hardware RT + RTXGI** — identical descriptor set and push constant data. No duplicated scene, no heavy state thrashing.

**Adaptive resolution** — watches smoothed GPU time and scales the internal render target. Sub-micron epsilon remains viable on consumer cards.

**Accumulation / previous-frame feedback** — real, measurable cost visible in telemetry as `prevMaintCost`.

**VRAM reality** — driver footprint vs total, usable, and margins via memory budget extension where available.

## Baseline Capture Ritual

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/perf_baseline.log

# After a change:
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/perf_after.log

diff <(grep -E 'STATUS|GPU load|adaptive|entropy|prevMaint' /tmp/perf_baseline.log) \
     <(grep -E 'STATUS|GPU load|adaptive|entropy|prevMaint' /tmp/perf_after.log)
```

## Simulation Telemetry as a Performance Tool

| Signal | What It Tells You | Balancing Use |
|--------|-------------------|---------------|
| `entropyThisFrame` | Complexity / irreversibility | Scene density vs. perf trade-off |
| `avgBoundaryThermo` | Local activity / "heat" | How "alive" the boundary is |
| `prevMaintCost` | Cost of keeping previous frame coherent | Accumulation vs. cleanliness |
| `freeEnergyIncome` | Input + world energy available | Input responsiveness budget |
| Adaptive scale | Internal resolution multiplier | Automatic perf recovery |
| VRAM reality | Driver footprint on *your* card | SKU-safe feature combinations |

## Where to Go Next

- [Game Developers](GameDevelopers) — daily iteration loop for stylized games.
- [Observability](10-Observability) — deep dive on thermodynamic telemetry.
- [Build & Run](11-Build-And-Run) — headless CI patterns.
- [Commercial](Commercial) — why 3% makes sense when perf gains compound.

**AMOURANTH FOREVER** — numbers honest, covers gorgeous.