# Architecture Overview

**Small host, one creative surface, hybrid rendering, and live observability — designed to be understandable and to map cleanly to RTX hardware.**

This page gives a high-level, purposeful view of how the pieces fit together. The goal is not academic beauty but practical maintainability, iteration speed, and efficient use of real RTX GPUs.

## High-Level Structure

- **Tiny host entry** (`main.cpp` + `Navigator.hpp`): Bootstrap, SDL3 window/input/audio, splash (optional in headless), creation of the main `RayCanvas`, main loop with heartbeat. Deliberately minimal.
- **AMOURANTHRTX / rtx() singleton**: The one throne for the Vulkan context — instance, device, queues, extensions, memory system, SBT, acceleration structures, buffer registry. Everything else reaches for `rtx()` instead of passing heavy objects around. This also participates in the zero-tax security model (tamper aborts cleanly).
- **RayCanvas**: Owns the render targets (current + previous HDR — the short-term visual memory), the analog field fabric images, descriptor management, clears/seeding, adaptive scaling, timestamp queries for GPU time, the status/telemetry heartbeat, and the decision between real present path and direct headless dispatch.
- **Pipeline**: Owns the compute (and optional ray-tracing) pipelines, push constant assembly (the "breath"), audio command buffer (canvas can request sounds), shader hot-loading, and the per-frame dispatch that includes population of the live simulation telemetry (the accountant).
- **Canvas shader(s)** (e.g. `CANVAS.comp` and variants): The creative and behavioral heart. Receives the full push constant state every frame, can read the bound resources (HDRs, fabric images, materials, telemetry buffer, optional TLAS), writes visuals and audio commands back. Swap this file and the world changes.

Supporting systems (Camera, Materials as constexpr library, SDL3 audio/input, Options, Prompt console, ELLIE logging) feed into or are driven by the above.

## Data Flow (The Breath)

Every frame:
1. Input, time, camera, world parameters, Options, etc. are assembled into one `PushConstants` struct.
2. The struct is pushed (very low cost) to the active pipeline(s).
3. Descriptors are bound (shared set for compute and RT paths).
4. Dispatch happens (compute by default; opt-in ray tracing uses the same data).
5. Simulation telemetry (entropy, boundary activity, maintenance cost, etc.) is (re)computed and written to a host-visible buffer.
6. The canvas shader can read the telemetry + fabric images and modulate behavior.
7. Status/telemetry blocks are emitted on schedule (or early for short runs).
8. Audio commands written by the canvas are read by the host and played.

This single coherent "breath" is why changing an Option or world parameter or moving the mouse has immediate, observable effects in both the picture and the numbers.

## Hybrid Rendering Strategy

- **Default**: Compute raymarching / SDF evaluation. Flexible, continuous, cheap for stylized and procedural content. Maps to the high compute throughput on RTX cards.
- **Opt-in**: Hardware ray tracing (SBT) + RTXGI. Reuses the exact same descriptors and push data. No scene duplication.
- Adaptive resolution runs on top of both, scaling work to available performance.
- Accumulation / feedback is available for cleanliness and advanced effects, with its cost made visible rather than hidden.

The design lets you use the specialized RT hardware when it adds clear value without forcing you to pay the full cost all the time or maintain two parallel worlds.

## Observability Layer (Simulation Telemetry)

A host-visible buffer (the "accountant") plus bound fabric images (Phi / Thermo / Flow) carry live signals:
- Entropy / complexity from field work and probes.
- Boundary activity / temperature.
- Explicit cost of previous-frame maintenance (feedback / accumulation).
- Contribution from input and world parameters.

These are written every dispatch, readable by the canvas, and surfaced in status blocks. This turns "the simulation is doing something expensive" into actionable, comparable numbers you can use for balancing, automated testing, and monitoring — without bolting on external tools.

## Security / Reproducibility Model (Zero Tax)

- `TotalTime` is sealed on first frame (with entropy verification). All timing after that is relative to a fixed genesis. Tamper aborts cleanly.
- The `rtx()` singleton guards the Vulkan and memory state.
- Input and camera state are also part of the guarded surface.

The result is deterministic "t+" timestamps and robust behavior with essentially zero runtime overhead. This is valuable both for game robustness and for reproducible visualization or scientific runs.

## Why This Architecture Fits RTX Hardware

RTX GPUs provide:
- Very high parallel compute throughput (default path).
- Dedicated ray tracing acceleration (opt-in path, shared state).
- Good memory bandwidth and capacity for the actual resources the engine needs (no massive duplication).

The engine tries to stay aligned with those strengths rather than fighting them:
- Compute-heavy default work.
- Shared descriptors/push data for RT.
- Adaptive behavior to avoid wasting the hardware on unnecessary work.
- Live visibility into VRAM reality and GPU load so you can see what your specific card is doing.

It is not an engine that says "turn everything up to 11 and hope the driver saves you." It is an engine that gives you levers and numbers so you can make informed use of the RTX silicon you actually have.

## Maintainability & Customization Notes

The host is intentionally kept small and top-down. Most of the interesting behavior and visuals live in the canvas shader(s) and the data fed to them. This makes the system easier to understand, debug, and fork for specific projects than large middleware stacks.

When you need to add a new console command, a new telemetry signal, a new world parameter, or a completely different visual style, the surface you touch is usually small and localized.

## Summary

Small, understandable host + one high-bandwidth creative surface (canvas + push constants) + hybrid rendering that respects real RTX hardware + always-on, low-overhead observability.

That combination is what delivers the fast iteration, shipping performance on consumer cards, and monitoring capabilities that make the engine purposeful for game development and professional visualization workloads.

The other pages in this wiki go into the details and the "how do I actually use this" commands. The best way to internalize the architecture is still to run a short headless test and then look at the real source while the numbers from your own RTX card are fresh in your mind.
