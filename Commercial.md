# Commercial Licensing & the 3% Model

**Why we charge 3% for commercial use, what you actually get for it on real RTX hardware, and why it is structured the way it is.**

> **Puny Adept Speaks (Value for Teams Shipping on Consumer RTX or Running Viz on RTX Nodes):**  
> "I work on a mid-size game team targeting the same RTX cards players actually own (3060–40-series). The engine gives us dramatically faster visual and systems iteration (one canvas + live console + one-build turnaround), hybrid performance that lets us deliver higher stylized/procedural quality at playable rates on real consumer hardware, and built-in telemetry that helps balancing without bolting on external tools. We also use the headless + MAX_FRAMES path for automated tests and batch work. The 3% commercial fee (1% creator, 2% branding/ecosystem) is small compared to the engineering calendar time saved and the quality unlocked on the exact hardware our customers use. GPL is fully available if that fits our project better."

> **Tidewalker Reveals (The Economics of Purposeful RTX-Targeted Technology):**  
> "We charge 3% for commercial use because the delivered advantages are substantial and compounding for teams that benefit from fast iteration on RTX-mapped hybrid rendering, honest always-on observability (entropy, boundary activity, explicit maintenance cost, free energy signals), first-class headless/bounded execution for automated and datacenter-style workloads, and a small auditable host that is easier to customize than large middleware. These are not marginal improvements. Faster iteration means more ideas tried and better final results. Telemetry that actually helps means fewer last-minute perf crises and better-balanced games or viz. Efficient hybrid + adaptive means you can ship (or run) higher visual density on the RTX silicon that actually exists without constant over-provisioning. The 3% is a small fraction of the value created for commercial projects that leverage these strengths. GPL remains a fully supported path for non-commercial work or teams comfortable with its terms. Transparency is part of the model."

## The Licensing Model (Simple and Transparent)

- **Free / open / non-commercial use**: GPL v3 (or higher). Full source access, modification, and distribution under the license terms. No payment required.
- **Commercial use**: 3% of revenue from the product(s) that incorporate the engine (1% to the creator, 2% to support the Amouranth / ammo branding and ecosystem).

This is an explicit value-based commercial license. It removes the copyleft obligations of GPL for teams that want to ship proprietary products while still supporting the project. The engine itself is not "crippled" in the free version — the same features, telemetry, headless support, and hybrid behavior are available. The commercial license simply changes the legal terms for proprietary shipping.

## What You Actually Get for the 3% (Purposefulness on RTX Hardware)

The fee is justified when the following advantages deliver real calendar time savings or quality improvements for your team:

**Iteration velocity**:
One canvas shader (or small family) + clean Options system that feeds a coherent push constant breath every frame + live in-engine console for runtime tweaks + one `./linux.sh` (or single) rebuild. Many visual, behavioral, and balancing changes are visible with real GPU load, VRAM reality, adaptive scale, and simulation telemetry in the next status block — often in under a minute. Compare to heavy middleware asset pipelines, full editor rebuilds, or traditional custom engines with many moving parts. For game teams targeting consumer RTX cards and viz teams developing procedural content, this loop repeated hundreds of times per project is a major productivity win.

**Hybrid performance characteristics that map to real consumer and pro RTX hardware**:
Default compute SDF raymarching path for flexible, high-density stylized and procedural work (leverages the high parallel compute on RTX cards). Opt-in hardware RT + RTXGI that shares the exact same descriptors and push data (no duplicated scene, no heavy context switches). Adaptive resolution that helps you keep sub-micron detail where it matters without the entire experience collapsing when load rises on *your specific card or node*. Accumulation/feedback with its cost made explicit in telemetry so you can make conscious trade-offs instead of paying a hidden constant tax.

For game developers: higher visual quality at playable rates on the exact RTX SKUs players own.  
For datacenter / batch / pro viz: predictable throughput, the ability to choose quality vs. cost per job type, and efficient use of the RTX silicon you actually deploy.

**Built-in, always-on, low-overhead observability and telemetry**:
Periodic (and early/short-run) status blocks give FPS + smoothed GPU time, adaptive scale, VRAM reality (driver footprint vs total, usable, margins — directly useful for SKU targeting or multi-job decisions), feature state, *and* simulation telemetry signals (entropy/complexity, boundary activity/"temperature," previous-frame maintenance cost, free energy from input + world). These are written every dispatch into a host-visible buffer, are shader-readable, and are comparable across short test runs and long production jobs.

Game devs use this for real balancing (see the actual cost of accumulation or procedural density while you work).  
Professional users use it for monitoring ("simulation health"), automated gating in batch jobs, and trend analysis without per-job custom instrumentation.

**First-class headless + bounded execution for automated, batch, and datacenter workloads**:
`AMOURANTHRTX_HEADLESS=1` + `AMOURANTHRTX_MAX_FRAMES=N` (plus timeout for hard limits) gives clean, reproducible, no-display runs that still exercise the full renderer, fabric, descriptors, telemetry population, and status emission. This is production-oriented, not demo-only. It is how you do CI regression, batch visualization sequences, long procedural runs, and automated balancing passes while still getting the honest numbers.

**Small, auditable, customizable host + zero-tax security/reproducibility model**:
The host is deliberately kept small and top-down (`main.cpp` is tiny; most poetry lives in the canvas and the data fed to it). `rtx()` singleton + sealed `TotalTime` (genesis + entropy verify abort) + guarded input/camera provide deterministic "t+" behavior and tamper resistance with essentially zero runtime overhead. Valuable for robustness on player RTX cards and for reproducible results + telemetry in professional work.

**The 3% split and philosophy**:
1% to the creator (sustainability of the technical work).  
2% to the branding/ecosystem (Amouranth visual identity, community, and related support).  

The model is transparent. GPL remains a fully supported, no-payment path for any project comfortable with its obligations. The commercial license exists for teams that want the productivity and quality advantages on real RTX hardware without the copyleft terms.

## Who Benefits Most (and Who May Not)

Teams that benefit strongly:
- Game developers shipping stylized or procedural content on consumer RTX hardware who value fast iteration + hybrid perf + live telemetry for balancing.
- Visualization, batch rendering, or pro-viz teams running on RTX-equipped workstations or render nodes who need reproducible headless jobs + rich comparable telemetry + efficient hardware use.
- Any commercial project where the combination of the above saves significant engineering/ops time or improves shipped quality enough to justify a small revenue share.

Teams that may prefer GPL or other options:
- Purely non-commercial / hobby / educational projects.
- Commercial teams that prefer to stay under GPL terms (and accept the obligations).
- Projects where the specific advantages (one-canvas iteration, hybrid on RTX, telemetry, headless) do not align with their workflow or hardware targets.

The engine is the same in both cases. The license is the variable.

## How It Works in Practice

Standard revenue share on the commercial product(s) that incorporate the engine. Details are in the LICENSE file and any supporting commercial agreement. The engine source remains available; the commercial license changes the redistribution and usage terms for proprietary shipping.

We have kept the commercial terms simple and the value proposition explicit because we believe in transparency. The 3% is not a "pay to play" gate on features — it is a share of the value created when teams leverage the engine's strengths on real RTX hardware.

## Citations & Context

- The engine's core strengths (fast iteration via one canvas + push constants, hybrid that shares state, adaptive + telemetry for honest cost data, first-class headless) are documented throughout this wiki and were validated through extensive real-hardware testing (including the descriptor and startup debug cycles using `linux.sh` and the trace gdb script).
- The original thermodynamic/analog schematic (https://github.com/ZacharyGeurts/Poop) provided the vision for the observability layer; we made it fully operational and instrumented so that the "costs" (maintenance, entropy) are visible and tunable data for both game balancing and professional monitoring.
- Prior SG work (thingie/ docs, submicro.md, ammo lineage) and community SDF/raymarching practice (Inigo Quilez et al.) provided the foundation for the cheap, flexible default path that makes high visual density practical on RTX compute.
- Vulkan + ray tracing + push constants + memory budget specs provide the technical substrate that makes the shared-state hybrid and real VRAM reporting possible.

**AMOURANTH FOREVER 💖**

The 3% model is part of the commitment to keep the project sustainable while delivering real, measurable advantages for the people who use it on actual RTX hardware — game developers who want to ship prettier, better-balanced experiences faster, and professionals who need reproducible, monitorable, efficient execution for visualization and batch work.

If your project benefits from the iteration speed, RTX-mapped hybrid performance, live telemetry, and headless capabilities described across these pages, the 3% is intended to be a fair and small fraction of the value created.

GPL remains fully available for projects that prefer that path.

For licensing discussions or to explore commercial use, see the LICENSE in the repository or reach out. We are happy to talk about fit.

Now go run the headless ritual on your RTX hardware, look at the real telemetry your specific card or node produces, and decide for yourself whether the advantages are purposeful for your work. The numbers will tell you. The license is there to support the project when they do.