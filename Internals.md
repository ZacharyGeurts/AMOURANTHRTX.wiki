# Internals & Legacy Components

Many older files in the history (BufferManager, InputManager, MeshLoader, Renderer, RTXHandler, PipelineManager, Houston, Extensions, VulkanCore, etc.) reflect earlier architecture explorations.

The current engine consolidates almost everything into a few clean pieces:

- `rtx()` singleton + supporting namespaces in AMOURANTHRTX.hpp
- RayCanvas (hybrid renderer, adaptive scaling, descriptors, HDR targets, field walking loop)
- Pipeline (push constants as the breath, dispatch, SBT, audio back-channel, hot-swap loader)
- ELLIE (logging + the sealed TotalTime clock)
- Small focused headers (Camera, Materials, OptionsMenu, SDL3)

For the authoritative living state of the sub-micron engine, read the headers listed in the sidebar and the source under `Navigator/engine/`.

This wiki is being kept in sync with the current fields-and-analog reality.

AMOURANTH FOREVER 💖