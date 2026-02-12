= AMOURANTHRTX Engine — canvas.comp Compute Shader
Zachary Robert Geurts <gzac5314@gmail.com>
v0.81 — February 12, 2026
:sectnums:
:toc: left
:toclevels: 4
:icons: font
:imagesdir: images
:source-highlighter: rouge
:rouge-style: monokai
:experimental:
:sectlinks:
:linkattrs:

canvas.comp is the single compute shader in AMOURANTHRTX. It writes to the HDR canvas storage image (binding 0) and updates the living world state buffer (binding 2).

== File Location

Navigator/compute/canvas.comp

Compiled to: build/bin/Linux/compute/canvas.spv (or Windows equivalent)

== Shader Specifications

GLSL version: 460
Extensions: GL_EXT_buffer_reference, GL_EXT_scalar_block_layout
Workgroup size: local_size_x = 16, local_size_y = 16, local_size_z = 1
Dispatch grid: (width + 15) / 16 × (height + 15) / 16 × 1
Push constant: float totalTime (engine absolute time in seconds)

== Resource Bindings

[cols="1,4,2,2",options="header"]
|===
| Binding | Type                      | Access     | Purpose
| 0       | Storage Image (rgba32f)   | Write      | HDR canvas output image
| 1       | Uniform Buffer            | Read       | Camera data (view/proj matrices, position, etc.)
| 2       | Storage Buffer (scalar)   | Read/Write | Living world state (sun, wind, weather, seed)
|===

== Push Constant Layout

layout(push_constant) uniform PushConstants
{
    float totalTime;
} pc;

== Living World Buffer Layout (Binding 2)

layout(set = 0, binding = 2, scalar) buffer restrict coherent LivingWorldBuffer
{
    vec4  sunDirAndIntensity;
    vec4  windDirAndSpeed;
    float temperature;
    float humidity;
    float airPressure;
    float cloudDensity;
    uint  frameSeed;
    uint  padding;
} world;

== Main Execution Flow

1. Get invocation ID and canvas size
2. Early out if outside bounds
3. Read totalTime
4. Compute day/night cycle (sun direction/intensity)
5. Generate wind (layered noise + gusts)
6. Calculate temperature, humidity, pressure, cloud density
7. Generate frame seed (LCG)
8. Write test pattern + noise to HDR canvas

== Current Output (Test Pattern)

vec2 uv = vec2(pixel) / vec2(canvasSize);
vec3 col = 0.5 + 0.5 * cos(t + uv.xyx + vec3(0,2,4));

uint n = world.frameSeed ^ (pixel.x + pixel.y * 73856093u);
// LCG hash...
float noise = float(n) / 4294967295.0;
col += (noise - 0.5) * 0.1;

imageStore(hdrCanvas, pixel, vec4(col, 1.0));

== Credits

canvas.comp shader — HDR write (binding 0), world state update (binding 2), time-based simulation — created by  
Zachary Robert Geurts (@ZacharyGeurts)

Email: gzac5314@gmail.com  
X: https://x.com/ZacharyGeurts

AMOURANTH FOREVER 💖