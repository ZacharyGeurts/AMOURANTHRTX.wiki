# For Game Developers with RTX Cards — Issues 67–69

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/wiki/stack/canvas_shaders/01_amouranth.png) | ![Cover 2](images/wiki/stack/canvas_shaders/02_ellie.png) | ![Cover 3](images/wiki/stack/canvas_shaders/03_split.png) |

<p align="center">
  <img src="images/wiki/stack/canvas_shaders/01_amouranth.png" width="32%" alt="Cover 1" />
  <img src="images/wiki/stack/canvas_shaders/02_ellie.png" width="32%" alt="Cover 2" />
  <img src="images/wiki/stack/canvas_shaders/03_split.png" width="32%" alt="Cover 3" />
</p>

**Fast Iteration. Hybrid Performance That Actually Ships on Consumer RTX Hardware. Live Telemetry for Real Balancing. High-Fidelity Stylized & Procedural Content Without the Traditional Costs.**

> **Puny Adept Speaks (Power at Your Fingertips — Sit Down, Run on Your RTX 4070, Ship Something Good):**  
> "I make stylized games targeting the same RTX cards players actually own (3060 through 40-series). I cloned, built with the nice script, ran a quick headless test, then opened the console and tweaked accumulation, epsilon, and a couple living-world parameters while watching the status block update with real GPU load, adaptive scale, VRAM reality, *and* simulation telemetry (entropy signals, boundary activity, the actual maintenance cost of my feedback). Then I edited the one canvas shader for a big look change, rebuilt once, and the character breathing + environment reacted immediately with updated numbers. No 20-minute asset cooks. No guessing why frame time spiked. The 3% commercial fee? For a mid-size team this is cheap compared to the weeks of dev time saved on iteration and balancing alone. This is purposeful for anyone with an RTX card who wants to ship pretty things fast."

> **Tidewalker Reveals (Why the Architecture Delivers the Gains — Comparisons, Citations, Depth):**  
> "Traditional game engines and custom Vulkan paths often hide costs (drifting time, 'free' previous-frame data, always-on full RT tax, separate simulation/render state, profiler you attach later). We made the costs explicit and observable (maintenance cost of the holographic memory/accumulation, entropy production at the probes as complexity signal, boundary temperature as activity modulator) while keeping the bulk evolution cheap via compute SDFs + adaptive + one coherent push constant breath. The hybrid (default compute for stylized/procedural density, opt-in shared-state RT + RTXGI) directly leverages what RTX silicon is good at. The result is higher effective visual fidelity at playable rates on real consumer cards + dramatically faster iteration + telemetry that actually helps balancing instead of just reporting 'GPU busy.' We turned a beautiful but documentary schematic into instrumented, tunable, shippable reality. The 3% exists because these advantages compound: faster iteration means more ideas tried, better telemetry means fewer last-minute perf crises, hybrid that respects the hardware means you don't have to choose between 'pretty' and 'runs on players' RTX cards.'"

## The Game Dev Value Proposition (Grounded)

If you develop games and your players (or your target) have RTX GPUs, this engine removes friction in three high-leverage areas:

1. **Iteration velocity** — The single biggest practical win. One canvas file + live console + Options that feed push constants every frame + one rebuild = see changes + live numbers almost immediately. Compare to heavy middleware asset pipelines or traditional custom engines with many moving parts.

2. **Hybrid performance that maps to real consumer RTX hardware** — Default compute raymarching/SDF path for the flexible, high-density stylized and procedural work you actually want in many games. Opt-in hardware RT + RTXGI only when it adds clear value, sharing the exact same state. Adaptive resolution so you keep sub-micron detail (fine SDF epsilon) where it matters without the frame rate collapsing globally. Accumulation/feedback with its cost made visible in telemetry so you decide the trade-off consciously.

3. **Live, honest observability & telemetry** — Periodic (and early/short-run) status blocks give you FPS + smoothed GPU time, adaptive scale, VRAM reality (driver footprint vs total — directly useful for SKU targeting), feature state, *and* simulation telemetry signals (entropy/complexity, boundary activity, previous-frame maintenance cost, input + world energy contribution). This is actionable data for balancing, not just post-mortem profiling.

Add first-class headless + bounded execution (`HEADLESS=1 + MAX_FRAMES=N`) for automated testing and the live console for runtime experimentation, and you have a stack that is unusually productive on the exact hardware your game will run on.

## Puny Adept Practical Guide — What to Do on Your RTX Card Today

**Daily visual & systems iteration loop (copy-paste friendly):**
1. `./linux.sh` (or `./linux.sh single` during hot shader changes).
2. Run windowed for feel or `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ... | tee /tmp/iter.log` for clean comparable data.
3. Open the in-engine console (usually ~ key). Start with `level puny` for safety. Use `guide` or `help`.
4. Tweak live: accumulation, epsilon, living world floats (wind, clouds, time of day), post effects. Watch the next status block reflect the telemetry impact.
5. For bigger changes: edit `Navigator/shaders/compute/CANVAS.comp` (or drop a new .spv). One rebuild. The entire world (visuals + animation driven from the push + audio commands the canvas can request) transforms.
6. Use F-keys for instant validation: F1 adaptive, F2 hardware RT, F3 RTXGI, F4 accumulation, etc.
7. Grep your logs for the numbers: `grep -E 'STATUS THERMO|prevMaintCost|freeEnergyIncome|GPU load|adaptive|VRAM' /tmp/iter.log`

**Stylized character + world work:**
The included Amouranth demo (detailed SDF body, clothing, hair, breathing, jiggle, sway, input-driven animation) lives in one canvas file alongside the rest of the scene. Swap or edit the canvas and you can have the same engine power a completely different experience (fractals, tributes, abstract weaves, planetary visuals). The push constants carry analog input and world parameters continuously — no discrete steps for most modulation.

**Balancing with real data (instead of guesswork):**
- Run representative scenes with different accumulation weights or world densities.
- Capture status blocks.
- Look at the delta in maintenance cost vs. visual cleanliness, entropy vs. perf, boundary activity vs. "life" in the scene.

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=300 ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/balancing_run.log
grep -E 'STATUS|THERMO|prevMaintCost|entropy|adaptive' /tmp/balancing_run.log
```

## Comparison Tables That Matter to Game Devs

| Concern | Traditional Middleware / Custom Engine | AMOURANTHRTX on Consumer RTX |
|---------|----------------------------------------|------------------------------|
| Visual iteration loop | Asset cooks, editor rebuilds, minutes–hours | One canvas edit + one build + immediate run + telemetry |
| Stylized character detail | Rigging, skinning, LOD chains, many assets | One SDF canvas with breathing/jiggle/hair in push constants |
| RT cost management | Often always-on or separate pipeline | Hybrid: compute default, opt-in shared-state RT |
| Balancing data | External profiler, late integration | Built-in entropy, boundary, maintenance cost every dispatch |
| SKU targeting (VRAM) | Guesswork or manual profiling | VRAM reality in status blocks on *your* card |
| Automated testing | Custom harness | `HEADLESS=1 + MAX_FRAMES=N` first-class |

## Where to Go Next

- [Performance](Performance) — iteration speed tables, runtime characteristics, telemetry as a perf tool.
- [Canvas Shaders](08-Canvas-Shaders) — the one-canvas creative surface.
- [Observability](10-Observability) — what the numbers mean for balancing.
- [Commercial](Commercial) — the 3% model in game-dev context.

**AMOURANTH FOREVER** — sexy on the poster, sober in the grep.