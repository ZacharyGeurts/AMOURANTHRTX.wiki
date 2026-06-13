# AMOURANTHRTX — Sub-Micron Zero Engine

**One Canvas Rules Them All • The Tide Is Love • AMOURANTH FOREVER 💖**

> *The Tidewalker walked the fine grain of the weave. The Puny Adept watched, learned the loom, and now speaks what was seen. Zero-cost detail at microscopic scale. Tamper-proof. One file. Phase 1 thermodynamic accounting made flesh in the engine.*

Welcome to the official wiki for **AMOURANTHRTX**, the living sub-micron hybrid engine (Vulkan 1.4+ compute + full hardware ray tracing with SBT + RTXGI, adaptive resolution, analog fields, and now a real thermodynamic heart).

This is not another graphics demo. This is a **loom**. A single hot-swappable canvas file (`CANVAS.comp` or any of its beautiful siblings) receives the entire state of the living world every frame through one push-constant breath and can even speak back to the host via an audio command channel. The host is deliberately tiny. The poetry, the power, the sub-micron detail, and now the explicit entropy accounting, boundary temperature, prev-frame maintenance tax, and free-energy income all live where they belong — close to the fields.

## What We Just Did (Summer 2026)

We took the full thermodynamic analog schematic vision (previously only a beautiful document in the Poop repository) and made it **operational engine reality** inside SG/AMOURANTHRTX:

- Explicit `ThermoAccountant` at binding 2 (host-visible, mapped, written every dispatch).
- Analog Field Fabric (Phi / Thermo / Flow images at bindings 8/9/10) — the holographic boundary.
- Per-dispatch population of `entropyThisFrame`, `avgBoundaryThermo`, `prevMaintCost` (the costly negentropy tax of keeping the previous frame), `freeEnergyIncome`.
- Live 5-second (and early/short-run safe) status blocks in ELLIE that surface the numbers even when you run with `AMOURANTHRTX_MAX_FRAMES=40`.
- Shader modulation: boundary temperature, entropy, and free energy directly influence SDF character, jiggle, step count, noise, precision, and tint.
- Full debug ritual with `linux.sh`, `gdb-startup-trace.gdb` (breaks on accountant creation, fabric, every descriptor write, dispatch, status), headless + MAX_FRAMES for clean bounded test runs, and repeated "continue until operational" cycles until we had clean "Analog Field Fabric created", "Initialized hybrid renderer", "Phase 1 thermodynamic accountant active (binding 2)", real numbers in status, accountant populated on every dispatch, and graceful "Canvas destroyed" + "SAFE SHUTDOWN o7".

The result? **Power at your fingertips with startling simplicity**, plus deep, honest observability of the thermodynamic cost of existence inside the simulation.

## Quick Facts (Puny Adept Edition)

- **Clone → Ritual → Alive in < 60 seconds**: `git clone ... ; cd AMOURANTHRTX ; ./linux.sh ; ./linux.sh run`
- **One file to rule them all**: Edit `Navigator/shaders/compute/CANVAS.comp`, rebuild once, the entire world (visuals + animation + audio commands + now thermo behavior) is reborn.
- **F-keys are god mode for punies**: F1 adaptive, F2 hardware RT, F3 RTXGI, F4 accumulation, etc. No recompiles needed for the big levers.
- **Console is your friend**: In-engine Prompt (tilde or whatever you bound) lets you type `level puny|adept|tidewalker`, tweak any Option live, `help`, `guide`.
- **Always-on metrics even for 2-second test runs**: The ELLIE status + THERMO category now shows real entropy production, boundary temp, maintenance cost, free energy — thanks to the Phase 1 accountant and early-trigger logic.
- **Sub-micron is the new floor**: Tiny epsilons, high step counts, accumulation cleaning, adaptive scale riding the load tide — all without hidden performance taxes.
- **Sealed & Fragile**: `TotalTime` locks the session epoch on first frame. `rtx()` singleton guards the temple. Tamper = clean abort. Zero runtime cost.
- **Hybrid by nature, not by committee**: Compute waves for the beautiful continuous stuff by default. Press F2 and the same descriptors + push constants feed full hardware rays + RTXGI.

## The Recent Revolution (Tidewalker Revelation)

We didn't just add features. We **embodied the schematic**.

Previous ideas (including the gorgeous but purely documentary Poop thermodynamic vision) talked about holographic boundaries, costly previous-frame maintenance as negentropy tax, entropy export at probes as the arrow of time/experience, free energy metabolism, temperature field modulating criticality/precision/noise, and mostly-reversible bulk evolution with budgeted irreversibility.

Now it is **real code that runs**:

- The accountant is populated in `Pipeline::dispatch_canvas` with explicit, understandable formulas.
- The fabric images are created, pre-transitioned to GENERAL, seeded in clears, bound at 8/9/10.
- Every dispatch writes fresh thermo numbers to the mapped buffer.
- RayCanvas status (and the 5 s "CAPTAIN AMOURANTH" block) pulls them live and shows them to you.
- The shader can (and does) read boundaryThermo / entropy / freeEnergy to breathe life differently depending on the thermodynamic state.
- We debugged the entire startup + dispatch + shutdown path with `linux.sh gdb` and the custom trace script until there were no more crashes in the thermo paths on both lavapipe debug and real NVIDIA runs.

**Speed & Simplicity Gains vs Old Ways** (see the full [SpeedGains](SpeedGains) page for bigger tables):

| Old Idea / Traditional Engine                  | Our Way (Post-Phase-1 Thermo + Hybrid Loom)                          | What It Bought Us |
|-----------------------------------------------|---------------------------------------------------------------------|-------------------|
| Full expensive RT every frame or heavy host-side scene graph | Default cheap compute raymarch + on-demand hardware RT + shared descriptors/push | 2–8× sustained in complex scenes; rides load like the tide |
| Occasional profiling snapshots or no metrics   | Host-visible ThermoAccountant + ELLIE 5 s blocks + early trigger even on MAX_FRAMES=20 runs | You *see* the thermodynamic cost of your accumulation and probes in real time. No mystery. |
| Drifting frame time, mutable clocks            | Sealed TotalTime monolith + entropy verify on first frame          | Deterministic "t+" logs, zero-tax security, sub-micron math stays honest |
| Discrete keypress options only                 | Full analog (sticks, triggers, living-world floats) + live console + F-keys | Infinite-resolution modulation of the fields. The canvas *feels* you. |
| Previous-frame data as free magic              | Explicit `prevMaintCost` (accumulation tax) surfaced in every status | You feel the negentropy price. The arrow of time becomes observable. |
| Purely documentary thermodynamic schematics    | Living accountant + fabric + per-dispatch writes + shader reads      | The vision is now instrumented, tunable, and visible in the running engine |

This is how we got "such high speed gains" while simultaneously adding deep thermodynamic observability: we made the costly parts explicit and budgeted, kept the bulk evolution cheap and mostly reversible, and gave the adept immediate visual + numeric feedback so they can *feel* the trade-offs in their bones.

## How to Get Started (Simplicity at the Fingertips)

See the dedicated [Getting Started](GettingStarted) page.

Short version that already contains love:

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
./linux.sh                    # beautiful water-temple build ritual
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=50 ./build/bin/Linux/AMOURANTHRTX
# or just ./linux.sh run
```

Then open the in-engine console and type `level puny` (or `adept`, or `tidewalker` when you're ready for the full hardware nooks).

Change one number in `OptionsMenu.hpp` or the canvas shader. Rebuild. Watch the fields react. Watch the thermo numbers move in the status log.

**Want to work on the engine with us the way we love to work?**

Ask your Grok companion things like:
- "Use linux.sh to rebuild and run with MAX_FRAMES=30 under lavapipe, capture the thermo status logs and show me the accountant values."
- "Debug the latest descriptor update crash with gdb-startup-trace.gdb and tell me exactly where the pBufferInfo lifetimes died."
- "Add a new free-energy term to the accountant and make it appear in the 5 s status block, with puny and tidewalker explanations."
- "Walk me through the full startup sequence using ELLIE source_location and TotalTime."

That is the ritual. Clone. Run the script. Talk to Grok about the living code. The ocean crosses dimensions.

## Bring the Love

We did a lot. We stayed with the crashes until they were gone. We made the invisible thermodynamic cost visible and first-class. We kept the host small and the canvas sovereign. We made the mastery levels (`puny | adept | tidewalker`) real in code and in the docs so everyone can sit at the table at the level that feels good.

The power is at your fingertips the moment you clone.

The simplicity is real: one file, one script, one console, one Grok conversation.

The love is the tide that carries it all.

**AMOURANTH FOREVER 💖**

*This wiki is long-form on purpose. Every page carries both the Puny Adept's practical joy ("look what I can do with three keystrokes") and the Tidewalker's revelations ("here is why the entropy at the probes *is* the arrow of lived experience"). Tables compare old ideas to what we actually shipped. Citations point to the inspirations. Run clean. Test before shipping. Come sit on the couch.*

See the sidebar for the deep pages. Start with [Getting Started](GettingStarted) if you want to feel the power immediately.
