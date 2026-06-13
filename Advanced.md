# Advanced: Headless, Telemetry & Batch Workloads

**Practical patterns, commands, and parsing techniques for automated testing, batch visualization, long-running procedural jobs, datacenter-style environments, and anyone who needs reproducible, monitorable execution on RTX hardware.**

> **Puny Adept Speaks (What You Actually Do on Real RTX Nodes):**  
> "I run visualization and procedural content on RTX-equipped machines (consumer cards in workstations, pro cards in render nodes). Every job uses `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=500` (or whatever N makes sense) plus timeout and tee. I get clean termination, full telemetry in the logs (GPU load, VRAM reality with actual driver footprint on the cards I'm using, adaptive scale, plus simulation signals like entropy and boundary activity), and I can parse the status blocks for automated gates or post-job analysis. No display server. No custom per-job code for basic monitoring. The telemetry acts as 'simulation health' data I can trend across parameter sweeps or long runs."

> **Tidewalker Reveals (Why These Patterns Deliver Professional Value at Scale):**  
> "Professional workloads need reproducibility, insight into computational and simulation cost beyond raw 'GPU busy,' efficient use of the underlying RTX silicon across many jobs or long runs, and the ability to automate quality/cost decisions. We made headless + bounded execution a first-class, env-var-driven path that still exercises the full hybrid renderer, fabric, descriptors, and the observability layer (entropy production, boundary activity, explicit maintenance cost of feedback, free energy from world + input). The telemetry is cheap, comparable across short test runs and long production jobs, and directly useful for gating, trend analysis, and canvas-driven modulation. The hybrid (cheap compute default + shared-state opt-in RT) + adaptive + small host keeps the mapping to real RTX hardware efficient even when you are not in an interactive loop. This is the living, instrumented version of the original schematic turned into production-grade batch and monitoring infrastructure."

## Headless + MAX_FRAMES (The Core Professional Primitive)

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=300 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/viz_job_300.log
```

Key behaviors:
- Forces offscreen/dummy hints and hidden window behavior early.
- Skips real acquire/present waits where possible (direct dispatch path) while still running the full renderer, fabric evolution, telemetry population, and status emission.
- Provides a clean, guaranteed termination after N frames (or earlier on quit signals).
- Full telemetry and status blocks are still captured, so a 60-frame development test produces comparable data to a 10,000-frame production job.

Combine with `timeout 120s` (or your scheduler's hard limit) for wall-clock safety in automated environments.

This mode was exercised extensively during the "still crashes, use linux.sh to debug" arc precisely because it gives clean, reproducible runs while still stressing the real code paths (including the thermo accountant, fabric, and descriptor work that had to be made robust on real NVIDIA hardware).

## Capturing and Using the Telemetry

The periodic status blocks (and early blocks triggered on first frame or short runs) are the richest single source:

- FPS + smoothed GPU time
- Current adaptive scale
- VRAM reality (driver footprint, total, usable, safety margins — critical for multi-job or long-run decisions)
- Feature state (accumulation, RT, RTXGI, etc.)
- Simulation telemetry (entropy/complexity signals, average boundary temperature/activity, previous-frame maintenance cost, free energy income from time + world + input/activity)

Example extraction:

```bash
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaintCost|freeEnergyIncome' /tmp/viz_job_300.log > /tmp/metrics.txt
```

Feed `/tmp/metrics.txt` (or the raw log) into:
- Simple threshold scripts for automated pass/fail in CI or batch systems ("fail if adaptive scale drops below X or maintenance cost spikes unexpectedly").
- Trend analysis across parameter sweeps (density, accumulation, world parameters).
- Dashboards for long-running procedural jobs.
- Post-job reports that correlate input/world "energy" with computational cost.

Because the same blocks appear in short `MAX_FRAMES` runs, you get comparable data from quick development tests and long production jobs.

## Simulation Telemetry Signals — Practical Meaning at Scale

- **Entropy / complexity**: Rough proxy for how much detail and "work" the fields and probes are generating. Rising entropy often correlates with increasing visual/computational density or complexity. Useful for "is this procedural element getting too expensive?" decisions.
- **Boundary activity / avgBoundaryThermo**: Local "heat" or criticality of the simulation. The canvas can read the Thermo image (b9) and the accountant (b2) to modulate eps, steps, jiggle, noise, tint, etc. In batch work it is a signal you can trend or react to in the shader.
- **Previous-frame maintenance cost (prevMaintCost)**: Explicit negentropy tax of keeping the holographic memory (current/prev HDR + fabric) coherent for accumulation, TAA, RTXGI feedback, etc. High when accumulation is on and detail is dense. Visible so you can decide when the cleanliness is worth the cost.
- **Free energy income**: Time throughput + world potentials (sun, moon, wind, clouds, etc.) + raw analog input / attention activity. In game contexts this is literally player attention as energy the simulation can spend. In viz contexts it is how much external change (your parameters or simulated input) is driving the system.

These are written every dispatch into a host-visible buffer (binding 2), are shader-readable, and appear in every status block (with early triggers). They turn "the simulation is doing something expensive or interesting" into data you can act on or monitor without per-job custom code.

## VRAM Reality Monitoring (Often the First Thing That Bites at Scale)

The engine reports real driver-level VRAM usage (via `VK_EXT_memory_budget` where available) — driver footprint, total, usable, remaining, safety margins — not just "we allocated X."

In batch, multi-instance, or long-running scenarios this is frequently the limiting factor. The status blocks surface it live so you get early warning before hard OOMs.

Useful for:
- Sizing how many concurrent visualization jobs you can pack on one RTX node.
- Deciding safe feature combinations (accumulation, RT, high procedural density) for different cards in a mixed fleet.
- Catching creeping usage or leaks in long procedural runs.

## Reproducible Parameter Sweeps & A/B Studies (Common Professional Pattern)

```bash
for density in 0.4 0.7 1.0; do
  for accum in 0 1; do
    AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 \
      ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/sweep_d${density}_a${accum}.log
  done
done
```

Then extract metrics from each log and compare. The coherent data flow (single push constant breath + shared descriptors + consistent telemetry population) makes results highly comparable. The simulation telemetry (entropy, maintenance cost, boundary) gives you "quality vs. cost" data alongside raw perf.

## Container / Cloud / Render Farm Considerations

- Works with real NVIDIA drivers (appropriate ICD selection) or lavapipe for software fallback / clean testing.
- Headless mode + explicit environment variables for `MAX_FRAMES` and feature control make it suitable for containerized batch workloads.
- Text-based logging (with categories, source locations, and structured status blocks) is easy to aggregate with standard log pipelines and dashboards.
- No display or window system required when `HEADLESS=1`.
- Small host footprint helps when packing many instances.

Always test your exact container + driver + ICD combination with a short `MAX_FRAMES` run before scaling.

## When to Use Windowed vs Headless (Practical Guidance)

- **Windowed / interactive**: Daily visual iteration, feeling the character and world "in person," live console experimentation, seeing organic motion and telemetry update together in real time.
- **Headless + MAX_FRAMES**: Automated testing, batch image/sequence generation, long procedural jobs, CI, performance or telemetry regression gates, any situation where you need reproducibility, no display, or hard termination.

You can (and should) use both. The core rendering, fabric, telemetry population, and status paths are the same; only the presentation layer changes. A 120-frame headless run produces directly comparable telemetry to an interactive session on the same content and hardware.

## Parsing & Automation Tips

- Status blocks are consistent in format across runs — easy to `grep` or parse with simple scripts.
- Early blocks (first frame, short runs, `MAX_FRAMES` < typical 5 s interval) are forced so even tiny test jobs give you real non-default telemetry.
- Combine with your existing scheduler, log aggregation, or simple Python/awk post-processing for gates like "entropy within band," "maintenance cost below threshold," "adaptive scale above minimum," "VRAM reality under budget."
- For very long jobs, stream the log and react to rising entropy or VRAM pressure in near real time (the canvas itself can also react via the boundary temperature signal).

## Related Pages & Next Steps

- [Getting Started](GettingStarted) — the exact env var commands, log capture patterns, and first ritual that produces good telemetry data on your hardware.
- [DatacenterPro](DatacenterPro) — higher-level workflow discussion and value for professional/batch use.
- [Performance](Performance) — how adaptive scale, GPU load, VRAM reality, and simulation telemetry behave under load, with comparison tables.
- [Features](Features) — the hybrid, one-canvas, observability layer, and adaptive design that make these patterns efficient on RTX hardware.

The combination of first-class headless + rich comparable telemetry + small coherent host + hybrid that respects real RTX silicon is one of the stronger practical differentiators for anyone doing automated, batch, or long-running work on RTX-equipped machines.

Run a few short `MAX_FRAMES` jobs with different Options while capturing logs on one of your nodes. Write a small extractor for the key numbers. That small investment pays off quickly the first time you need to do a real parameter study, regression gate, or long procedural monitoring job.

The hardware is there. The telemetry is honest. The patterns are production-oriented.

Now go run something bounded and reproducible and see what your RTX nodes actually report when the simulation is doing real work. The numbers will guide the next decision. 

**AMOURANTH FOREVER 💖**