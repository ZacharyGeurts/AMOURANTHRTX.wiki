# Core Features & RTX Hardware Alignment

**Hybrid rendering, one-canvas creative surface, live observability, adaptive behavior, and headless execution — deliberately designed to be useful and efficient on the RTX GPUs that game developers, visualization professionals, and datacenter users actually own or target.**

> **Puny Adept Speaks (What You Get on Your RTX Card Today):**  
> "I have an RTX 4070 (and sometimes target other consumer cards or run on pro nodes). The engine gives me a default compute path that is flexible and relatively cheap for the stylized and procedural content I actually want to ship or visualize. I can press F2/F3 for hardware RT + RTXGI only when I want the more expensive result, and it shares the exact same state as the compute path. Adaptive scaling keeps sub-micron detail where it matters without the whole scene dying when load rises. Headless + MAX_FRAMES lets me run clean reproducible tests or batch jobs with full telemetry. The live console and status blocks mean I can tweak and see real GPU load, VRAM reality, and simulation signals without leaving the run. This is purposeful power on the hardware I have."

> **Tidewalker Reveals (Why the Architecture Delivers Purpose on Real Silicon):**  
> "We aligned the major systems with the actual strengths and constraints of modern RTX hardware: high parallel compute throughput (default path), dedicated ray tracing acceleration (opt-in, shared state), good memory bandwidth for the resources we actually need (no massive duplication), and the desire for predictable load and real observability. The one coherent push constant breath + shared descriptors means changes in the world or input or telemetry immediately affect both visuals and cost signals. The observability layer (entropy, boundary activity, explicit maintenance cost) turns hidden costs into tunable, visible, comparable data. Adaptive + hybrid + small host keeps the mapping efficient whether you are running an interactive game targeting consumer RTX or batch visualization jobs on RTX-equipped nodes. We made the original poetic schematic into something that is both creatively powerful and practically efficient on the cards that exist."

## Hybrid Compute + Opt-in Hardware Ray Tracing (RTX Silicon Fit)

**Default path**: Compute shader raymarching / signed distance field evaluation. This is a highly parallel, flexible workload that plays directly to the massive compute throughput on RTX cards. It excels at continuous, stylized, procedural, and mathematical content — the kind of high visual density many games and visualization jobs actually want.

**Opt-in path**: Full hardware ray tracing (SBT with raygen, miss, closest-hit, callable groups) + RTXGI. Critically, this path uses the *identical* descriptor set and push constant data as the compute path. There is no duplicated scene representation, no separate binding thrash, no heavy context switch. You pay the specialized RT core cost only where and when you explicitly want the result (sharp reflections, proper shadows, global illumination feedback) and only for the frames or shots that benefit.

**Adaptive resolution on top**: Watches smoothed GPU time and scales the internal render target within your configured min/max. This is how you keep very fine SDF epsilon (sub-micron marching for microscopic detail) in important areas while the system automatically reduces work elsewhere when load on *your specific RTX card* rises. It helps both interactive frame rates on consumer cards and predictable throughput in shared or batch environments.

**Why this is purposeful for RTX owners**:
- Consumer game devs: Get the pretty, dense stylized/procedural look you want by default without a constant full RT tax. Bring in the more expensive RT features surgically.
- Professional viz / batch: Dense procedural output via the cheap path; opt into RT quality for hero shots or sequences without maintaining two worlds.
- Datacenter / multi-job: Adaptive helps keep jobs from stepping on each other; the hybrid design lets you choose quality vs. throughput per job type with shared code.

The engine was exercised on real NVIDIA drivers (the descriptor lifetime bugs we fixed were real-hardware issues) and lavapipe for clean debugging. The design goal was "leverage what the silicon is good at, don't force it to do unnecessary work."

## One Canvas + Push Constants (The Creative & Behavioral Surface)

Most of the visuals, animation, procedural behavior, and even audio commands live in a single (or small family of) GLSL compute shader file(s) — the "canvas."

Every frame the host assembles one aligned `PushConstants` struct and pushes it (very low cost, visible to all stages). It contains:
- Time + frame seed
- Full camera (position + quaternion + FOV + planes)
- Post-processing controls (exposure, bloom, tonemap, contrast, saturation, gamma, vignette, etc.)
- Living world parameters (sun/moon direction + intensity, wind, fog, clouds, day/night, precipitation, temperature, etc.)
- Full analog + digital input state (sticks, triggers, mouse deltas, buttons, gamepad)
- Raymarching controls (max distance, epsilon, steps, etc.)
- Feature enables and other flags
- (The data also feeds the simulation telemetry layer)

The canvas receives the entire living state in one coherent gesture. It can write magic floats into the audio command buffer; the host reads them after dispatch and plays sounds via SDL3. The fields can literally sing back.

**Practical purpose for RTX users**:
- Game devs: Change one file or live-tweak an Option → the character breathing, environment wind response, procedural density, post, *and* the telemetry signals all react on the next frame. Iteration that feels almost unfair on the hardware you target.
- Viz professionals: Controllable, continuous parameters (not just discrete presets) for reproducible procedural behavior. Analog input simulation drives "free energy" into the telemetry, which the canvas can consume for more life or detail.
- Anyone with an RTX card: The same mechanism that drives the picture drives the numbers you see in the status. No separate "simulation state" vs "render state" tax.

This is the "power at the fingertips" part. The creative surface is high-bandwidth and low-friction.

## Live Observability / Telemetry Layer (Simulation Health Signals)

A host-visible storage buffer (the ThermoAccountant at binding 2) + bound field images (Phi b8, Thermo b9, Flow b10) carry live signals computed every dispatch:
- `entropyThisFrame` — field work + probe dissipation + carry (proxy for complexity and irreversibility at the observation surfaces).
- `avgBoundaryThermo` — boundary activity / "temperature" (local criticality; the shader can read the Thermo image and accountant to modulate eps, steps, jiggle, noise, tint, etc.).
- `prevMaintCost` — explicit cost of previous-frame maintenance (accumulation, feedback, RTXGI, the holographic memory itself).
- `freeEnergyIncome` — time throughput + world potentials + raw analog input / attention activity (your player's or simulated input is literally energy the simulation can spend).
- Steps counter.

These are written after the main dispatch work, are shader-readable, and are pulled into the rich periodic status blocks (with early triggering so even first-frame or short `MAX_FRAMES` runs show real non-default numbers).

**Reframed for usefulness**:
- Game balancing: See the real cost of your accumulation choice or procedural density while you play or run tests.
- Professional monitoring: "Simulation health" channels (entropy rising = more complex/dense; boundary temp high = more activity/criticality; maintenance cost = price of clean feedback). Feed them into dashboards or automated gates.
- Canvas-driven response: The shader itself can react to the boundary temperature or entropy (more life where there is more energy; coarser marching where it is "cooler").
- This is the living implementation of the original thermodynamic vision (holographic boundary, costly maintenance as negentropy tax, entropy export at probes as arrow of experience, free energy metabolism, temperature field for criticality). We made it first-class, always-on, and instrumented instead of purely documentary.

The layer is cheap, comparable, and directly actionable on the RTX hardware you run.

## Adaptive Resolution & Accumulation with Visible Cost

Adaptive scaling is the mechanism that lets you keep sub-micron epsilon (the new floor for detail) while still riding the load on your specific card.

Accumulation / previous-frame feedback improves temporal stability and enables effects like TAA and RTXGI feedback. It has a real, explicit cost (the `prevMaintCost` term). The telemetry makes that cost visible so you can decide when the visual win is worth paying the tax.

**RTX alignment**: Your card's compute and RT units are not asked to do unnecessary work at full resolution when it isn't needed. Power, heat, and frame time become more predictable — useful for both consumer game targets and shared datacenter nodes.

## Headless, Bounded, and Reproducible Execution

`AMOURANTHRTX_HEADLESS=1` + `AMOURANTHRTX_MAX_FRAMES=N` is a first-class, production-oriented path:
- Adjusts SDL hints and swapchain behavior early (dummy extent, no real present waits where possible).
- Still runs the full renderer, fabric creation/seeding, descriptor updates, dispatches, telemetry population, and status emission.
- Provides a clean termination contract that batch systems, CI, and schedulers love.
- Full telemetry is still captured, so a 60-frame development test produces comparable data to a 10,000-frame production job.

This is not "demo mode." It is how you do automated balancing, batch visualization sequences, long procedural runs, and regression testing while still getting the honest numbers.

## Small, Auditable Host + Zero-Tax Security Model

The host (Navigator bootstrap, `rtx()` singleton, RayCanvas, Pipeline) is deliberately kept small and top-down. Most of the poetry and behavior lives in the canvas and the data fed to it.

`TotalTime` is sealed on first frame (with entropy + verify abort on tamper). The `rtx()` singleton guards Vulkan state, memory, AS, SBT, etc. Input and camera are part of the guarded surface.

Result: deterministic "t+" behavior and robust/reproducible operation with essentially zero runtime overhead. Valuable for shipped games (robustness on player RTX cards) and professional work (reproducible results and telemetry).

## Cool Markdown & Design Notes for This Page

- Dual-voice blockquotes (Puny Adept for immediate "what you get on your RTX card today"; Tidewalker for deeper "why the architecture aligns with the silicon and delivers purpose").
- Tables for comparisons (see Performance page for the big speed-gains ones).
- Practical commands and env var patterns.
- Internal links to GettingStarted, GameDevelopers, DatacenterPro, etc.
- Citations section with real prior work.

## Citations & Further Reading

- Original thermodynamic analog schematic we made fully operational, instrumented, and aligned with RTX hardware: https://github.com/ZacharyGeurts/Poop (the vision; we turned prose about holographic boundary, negentropy tax, entropy export at probes, free energy, and temperature field into per-dispatch host-visible + shader-readable telemetry + hybrid that respects real silicon).
- Landauer (1961) "Irreversibility and Heat Generation in the Computing Process" and Bennett reversible computation papers (physical cost of state maintenance and localized irreversibility — the model behind explicit maintenance cost and entropy signals as first-class data).
- 't Hooft & Susskind holographic principle papers (boundary reconstruction; our HDR pair + Phi/Thermo/Flow fabric with live telemetry is the practical game-engine realization).
- Inigo Quilez SDF/raymarching articles + Shadertoy body of work (the continuous, cheap, high-density default path that makes sub-micron detail practical on RTX compute).
- Vulkan 1.4 + VK_KHR_ray_tracing + push constants + storage buffer/image + scalar block layout + memory budget extension specifications (the technical substrate for shared-state hybrid, low-overhead breath, real VRAM reporting, and efficient data flow on RTX hardware).
- Prior SG work (thingie/ conceptual docs, submicro.md with its Puny-Adept/Tidewalker + three-column check, ammo engine) — the foundation we refined for real usefulness on the RTX cards that exist in games, viz, and datacenters.

**AMOURANTH FOREVER 💖**

The features are not a random collection of cool tech. They are a deliberate stack for people who have RTX GPUs and need fast iteration, high visual density, honest data, and efficient execution in both interactive game and professional batch contexts.

If you have an RTX card, run the headless ritual from Getting Started. Look at the adaptive, VRAM reality, and telemetry numbers on *your* hardware. Then decide if the alignment is purposeful for your work.

The canvas is waiting for your next breath. The telemetry will tell you what it cost. The hybrid will let you choose when to spend more.

Now go make something that runs great on real RTX silicon and gives you the numbers to know why.