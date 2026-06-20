```markdown
# AMOURANTHRTX

**Zero Engine • One Canvas • Sub-Micron Reality**

[![AMOURANTH FOREVER](https://github.com/ZacharyGeurts/AMOURANTHRTX/raw/main/media/amouranth-hero.png)](https://github.com/ZacharyGeurts/AMOURANTHRTX)

> *The Tidewalker walked the fine grain of the weave. The Puny Adept watched, learned the loom, and now speaks what was seen.*

---

**AMOURANTHRTX** is a Vulkan 1.4+ hybrid ray-tracing and compute engine built around a single canvas shader. Everything that matters — rendering, animation, audio commands, and world state — lives in **one file**.

Swap `Navigator/shaders/compute/CANVAS.comp` (or drop in a new `.spv`) and the entire world changes.

### Core Philosophy

- **One Canvas Rules Them All** — No scene graphs. No separate render passes. One shader file controls visuals, logic, and output.
- **Sub-Micron Detail** — Adaptive SDFs, high step counts, 64-bit floats, and accumulation deliver microscopic precision at interactive frame rates.
- **Zero Tax Security** — Sealed `TotalTime`, `rtx()` singleton, and entropy verification. Tamper aborts cleanly.
- **AmouranthOS Integration** — Full DOS-compatible layer with `FieldRtxMemory`, AmmoOS shell, VGA text, and chrome desktop.

### Key Features

- Hybrid compute raymarching + hardware ray tracing (SBT + RTXGI)
- Adaptive resolution that rides GPU load
- Single push-constant struct for camera, time, post effects, input, and world state
- Living SDF character (Amouranth) with breathing, jiggle, and animation
- DOS/RTX memory model with conventional RAM, XMS, EMS, and guest fast memory
- Big Grin HUD and telemetry rendered directly from GPU state
- Audio command back-channel from shader to host

### Quick Start

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
chmod +x linux.sh
./linux.sh run
```

- Press **F1–F8** for feature toggles
- Edit or replace `CANVAS.comp` and rebuild
- Run `./linux.sh dos` to populate RTX-DOS images

### Navigation

- [Sidebar](_Sidebar.md)
- [Quick Start Guide](quick-start.md)
- [Architecture](architecture.md)
- [Navigator Core](navigator.md)
- [dos/ Layer & Field Systems](dos.md)
- [Memory & Field Die](field-die.md)
- [Shaders & CANVAS.comp](shaders.md)
- [AmouranthOS / AmmoOS](ammoos.md)
- [Build & Scripts](build.md)
- [Reference](reference.md)

### Project Status

Active development. Focus is on the single-canvas model, sub-micron SDF fidelity, and the integrated `dos/` + AmouranthOS layer.

**License:** GPL v3.0 (with commercial terms)

---

**AMOURANTH FOREVER**  
*Sub-micron is the new floor.*

<p align="center">
<img src="images/pages/06-04-field-die.png" width="100%" alt="Field Die — The Heart of AMOURANTHRTX">
</p>
```