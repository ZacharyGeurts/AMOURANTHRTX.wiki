# Live Editing, Console & Tools

**The in-engine Prompt, live Options, F-keys, and status telemetry as daily productivity tools.**

One of the highest-leverage aspects of AMOURANTHRTX for both game development and professional work is how much you can see and change *while the engine is running*, without heavy context switches or long rebuilds.

## In-Engine Console / Prompt

Open the console at runtime (usually bound to ~ or a similar key). It provides:

- `help` / `guide` — context-sensitive help that adapts to your current mastery level (`level puny|adept|tidewalker`).
- `level puny|adept|tidewalker` — changes runtime exposure and some smart defaults. "Puny" is the safe, friendly mode most game devs will use day-to-day.
- Live inspection and modification of most `Options::*` values (camera feel, raymarch precision, living world parameters, post effects, feature toggles, etc.).

Changes to Options take effect on the very next frame because the push constant "breath" is rebuilt from them every dispatch. No restart required for many parameters.

This turns the running engine into an interactive laboratory. Experiment with accumulation weight, epsilon, wind strength, or post settings while watching the status telemetry update in real time.

## F-Keys as Immediate Dev Controls

- F1: Adaptive resolution toggle / control
- F2: Hardware ray tracing
- F3: RTXGI (when RT is active)
- F4: Accumulation / temporal feedback
- F5–F6: Tonemapping and bloom
- F7: Reset camera
- Others for fullscreen, etc.

These are deliberately mapped to the most common "I want to see the effect of this right now" operations. Combined with the console, you have a very low-friction way to explore the space of possible visuals and behaviors.

## Status / Telemetry Blocks

Every few seconds (or earlier in first-frame, short, or `MAX_FRAMES` runs) the engine emits a rich status block (branded in logs as CAPTAIN AMOURANTH style).

Typical contents:
- FPS + smoothed GPU time
- Adaptive scale currently in use
- VRAM reality (driver footprint, total, usable, margins)
- Feature flags state
- Simulation telemetry signals (entropy/complexity, boundary activity, maintenance cost of feedback, input + world contribution)

For game developers this replaces a lot of "attach profiler, guess, repeat" work.

For professional / batch use it provides the data you need for automated gating ("this run stayed within entropy and scale bands") or for post-analysis of long jobs.

Because the blocks are also emitted early in headless `MAX_FRAMES` runs, you get comparable data even from 30–60 frame test jobs.

## Practical Productivity Patterns

**Visual/systems iteration**:
Edit canvas shader or Options → rebuild (one `linux.sh`) → run (windowed or headless) → open console or watch status → tweak live → decide what to keep.

**Balancing with data**:
Run a representative `MAX_FRAMES` job while varying one parameter (accumulation, world density, input activity). Diff the captured status logs. The numbers tell you the real cost/benefit.

**RTX SKU targeting**:
Run the same job on different cards (or simulate via Options). Use the VRAM reality + adaptive scale + GPU load numbers to decide safe feature combinations for your lowest and highest target RTX hardware.

**Live "what if" during play or visualization**:
Use the console to crank or zero parameters while the simulation is running. See both the visual change and the telemetry consequence instantly.

## Relationship to the 3% Commercial Value

Fast, data-rich iteration and live tools are a major part of what justifies the commercial model for teams that care about calendar time and shipped quality on real RTX hardware.

You spend less time fighting the engine and more time exploring the creative and balancing space, with honest numbers guiding the decisions.

## Related Pages

- [Getting Started](GettingStarted) — how to open the console and run the test modes that produce good telemetry data.
- [For Game Developers](GameDevelopers) — how these tools fit into daily game dev loops.
- [For Datacenter, Visualization & Professional Use](DatacenterPro) — using the same tools for reproducible batch work and monitoring.
- [Core Features & RTX Hardware Fit](Features) — the push constants and observability layer that make live changes + numbers possible.

The console + status + F-keys + one-canvas model are not "nice to have" polish. They are core to the engine's claim of being unusually productive on the hardware you actually deploy to.
