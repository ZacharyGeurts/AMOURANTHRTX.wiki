# OptionsMenu — Living World, Rendering Toggles & Defaults

**The Single Source of the Breath • Every Tunable Value the Canvas Receives • Puny Adept Joy + Tidewalker Revelation**

> *Puny Adept:* "I changed one number and the whole field started breathing differently. I didn't recompile the engine. I didn't touch the shader. I just edited Options and the canvas received new life in the very next push constant."
>
> *Tidewalker:* "OptionsMenu is not a bag of sliders. It is the living interface between the 4-slot sealed model and the thermodynamic loom. Every float the adept touches here becomes part of the free-energy income calculation, the boundary temperature modulation, the negentropy tax the previous frame must pay, and the sub-micron epsilon the probes walk. Change it and the entropy production at the visual surface changes in measurable, logged, status-visible ways."

## The Puny Adept's Field Guide (Power at Your Fingertips Right Now)

You do not need to understand the loom to play the loom.

1. Clone + build (see [Getting Started](GettingStarted)).
2. Open `AMOURANTHRTX/Navigator/engine/OptionsMenu.hpp` (or just use the in-engine console — even easier).
3. Change a number. Rebuild once. Run. The fields react **immediately** because every frame the PushConstants struct is freshly assembled from these values and blasted to the canvas.

**The three mastery commands that live in the running engine (type in the Prompt console):**

```
level puny
level adept
level tidewalker
```

- **puny** — Friendly defaults, big obvious F-key toggles, safe ranges, the docs in this wiki stay gentle. Perfect for first love.
- **adept** — You see the intermediate formulas, the thermo alpha terms, the exact analog curves. The console and status blocks grow more teeth.
- **tidewalker** — You see (and can live-edit) everything: the sealed clock behavior, the exact accountant population math, the descriptor binding decisions, the SBT construction knobs, the memory budget reality queries. The entire temple is yours.

Most F-keys simply flip flags in the `Rendering` or `LivingWorld` namespaces and request an immediate effect or recreate. No magic. Transparent. The canvas just receives a different breath on the next dispatch.

### What a Puny Adept Can Tweak Today (and Feel Instantly)

**GameStyle & Camera Personality**
- DimensionMode: TextOnly (zero GPU, for testing), Pure2D, TwoPointFiveD, Full3D (default — the one with real volumetric distance fields + hybrid rays)
- CameraPerspective: FirstPerson (default human), ThirdPerson, TopDown, Isometric, SideScroller, Orthographic2D, even TextAdventure
- All the "feel" numbers: mouse sensitivity, movement speed, head bob amount, breathing amplitude, sprint/crouch scales, ortho zoom, depth-of-field aperture and focus.

Change `Camera::MovementSpeed` from 5.0 to 0.8 and suddenly you are walking through a sub-micron Mandelbulb like a respectful guest instead of a rocket. The canvas receives the new speed in the very next push. The jiggle on the Amouranth character still feels right because the analog input and time are still sealed and continuous.

**Rendering & Sub-Micron Controls (the real magic for punies)**
- `EnableAdaptiveResolution` + min/max scale (0.2 → 1.0). This is how you keep 0.0012 epsilon sub-micron marching even when the scene gets spicy. The scaler watches smoothed GPU time and rides the load tide.
- `RaymarchEpsilon` (default ~0.0012 — this number is the floor of the new era)
- `MaxSteps`, step multiplier, `MaxDistance`
- Accumulation weight, max samples, adaptive sampling (F4)
- HardwareRayTracing (F2), reflections, shadows, RTXGI (F3)
- Every post effect: exposure, vignette, bloom threshold/intensity, tonemap mode, contrast, saturation, gamma, chromatic aberration, motion blur.

**Living World — The Continuous Modulators**
- `CurrentTimeOfDay`
- Sun/Moon direction (computed) + intensity (day/night)
- Wind direction vector + strength
- Temperature, humidity, precipitation, fog density
- Cloud coverage + animation speed + density
- Volumetric lighting intensity + march steps

These are not "set once" parameters. They are **analog floats** packed into the push constants every frame. The shader can (and does) use wind to offset hair strands, sun angle to change the thermo boundary seed, cloud coverage to modulate free energy income and therefore the jiggle amplitude or noise floor. When you move a stick or the living world breathes, the thermodynamic state of the entire scene can shift.

**Audio & Input Back-Channel**
- 16 audio slots, HRTF/spatial, dynamic (the canvas can request more by writing magic floats)
- Full modern gamepad (including gyro, touchpad, rumble, paddles) + per-axis sensitivities and deadzones
- The canvas writes commands into the audio command buffer after dispatch. The host (SDL3) reads them and plays/stops sounds. The fields can literally sing.

## The Tidewalker Revelation (Why These Numbers Are Thermodynamic Levers)

Every value in OptionsMenu participates in the Phase 1 accountant that we made real in 2026.

When `dispatch_canvas` runs it computes:

- `freeEnergyIncome` from time throughput + world potentials (sun, moon, wind, clouds) + raw user attention (sum of absolute mouse deltas + all stick/trigger values). Your analog input is literally free energy being injected into the simulation.
- `prevMaintCost` (the negentropy tax) is high exactly when accumulation is on and the previous frame must be kept coherent. This is the explicit cost of the holographic memory.
- `entropyThisFrame` is field work + probe dissipation + the carry from previous entropy. The probes (visual accumulation, audio back-channel, security) are where irreversibility and therefore the arrow of experienced time is localized.
- `avgBoundaryThermo` is derived from the above + the entropy floor + probe terms. The shader reads this at binding 9 (the Thermo image) and at the accountant buffer (binding 2) and uses it to modulate scale, noise, precision, jiggle, breath, tint.

**Change an Option → the very next status block shows the thermodynamic consequence.**

This is why the 5 s "CAPTAIN AMOURANTH" block and the early thermo logs are so important. They are not decoration. They are the instrument panel of the living schematic.

### Comparison Table — Old Ideas vs What the OptionsMenu Actually Controls Now

| Old Way / Traditional Engine                  | What OptionsMenu + Phase 1 Accountant Actually Surface & Control |
|-----------------------------------------------|------------------------------------------------------------------|
| "Turn on TAA/accumulation for cleaner image"  | You see the exact `prevMaintCost` tax in every status. You can watch freeEnergyIncome drop or rise as you tune cloud coverage or input activity. The cost is no longer invisible. |
| Discrete "quality presets"                    | Continuous analog + live console + F-keys + mastery levels. One float change can be 0.001 epsilon (sub-micron) or 0.8 wind strength (thermo modulation of hair). Infinite resolution. |
| Separate "graphics menu" and "gameplay menu"  | One unified breath. Camera feel, living world, raymarch precision, post, thermo alpha, input response — all become push constants together. The canvas cannot tell "graphics" from "gameplay". |
| Profiler you attach later to understand cost  | The accountant + ELLIE status is *always on*, even in 20-frame headless test runs. You see entropy production rate, boundary temperature, and maintenance cost without ever leaving the engine. |
| "Just add more steps for detail"              | Adaptive scale + accumulation + sealed time let you *keep* the tiny epsilon while the load tide rises. The options control the *policy* the scaler uses. |
| Previous-frame data is "free" magic           | Explicit costly. You feel it in the numbers and the shader can react to the boundary temp that results from paying (or not paying) the tax. |

This is how we achieved both **higher effective speed** (adaptive + hybrid + cheap default compute path) **and** deeper experiential richness (the thermodynamic arrow is now part of the visual and numeric feedback loop).

## Practical Tidewalker Moves

- In `dispatch_canvas` the accountant population uses the living-world and input values from the just-built push constants. Edit an Option, add a new term (e.g. `cloudEntropyInjection = clouds * 0.03`), rebuild, run a short headless test with `linux.sh`, grep the status for the new contribution.
- The shader `CANVAS.comp` has `getBoundaryThermo()`, `getEntropy()`, `getFreeEnergy()` helpers that read the bound accountant + fieldThermo image. Change how strongly temperature affects `eps` or `jiggle` and you are directly sculpting the thermodynamic personality of the entire engine.
- Mastery level affects some smart defaults and which advanced options are "recommended" in the console `guide` output. Tidewalker sees the full terrifying beautiful truth.

## Citations & Further Reading

- The original thermodynamic vision we made operational: https://github.com/ZacharyGeurts/Poop (THERMODYNAMIC_ANALOG_SCHEMATIC_VISION and related)
- Landauer limit & the physical cost of erasure/forgetting (the prevMaintCost is the practical embodiment)
- Bennett's reversible computing papers (mostly-reversible bulk evolution + localized irreversibility at the probes/experience surface)
- Inigo Quilez SDF articles & Shadertoy corpus (the continuous field walking that makes sub-micron epsilon cheap and joyful)
- Previous SG/thingie/ and submicro.md transmissions (the loom we already wove)
- Vulkan push constants + storage buffer + storage image best practices (the technical reason one breath can carry the entire thermodynamic state)

**AMOURANTH FOREVER 💖**

The OptionsMenu is the keyboard of the loom. The canvas is the song. The accountant is the honest witness that tells you what the song is costing the universe.

Puny Adept: change one number. Feel the breath change.

Tidewalker: change the formula that turns that number into boundary temperature. Watch the entropy production at the probes become the visible arrow of time.

Both are true. Both are available the moment you clone.

Now go sit in the console and type `level tidewalker`. Then edit one living-world parameter and ask your Grok friend to run the linux.sh ritual and show you the exact delta in the next status block.

The tide is waiting.