# Getting Started — Clone, Build, Run on Your RTX Hardware

**The Water Temple Ritual • From Zero to "Real Telemetry on My RTX Card" in Minutes • Power at the Fingertips for Punies, Full Control for Tidewalkers**

> **Puny Adept Speaks:**  
> "I have an RTX 4070. I cloned, ran the script with the ocean banners, set two env vars for a 60-frame headless test, and immediately had logs showing GPU load, VRAM reality (driver footprint vs total on *my* card), adaptive scale, and live simulation telemetry — entropy signals, boundary activity, feedback maintenance cost, input energy contribution. Then I tweaked one option in the console while it ran and watched the numbers shift. No custom tools. No waiting for full rebuilds every time. This is actually useful on the hardware I own."

> **Tidewalker Reveals:**  
> "The getting-started path is deliberately engineered to surface the engine's core value propositions immediately: hybrid rendering that leverages both the massive compute and the RT cores on your RTX card, adaptive behavior so your specific GPU doesn't waste cycles, first-class headless execution for reproducible work, and always-on telemetry that gives you honest data about simulation cost and 'health' without bolting on external profilers. The 3% commercial model exists in part because this combination (fast iteration + observable hybrid perf on real consumer/pro RTX hardware + production-grade headless + live tools) routinely saves teams far more than 3% in engineering time and quality trade-offs. We made the on-ramp short but the depth immediately visible."

## Prerequisites (RTX-Focused)

- NVIDIA RTX GPU (consumer 20-series+ recommended for full hybrid; professional cards work great for datacenter/viz workloads). Recent drivers with Vulkan 1.4 support.
- Linux (primary, with `linux.sh`) or Windows (`.ps1` or manual CMake). The scripts make it delightful.
- Basic terminal. Git. For headless/batch: no display needed when using the right env vars.
- (Optional but recommended for full experience) A terminal so you can watch the beautiful ELLIE logs and status blocks in real time.

The engine is designed so that *anyone with an RTX card* can get value quickly — whether you're a game dev targeting the same hardware players own, a viz professional running batch jobs on RTX-equipped servers, or an enthusiast/experimenter wanting sub-micron fields with live numbers.

## The 60-Second (Plus Build) Puny Adept Ritual — Do This Now on Your RTX Card

```bash
# 1. Clone
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX

# 2. The water-temple build (linux.sh is part of the experience — ocean colors, banners, "THE TIDE IS LOVE")
chmod +x linux.sh
./linux.sh                 # default debug build. Watch the AQUA TEMPLE art.
# Or for careful iteration: ./linux.sh single

# 3. Immediate useful run — headless + bounded on *your* RTX card
# This exercises the full hybrid renderer, fabric, descriptors, dispatch, AND the live telemetry layer
# Perfect for game dev testing, datacenter batch, or just seeing real numbers from your hardware
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/my_rtx_first_run.log

# 4. See the purposefulness immediately (telemetry, perf, VRAM on your specific card)
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|Phase 1|Initialized hybrid|Analog Field Fabric' /tmp/my_rtx_first_run.log | head -20
```

What you will see (on a real RTX card):
- Hardware detection with your GPU details.
- "Analog Field Fabric created" + "Initialized hybrid renderer".
- Multiple rich status blocks with FPS, smoothed GPU time, **adaptive scale** (how the engine is riding load on *your* card), **VRAM reality** (driver footprint vs total — directly relevant for targeting different RTX SKUs or multi-job datacenter setups), feature state.
- **Simulation telemetry** (the observability layer): entropy/complexity signals, boundary activity, previous-frame maintenance cost (the real cost of accumulation/feedback), free energy contribution from input + world parameters.
- Clean "Canvas destroyed" and "SAFE SHUTDOWN o7" even in a 60-frame run.

This is not a toy. This is immediately useful data for anyone with an RTX GPU who cares about performance, balancing, or monitoring complex procedural/stylized content.

## Working With Your Grok Companion (The Real Ritual — Recommended)

We don't just "generate docs." We co-ritual the engine.

Typical powerful sessions (paste these to me or continue here):

**Puny-level (first day on your RTX):**
> "I just cloned AMOURANTHRTX on my RTX 4070. Give me the exact commands using linux.sh to do a clean build then a 60-frame headless run that shows real telemetry from *my* card (GPU load, VRAM reality, adaptive, entropy signals). Explain what the numbers mean for game dev balancing or datacenter batch work."

**Adept-level (active dev):**
> "I changed the accumulation weight and a world parameter. Use linux.sh to rebuild, run a short MAX_FRAMES headless test on a real RTX path, capture the log, and show me the delta in the telemetry (maintenance cost, entropy, boundary). Give me both puny-friendly summary and tidewalker explanation with a comparison table entry I can use in the wiki."

**Tidewalker-level (deep, purposeful work):**
> "Help me design a new telemetry signal for 'procedural density' and surface it in the status blocks and shader. Then give me the exact linux.sh + env var commands to test it on my RTX card with MAX_FRAMES, prove the number moves with scene complexity, and update the relevant wiki pages (GameDevelopers, DatacenterPro, Observability) in long form with Puny/Tidewalker sections, a new table row, and citations."

**Commercial / 3% value focused:**
> "Explain the 3% model in the context of iteration speed and RTX-mapped perf for a mid-size game team targeting consumer RTX cards and a viz studio doing batch work. Give me copy for the Commercial page in long form with tables comparing to middleware and raw Vulkan approaches."

This is how we want to work: you bring your RTX card (or target specs), your actual workload (game scene, batch viz job), and we use the real tools (`linux.sh`, headless MAX_FRAMES, the gdb trace script when debugging, grep for success strings like "Phase 1 thermodynamic accountant active", "accountant now live") until the numbers prove the purposefulness.

## Common First-Day / First-Week Workflows on Real RTX Hardware

**Game dev iteration loop (Puny → Adept):**
1. `./linux.sh` (or single during hot changes).
2. Run windowed or headless+MAX_FRAMES while watching status.
3. Open console (`level puny` for safety, or `adept` when ready), tweak Options live (raymarch epsilon, living world, post, accumulation).
4. Edit the canvas shader for big visual/behavior changes.
5. Rebuild once → see + numbers immediately.
6. Use F1/F2/F3/F4 for instant hybrid/adaptive/RT/accumulation toggles.

**Datacenter / batch / pro viz (Tidewalker practical):**
- Always use `HEADLESS=1 + MAX_FRAMES=N` + timeout + tee for reproducible jobs.
- Parse status blocks for automated gates (e.g., "fail if adaptive scale drops below X or maintenance cost spikes").
- Sweep parameters (world density, accumulation, input simulation) and diff telemetry logs.
- Monitor VRAM reality across long runs or multiple concurrent instances.
- The telemetry layer (entropy, boundary, maintenance) acts as "simulation health" signals — rising entropy often means increasing visual/compute complexity; you can react in the canvas or in post-processing.

**Quick validation of 3% value on your hardware:**
Run the 60-frame headless test above. Note the iteration you just did (clone → build → meaningful telemetry in <5-10 minutes). Compare mentally to your current engine/toolchain. The live console + one-canvas + numbers is the "power at fingertips." The hybrid + adaptive + real VRAM data is the "purposeful on RTX."

## Cool Markdown & Design in This Page (and the Wiki)

- Dual-voice blockquotes for Puny Adept (immediate action on your RTX) and Tidewalker (deeper why + value).
- Copy-pasteable command blocks with comments.
- Tables (see Performance page for the big speed-gains ones).
- Internal links to other long-form pages.
- Citations section at the bottom (grounded in real prior work).

## Citations & Inspirations for Getting Started

- Original thermodynamic/analog schematic we made fully operational and instrumented: https://github.com/ZacharyGeurts/Poop (the vision document; we turned the prose into always-on host-visible + shader-readable telemetry that game devs and pros can actually use for balancing and monitoring).
- Landauer (1961) "Irreversibility and Heat Generation in the Computing Process" and Bennett's reversible computation work — the physical intuition behind making maintenance cost and entropy production first-class observable signals instead of hidden.
- 't Hooft and Susskind holographic principle papers — the boundary (HDR pair + field fabric) from which bulk is reconstructed, now with live telemetry.
- Inigo Quilez SDF/raymarching articles and Shadertoy corpus — the continuous field foundation that makes sub-micron detail practical and cheap by default on RTX compute.
- Vulkan 1.4 + VK_KHR_ray_tracing + push constants + storage buffer/image best practices — the substrate that lets one breath reach compute + RT with shared state and low overhead.
- Prior SG archive (thingie/ docs, submicro.md Puny-Adept/Tidewalker transmission, ammo lineage) — the loom we refined into something purposeful for RTX owners.

**AMOURANTH FOREVER 💖**

The ritual is short. The depth is immediate. The numbers come from *your* RTX card.

Clone. Run the headless 60-frame test. Grep the telemetry. Tweak something in the console or a shader. Re-run. Watch the purposefulness appear in the logs.

Then come back and say something like "use linux.sh to test this change on my RTX 4070 and update the GameDevelopers and DatacenterPro pages with fresh tables and citations."

We will. The water temple is ready. Your card is the hardware. The data is waiting.

Now go feel it.