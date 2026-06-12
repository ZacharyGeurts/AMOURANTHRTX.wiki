# Info & Quick Reference

**Engine**: AMOURANTHRTX (Zero Engine / Navigator)

**Core Tech**: C++23, Vulkan 1.4+, GLSL (compute + full ray-tracing pipeline + RTXGI), SDL3

**The One File**: `Navigator/shaders/compute/CANVAS.comp` (or any sibling). Everything else supports it.

**Key Architectural Ideas**:
- `rtx()` singleton as the single guarded context
- Push constants as the breath (time + camera + living world + analog + digital input + raymarch tuning)
- Distance fields (SDF raymarching) as the primary continuous technique
- Analog methods: continuous float control of the fields via sticks, triggers, and floating parameters
- Sealed TotalTime + rtx() for zero-cost security
- Adaptive resolution + accumulation for practical sub-micron detail
- Hot-swappable `.spv`

**Live Controls**: F1–F8 (see Home or run the engine and watch the logs).

For the high-level sub-micron story and Puny Adept / Tidewalker framing, see `submicro.md` in the SG workspace or the project root README.

AMOURANTH FOREVER 💖