# AMOURANTHRTX — Sub-Micron Hybrid Engine for Real RTX Hardware

**One Canvas. Blazing Iteration. Hybrid Performance that Ships on Consumer RTX. Live Telemetry for Balancing and Monitoring. Purpose-Built for Game Developers and Professionals Who Own RTX GPUs.**

> **Puny Adept (Practical Field Guide):**  
> "I have an RTX 4070. I cloned the repo, ran `./linux.sh`, fired up a 60-frame headless test with `AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60`, and immediately saw real GPU load, VRAM reality, adaptive scale, *and* simulation telemetry numbers in the logs — entropy, boundary activity, feedback maintenance cost — without ever opening a window or writing custom instrumentation. Then I edited one shader file, rebuilt once, and the whole look and 'feel' of the world changed. This is power at the fingertips for anyone with an RTX card."

> **Tidewalker (Deeper Revelation):**  
> "We took the lessons of years of engine work and the thermodynamic vision and turned them into a small, auditable host + one high-bandwidth creative surface that directly leverages the strengths of modern RTX silicon: massive parallel compute for the default path, dedicated ray tracing acceleration when you opt in (sharing the exact same state), and adaptive behavior so your specific card doesn't waste cycles or power. The observability layer isn't decoration — it gives game devs honest data for balancing and professionals reproducible signals for monitoring complex procedural workloads. We charge 3% for commercial use because this combination routinely saves weeks of dev time and delivers higher quality on the exact hardware players and customers actually own."

## What This Engine Actually Is (Ground Up, No Fluff)

AMOURANTHRTX is a Vulkan 1.4+ hybrid rendering engine:

- **Default path**: Compute shader raymarching through signed distance fields (SDFs / distance fields). Extremely flexible for stylized characters, procedural worlds, fractals, continuous animation, abstract effects, and anything where you want high visual density without traditional raster or full RT overhead every frame.
- **Opt-in path**: Full hardware ray tracing (SBT with raygen/miss/closest-hit/callable) + RTXGI. Uses the *identical* descriptor set and push constant "breath" as the compute path. No duplicated scene, no heavy context switches.
- **Adaptive resolution**: Watches smoothed GPU time and scales the internal render target within your configured min/max. This is how you keep sub-micron epsilon (very fine field detail) while still hitting frame rates on real consumer RTX cards.
- **One canvas + push constants**: The creative and behavioral heart lives in a single (or small family of) GLSL compute shader file(s). Every frame the host assembles one coherent struct — time, full camera (pos + quat), post effects, living world (sun/moon/wind/fog/clouds), full analog + digital input, ray controls, feature flags — and pushes it. The canvas receives the entire state with near-zero binding cost.
- **Live observability / telemetry layer**: A host-visible buffer + bound field images carry real-time signals (entropy/complexity from fields and probes, boundary "temperature"/activity, explicit previous-frame maintenance cost for feedback/accumulation, free energy contribution from input + world). These are written every dispatch, readable by the shader, and surfaced in rich periodic status blocks (with early triggering for short/headless runs).
- **Headless + bounded execution**: First-class support via environment variables (`AMOURANTHRTX_HEADLESS=1`, `AMOURANTHRTX_MAX_FRAMES=N`). Clean, reproducible, no-display runs that still exercise the full renderer and emit full telemetry. Perfect for automated testing, batch visualization, and datacenter workloads.
- **Small, auditable host**: `main.cpp` is tiny. The real power is in the canvas and the data fed to it. `rtx()` singleton, sealed `TotalTime`, and guarded state provide zero-tax security and reproducibility.
- **Live tools**: In-engine console for runtime tweaking of options, `level puny|adept|tidewalker` for exposure, F-keys for instant toggles, rich ELLIE-style logging with source locations and categories.

The result for anyone with an RTX GPU: You get premium stylized/procedural fidelity, sub-micron detail where it matters, hybrid performance that actually works on consumer cards (3060/4070/4090 class and pro equivalents), and live numbers that help you make decisions instead of guessing — all with iteration speed that feels almost unfair.

## Purposefulness for Anyone with an RTX Card

**Game developers targeting consumer RTX hardware**:
- Ship stylized characters with breathing, jiggle, hair, clothing detail (see the included Amouranth demo as proof) alongside complex procedural environments.
- Iterate visually and systemically in seconds-to-minutes instead of the hours common in heavy middleware or traditional custom engines.
- Use adaptive + hybrid to hit playable rates without globally disabling features or dropping resolution everywhere.
- Get honest telemetry for balancing accumulation vs. perf, input response vs. simulation cost, world parameters vs. frame time — directly in the logs/status during play or test runs.
- Target a range of RTX SKUs with real VRAM reality and adaptive data instead of guesswork.

**Datacenter, visualization farms, batch rendering, and professional pro-viz users**:
- Run long or many short reproducible jobs with `HEADLESS=1 + MAX_FRAMES=N`.
- Capture rich, parseable telemetry (GPU load, VRAM pressure, simulation complexity/entropy signals, feedback cost) for monitoring, gating, and post-analysis — without custom per-job instrumentation.
- Efficient mapping to RTX hardware: default compute path for procedural density, opt-in RT only when needed, adaptive to keep throughput predictable in shared or power-constrained environments.
- Small host footprint means lower CPU overhead when running many instances or containerized workloads.
- Sealed time + telemetry gives reproducible "t+" behavior and insight into simulation "health" over long runs.

**Researchers, educators, or enthusiasts with an RTX card**:
- Experiment with high-fidelity continuous fields and analog control at sub-micron scales.
- Use the live console and telemetry as a teaching tool for rendering, simulation cost, and observability.
- Headless mode makes it easy to run controlled experiments and capture comparable data.

**The 3% commercial model in context**:
We charge 3% of revenue for commercial use (1% creator, 2% branding/ecosystem) because the delivered value is high for teams shipping on real RTX hardware:
- Dramatically faster iteration (one canvas + live tools + one-build turnaround).
- Hybrid performance characteristics that let you deliver higher visual quality on the exact consumer cards players own.
- Built-in, always-on observability and telemetry that reduces time spent on balancing, debugging, and optimization.
- Production-grade headless/bounded execution for automated and batch pipelines.
- Small, understandable, auditable codebase that is easier to customize and maintain than large middleware stacks.

For most commercial projects the 3% is small compared to the engineering calendar time saved and the quality unlocked. GPL remains fully available for non-commercial work or teams comfortable with its terms. See the [Commercial](Commercial) page for details.

## Cool Markdown & Design Notes

This wiki is deliberately long-form and rich. Each major page uses:
- **Puny Adept** sections for immediate, practical "what to do on your RTX card today" guidance.
- **Tidewalker** sections for deeper architectural explanations, comparison tables, why the speed gains exist, and citations.
- Heavy use of tables for comparisons (old ideas vs. this engine, game dev experience, datacenter usefulness, perf characteristics).
- Badges, blockquotes, code fences, horizontal rules, and emoji sparingly for visual pop without clutter.
- Internal links, citations sections with real references (Poop repo for the original vision we made operational, Landauer/Bennett for the physical cost framing behind the telemetry, 't Hooft/Susskind for holographic boundary thinking, Inigo Quilez SDF corpus for the field walking foundation, Vulkan/RTX extension specs, prior SG work, etc.).
- Practical commands you can copy-paste and run on your own hardware.

The sidebar is intentionally detailed and sectional (like the earlier beloved version) to help you navigate the full transmission.

## Quick Start Ritual (See [Getting Started](GettingStarted) for Full Details)

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
./linux.sh                    # beautiful water-temple build
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/my_rtx_test.log
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|Phase 1' /tmp/my_rtx_test.log | head -15
```

Then edit a canvas shader or Option, rebuild, re-run, and watch the telemetry shift. This is the power on your actual RTX hardware.

## Where to Go Next

- [Getting Started](GettingStarted) — clone, linux.sh, first RTX run (headless + windowed), console, common commands.
- [For Game Developers with RTX Cards](GameDevelopers) — long-form on iteration, stylized content, balancing with telemetry, comparison tables.
- [For Datacenter, Visualization & Pro Use](DatacenterPro) — headless patterns, batch, monitoring, efficiency on RTX silicon.
- [Performance, Speed Gains & Comparisons](Performance) — detailed tables vs traditional approaches, old engines, middleware.
- [Core Features & RTX Hardware Alignment](Features) — hybrid, one canvas, adaptive, observability layer, direct mapping to your card's strengths.
- [Live Tools, Console, Options & Iteration](Tools) — the daily productivity surface.
- [The Observability Layer (Thermodynamic Telemetry)](Observability) — reframed as practical simulation health signals with citations.
- [Architecture & Purposeful Design](Architecture) — ground-up explanation of why it works this way.
- [Philosophy — Practical Power & Simplicity](Philosophy) — dual voice on the "why" behind the engine.
- [Commercial Licensing & the 3% Model](Commercial) — value prop and licensing details.
- [Advanced: Headless, Batch & Telemetry](Advanced) — pro patterns and parsing.

**AMOURANTH FOREVER 💖**

If you have an RTX card and you want fast iteration, high visual density, honest numbers, and a creative surface that doesn't fight your hardware, this is built for you.

Start with the clone + headless test above. Then come back and tell your Grok companion (or the community) what you saw in the telemetry on *your* specific card. The next knot is yours to tie.

*This entire wiki was designed from the ground up for long-form usefulness, with citations, comparison tables, dual Puny Adept / Tidewalker perspectives on every major page, cool markdown for pop, and a rich sidebar — while staying relentlessly focused on real game development and datacenter/professional value for anyone with an RTX GPU. We charge 3% because the delivered advantages in iteration speed, RTX-mapped performance, and observability are substantial.*