= AMOURANTHRTX Engine — Navigator.hpp (Main Entry Point)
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

navigator.hpp is the main entry point and orchestration layer of AMOURANTHRTX. It initializes SDL, Vulkan, swapchain, pipeline, and the RayCanvas, then runs the eternal loop.

No .cpp file exists — everything is inline in this header. Developers include it and call navigator_main(argc, argv) from their own main.cpp.

== File Location

Navigator/Navigator.hpp

== Overview

This header:

* Initializes SDL subsystems and creates window
* Displays skippable splash screen
* Creates Vulkan instance, surface, logical device, queues
* Sets up transient command pool
* Creates single-image swapchain
* Initializes engine memory (minimal)
* Sets up single compute pipeline (canvas.spv)
* Creates RayCanvas instance (persistent HDR canvas)
* Runs eternal loop: poll events, resize handling, canvas dispatch, blit, present
* Cleans up on exit (RayCanvas, pipeline, SDL)

== Key Functions

showSacrificialSplash()  
Displays short splash window (~3.4s or until input). Uses IMG_Load for icon/texture. Silent fail on missing assets.

EngineMemoryInit()  
Placeholder for future global buffer setup. Currently logs only.

navigator_main(int argc, char* argv[])  
Main engine entry. Called from developer's main.cpp. Returns exit code.

== Eternal Loop Structure

while (true) {
    Poll SDL events (resize, quit, fullscreen toggle)
    raycanvas->onResize(w, h) — recreate HDR if needed
    raycanvas->maybeUpdateCanvas() — dispatch compute + blit + present
    Periodic status print (~1 Hz): resolution, delta time, FPS estimate, VRAM usage
}

Loop exits on SDL quit event.

== Global Objects

std::unique_ptr<RayCanvas> raycanvas  
Persistent canvas object — owns HDR image, descriptors, dispatch logic.

== Initialization Order

1. Install crash handler + start logger
2. SDL init + window creation
3. Splash screen
4. Vulkan instance + surface
5. Logical device + queue selection
6. Transient command pool
7. Swapchain (single image)
8. Engine memory init
9. Pipeline setup (single compute shader)
10. RayCanvas creation
11. Camera reset
12. Enter eternal loop

== Cleanup on Exit

* Destroy RayCanvas (HDR image, descriptors, buffers)
* Shutdown Pipeline (pipeline, layout, descriptor set layout)
* SDL cleanup (window, subsystems)

== Credits

Navigator.hpp — main entry point, SDL/Vulkan init, eternal loop, splash, orchestration — created by  
Zachary Robert Geurts (@ZacharyGeurts)

Email: gzac5314@gmail.com  
X: https://x.com/ZacharyGeurts

AMOURANTH FOREVER 💖