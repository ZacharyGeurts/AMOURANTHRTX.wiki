# AMOURANTHRTX (rtx() Singleton) — The Central Context

This header (`AMOURANTHRTX.hpp`) is the heart of the engine. Everything lives behind one global:

```cpp
inline RTX& rtx() noexcept { static RTX ctx; return ctx; }
```

## What `rtx()` Holds

- Vulkan instance, physical device, logical device, surface
- Four queues + family indices (graphics, present, compute, transfer)
- Transient command pool
- Ray tracing pipeline properties
- LAS (acceleration structure) + procedural primitives (`UniversalPrimitive`)
- SBT regions (raygen, miss, hit, callable)
- Thread-safe buffer registry (with device addresses and tags)
- Extension function pointers via `ext()`

Access is global and trivial: `rtx().device`, `rtx().graphics_queue`, etc.

## Required Extensions (hard requirement for hybrid RT)

- `VK_KHR_acceleration_structure`
- `VK_KHR_ray_tracing_pipeline`
- `VK_KHR_ray_query`
- `VK_KHR_buffer_device_address`
- `VK_KHR_deferred_host_operations`
- `VK_EXT_memory_budget`
- Plus swapchain, dynamic rendering, synchronization2

## Key Types

**UniversalPrimitive** (for procedural LAS)
- AABB, transform, type (Plane / Sphere / Cylinder / Cone / WaterPlane), materialIndex, destruction

**VRAMReality**
- `Memory::measureReality()` returns total, driver footprint, safety margin (256 MiB), usable, remaining, max allocs.

## Memory & Buffer Helpers

- `createBuffer(...)` with automatic registration and device address
- `uploadToBuffer`, safe `destroy`
- All buffers tagged for debugging in ELLIE logs

## Extension Loader (`ext()`)

Lazy-loaded on first use after device creation. Provides the KHR ray-tracing and acceleration function pointers.

## Design

- **Single source of truth** for all Vulkan lifetime and global state.
- **Minimal boilerplate** passed around — other modules just call `rtx()` and `ext()`.
- **Security-friendly** — the singleton is part of the guarded "slots".
- **Hybrid-ready** from day one.

See also: [Pipeline](Pipeline) (SBT + pipelines), [RayCanvas](RayCanvas) (TLAS + descriptors), [Navigator](Navigator) (init sequence).

AMOURANTH FOREVER 💖