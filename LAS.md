# LAS / Acceleration Structures

When hardware ray tracing is active, the engine builds a Top-Level Acceleration Structure (TLAS) from `UniversalPrimitive` entries so the rays can walk real geometry alongside the distance fields.

## UniversalPrimitive — The Alphabet of Procedural Geometry

```cpp
struct alignas(16) UniversalPrimitive {
    vec4 aabbMin, aabbMax;
    mat4 transform;
    uint type;           // Plane, Sphere, Cylinder, Cone, WaterPlane...
    uint materialIndex;
    float destruction;
};
```

These are uploaded, an AABB buffer is prepared, and `vkCmdBuildAccelerationStructuresKHR` creates the TLAS. The structure is bound at descriptor index 7 and visible to the ray shaders (and useful to compute fallback).

The engine is deliberately procedural-first. No heavy mesh loading is required for the core experience (tinyobjloader is present for optional external assets).

See: [AMOURANTHRTX](AMOURANTHRTX), [RayCanvas](RayCanvas) (TLAS ownership and updates), [Pipeline](Pipeline) (SBT + trace dispatch).

AMOURANTH FOREVER 💖