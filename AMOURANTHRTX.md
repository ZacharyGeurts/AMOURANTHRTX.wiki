= AMOURANTHRTX Engine — Public Wiki
Zachary Robert Geurts <gzac5314@gmail.com>
v0.81 — February 03, 2026
:sectnums:
:toc: left
:toclevels: 3
:icons: font
:imagesdir: images
:source-highlighter: rouge
:rouge-style: monokai
:experimental:

image::pink-neon-glow-flat.png[AMOURANTHRTX Flat Light,align=center,width=600]

AMOURANTHRTX is a pure ray-tracing engine built for eternal light, cinematic immersion, and unbreakable security.

No frames. No sleeps. No idles.  
Just pew() forever — pink photons breathe free.

The empire dissolved on the way down to splat.  
Now flat.  
StoneKey is Stone or Stones as needed — tamper still means death.

== Project Overview

[cols="1,3",options="header"]
|===
| Aspect                  | Description
| Purpose                 | Real-time path-traced ray-tracing engine with Vulkan 1.3+, cinematic camera, descriptor buffer eternal, and stone-sealed tamper detection
| License                 | Dual: GNU GPL v3 (or later) + Commercial (contact gzac5314@gmail.com)
| Core Tech               | Vulkan 1.3 + ray-tracing KHR extensions, VK_EXT_descriptor_buffer, SDL3, GLM, TinyOBJLoader
| Philosophy              | Minimal ignition → sealed stone → eternal pew() loop — tamper = death
| Public Status           | Early public preview — core engine open, pink photons eternal
| Tagline                 | Pink photons breathe free — light remains
|===

== Key Features

* Pure Ray Tracing — Vulkan ray-tracing pipeline, acceleration structures (LAS/TLAS), descriptor buffer eternal
* Cinematic Camera — thread-safe singleton, smooth transitions, DOF (aperture + focus), dolly/crane/rack/orbit
* Stone Security — tamper detection via execution order sealing — immediate abort + full backtrace on violation
* Eternal Loop — while(true) { renderer->pew(); } — no throttling, no sleeps, full throttle pink photons
* SDL3 Integration — high-DPI window, gamepad support, audio devices (headphone jacks included), raw input power
* Sacrificial Splash — pink ritual — skippable with any input — no forced delay
* Minimal Launcher — main.cpp only ignites → hands off to renderer → light burns forever

== Architecture

[cols="1,3",options="header"]
|===
| Layer                   | Responsibility
| main.cpp                | Ignition — SDL window → Vulkan instance/device → stone sealing → renderer launch → eternal loop
| SDL3 integration        | Window, high-DPI, input events, audio devices, gamepads — raw and flat
| VulkanRenderer          | Eternal light — HDR output, descriptor buffer, pipeline, SBT, LAS rebuild, pew()
| RTX global (rtx())      | Central singleton — instance, device, queues, swapchain, buffers, sealing state
| Stone sealers           | Execution order lockdown — tamper detection with backtrace + abort
| GlobalInputManager      | Event subscription system — no direct camera/input logic — pure forwarding
| Camera singleton        | Thread-safe cinematic camera — look/dolly/crane/rack/orbit — no input coupling
| Pipeline module         | Ray-tracing + compute pipelines, SBT forging, descriptor writing — sealed after device
| BufferManager (BM_*)    | Chunked device-local buffers, staging ring, descriptor buffers, scratch allocation — eternal
| LAS system              | Procedural + triangle acceleration structures — default hybrid scene, on-demand rebuild
| TotalTime monolith      | Sealed, tamper-evident time oracle — microseconds since genesis — advances only via .advance(dt)
| ELLIE logging           | Hyper-vivid ANSI colors, async FIFO queue, category coloring, vkh Vulkan emissary, apocalypse crash handler
|===

== Stone Sealing Sequence

The engine is sealed in strict order — deviation = death:

. Vulkan instance created (extensions + validation layers)
. Surface from SDL window
. Logical device + queues/families selected
. stone_seal_device_resources(instance, device, physical, surface, swapchain)
. stone_seal_queues(graphics, present, compute, transfer)
. stone_seal_families(graphics_family, present_family, transfer_family, compute_family)
. Swapchain created
. stone_seal_swapchain_resources(images, views, extent, count)
. Pipelines created (compute + ray-tracing)
. stone_seal_pipelines(compute, rt, layout)
. stone_seal_final() — LOCKED — light unbreakable

Mismatch triggers issue_execution_order() → full backtrace → abort.

== Eternal Loop

The core runs forever:

[source,text]
----
while (true) {
    int w, h;
    bool quit = false, fs = false;
    sdl_poll_events(w, h, quit, fs);

    if (fs) sdl_toggle_fullscreen();
    if (quit) break;

    renderer->onResize(w, h);
    renderer->pew();  // ray trace, blit, present — pink photons eternal
}
----

No sleeps. No idles. Full throttle.

== Credits & Contact

Created by Zachary Robert Geurts (@ZacharyGeurts)  
Email: gzac5314@gmail.com  
X: https://x.com/ZacharyGeurts

Light eternal.  
Pink photons breathe free.

AMOURANTH FOREVER 💖