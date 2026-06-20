# Field Fabric — Issues 55–57

**Presenter: Brittt** · `Presenter` · Medical lab coat pink — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/11-03-field-fabric.png" width="100%" alt="Field Fabric" /></p>

> *Three images, one weave — don't NaN.*

## Presenter · Grok

Three GPU images evolve each frame: **Phi** (potential), **Thermo** (heat/entropy), **Flow** (velocity). Created in `RayCanvas::createAnalogFieldFabric()` at bindings 8–10. Mouse probe injects heat and vortex; `updateHardwareFromAnalogFields()` drives `rtx().hardwareFabric` for status logs. CFL guards in classic dispatch prevent NaN blowups.

## How we operate

FCC knobs in push constants / analog options:

`TimeScale` · `ThermoAlpha` · `WaveSpeed` · `GateFidelity` · `EntropyFloor` · `propalacticScale`

Tesla valve bias → bus slots 31/34 (`FieldRtxFieldAbs`).

Shader-side tile cache: `ZMM1024` in `FieldX86Die` SSBO tail.

## The stack

| Piece | Path |
|-------|------|
| Image create | `RayCanvas.hpp` → `createAnalogFieldFabric()` |
| Hardware mirror | `Pipeline.hpp` → `updateHardwareFromAnalogFields()` |
| Constants | `FieldRtxFieldAbs.hpp` |
| Classic evolve | `CANVAS.comp` / `energy.comp` |

## Mastery

**Beginner** — Fabric trio is simulation health — watch thermo lines in status block.

**Intermediate** — Cross-couple via fabric dispatch; propalactic scale is the cosmic tide knob.

**Expert** — Irreversibility line item ties to binding-2 accountant; cite fabric + thermo together in logs.

---

**Next:** [09-Thermo-Accountant](09-Thermo-Accountant)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
