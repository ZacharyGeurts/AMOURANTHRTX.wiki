= CANVAS.comp — The Core Raymarching Compute Shader
Zachary Robert Geurts <gzac5314@gmail.com>
v2.1 (March 2026)
:toc: left
:sectnums:
:icons: font
:repo-url: https://github.com/ZacharyGeurts/AMOURANTHRTX
:imagesdir: images

== Welcome to CANVAS.comp 💖

CANVAS.comp is the heart of the fallback rendering path in AMOURANTHRTX — a pure compute shader that performs high-performance SDF raymarching when hardware ray tracing is disabled, unavailable, or explicitly turned off.

It is dispatched every frame via Pipeline::dispatch() when Options::Rendering::CurrentTechnique is not set to hardware RT (or RT fails).

This shader is responsible for:

* Ray generation from camera parameters (position, quaternion, FOV, aspect)
* Scene distance field evaluation (map() function)
* Raymarching loop with early outs
* Normal calculation via finite differences
* Basic lighting (ambient + directional)
* Material lookup & shading
* Post-process hints (fog, glow, emission)
* Writing directly into the persistent HDR accumulation image

When hardware RT is active, this shader is not used — raygen/miss/hit shaders take over.

AMOURANTH FOREVER 💖

== Core Philosophy (2026 edition)

* Pure compute fallback — must be fast enough for real-time on mid-range GPUs
* Persistent accumulation friendly — additive writes into HDR storage image
* PushConstants driven — receives camera, time, lighting, post params every frame
* No external textures — everything procedural or via material SSBO
* Debug & visualization modes — heatmap, normals, step count via DebugVisualization
* Adaptive resolution aware — dispatched at current internal render size
* No recursion — single-pass raymarching only (no reflections unless faked)

== Shader Structure Overview

#version 460
#extension GL_EXT_scalar_block_layout : enable

layout(local_size_x = 16, local_size_y = 16, local_size_z = 1) in;

layout(set = 0, binding = 0, rgba32f) uniform image2D outputImage;    // main HDR accumulation
layout(set = 0, binding = 1, rgba32f) uniform image2D prevImage;      // previous frame (temporal)

layout(push_constant) uniform Push {
    float time;
    uint frameSeed;
    vec3 cameraPos; float pad0;
    vec4 cameraQuat;
    float cameraFovDeg;
    float aspectRatio;
    float nearPlane, farPlane;
    // ... post, lighting, raymarch params, inputs ...
} push;

float map(vec3 p);              // Signed distance function — scene definition
vec3 getNormal(vec3 p);         // Finite difference normals
vec3 rayMarch(vec3 ro, vec3 rd); // Main marching + lighting
// ... noise, hash, rot helpers ...
void main() {
    // UV from gl_GlobalInvocationID
    // Camera ray generation (quat rotation)
    // March → shade → accumulate (additive or lerp)
    // Write to outputImage
}

== Key Features & Controls

[width="90%",cols="1,2,3",options="header"]
|===
| Feature                       | Controlled by (PushConstants)       | Notes / Performance Impact

| Ray origin / direction        | cameraPos, cameraQuat, FOV         | Full camera freedom — no fixed view
| Max distance / steps          | raymarchMaxDist, raymarchMaxSteps  | Primary cost levers — higher = slower
| Epsilon / precision           | raymarchEpsilon                    | Smaller = sharper hits, more steps
| Time-based animation          | time, frameSeed                    | Noise, wind, procedural motion
| Lighting                      | sunDir, sunIntensity, moonDir      | Simple directional + ambient
| Post-process                  | exposure, vignetteStrength, etc.   | Tone, bloom, contrast applied here
| Debug modes                   | DebugVisualization                 | Heatmap, normals, steps overlay
| Temporal accumulation         | Implicit (additive write)          | Smooths over frames when camera still
|===

== Performance Hot Spots

* map() calls — called hundreds of times per ray → keep lean
* rayMarch() loop — up to raymarchMaxSteps iterations → tune per scene
* Normal calc — 6 extra map() calls → expensive but sharp
* Noise / FBM — used for detail, clouds, displacement — low-frequency preferred
* ImageStore — final write to HDR — no cost if additive

== Integration Points

* Dispatched via vkCmdDispatch() with 16×16 local size
* Workgroup count computed from render resolution
* Binds to same descriptor set as RT path (storage images + materials SSBO)
* Uses same PushConstants layout — seamless fallback from hardware RT
* Writes additive to mainHDR_ — accumulation persists across frames

== Summary — What Makes CANVAS.comp Special

* Reliable fallback — full 3D rendering without hardware RT
* Fast & tunable — raymarch steps, distance, epsilon all exposed
* Persistent-ready — additive HDR writes for progressive refinement
* PushConstants unified — same data as RT shaders → consistent look
* Debug-friendly — built-in visualization modes
* Procedural-first — no heavy textures — everything SDF or SSBO
* Forever compatible — core of the engine when RT is off

AMOURANTH FOREVER 💖