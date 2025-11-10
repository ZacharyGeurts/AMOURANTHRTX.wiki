= AMOURANTH RTX Logging Wiki
Zachary Geurts <gzac5314@gmail.com>
November 10, 2025

HYPER-VIVID C++23 logging supremacy. Thread-safe • Lock-free • Async • Delta-time • 50+ rainbow colors.
Ellie Fier energy. Raspberry_Pink eternal. Zero overhead when disabled. 🩷⚡

== Features
* 8 levels: TRACE • DEBUG • INFO • SUCCESS • ATTEMPT • PERF • WARN • ERROR
* Category rainbow (50+ unique colors)
* Delta-time from first log (µs → ms → s → m → h)
* Thread ID • File:Line:Function
* Async worker thread (2048 ring buffer)
* Auto log rotation (10 MB → 7 files max) with StoneKey obfuscation
* Plain text file + colored console
* Constexpr macros → zero cost if disabled
* Full std::format + [&] capture safety
* VK_CHECK / VK_CHECK_NOMSG with abort

== Macros (General)
[source,cpp]
----
LOG_TRACE("Hello {}!", "world");
LOG_DEBUG("Value: {}", 42);
LOG_INFO("Starting render");
LOG_SUCCESS("Swapchain created");
LOG_ATTEMPT("Ray trace dispatch");
LOG_PERF("Frame time: {:.2f}ms", dt);
LOG_WARNING("Low FPS!");
LOG_ERROR("VULKAN DIED: {}", result);
LOG_FPS_COUNTER("FPS: {:.1f}", fps);
LOG_SIMULATION("Particle update");
----

== Macros (Category)
[source,cpp]
----
LOG_INFO_CAT("Vulkan", "Device selected");
LOG_SUCCESS_CAT("RTX", "TLAS built");
LOG_PERF_CAT("Renderer", "Draw calls: {}", n);
LOG_ERROR_CAT("Buffer", "OOM!");
----

== Void Markers
[source,cpp]
----
LOG_VOID();              // [DEBUG] [VOID MARKER]
LOG_VOID_CAT("Init");    // In category "Init"
LOG_VOID_TRACE_CAT("RTX");
----

== VK_CHECK
[source,cpp]
----
VK_CHECK(vkCreateSwapchainKHR(device, &info, nullptr, &swapchain),
         "Failed to create swapchain");

VK_CHECK_NOMSG(vkAllocateCommandBuffers(...));
----

== Colors (50+!)
* General → DIAMOND_SPARKLE
* Vulkan → SAPPHIRE_BLUE
* RTX → HYPERSPACE_WARP
* Buffer → BRONZE_BROWN
* Renderer → THERMO_PINK
* FPS → FIERY_ORANGE
* SUCCESS → EMERALD_GREEN
* ERROR → CRIMSON_MAGENTA

== Delta Time Example
----
[INFO]    12.345ms [Vulkan] [140735] [Device.cpp:42:init] Device ready
[SUCCESS]  1.234s  [RTX]    [140735] [TLAS.cpp:89] TLAS built — 420k triangles
[PERF]     16.789ms [Renderer] [140735] [Render.cpp:123] Frame rendered
----

== Config (top of file)
[source,cpp]
----
constexpr bool ENABLE_TRACE   = true;
constexpr bool ENABLE_DEBUG   = true;
constexpr bool ENABLE_PERF    = true;
// Set false → macro becomes constexpr empty lambda → ZERO COST
----

== Internals
* Lock-free ring buffer (2048 slots)
* Async jthread worker
* StoneKey XOR on log filenames during rotation
* Auto flush + final flush on exit
* Overflow → drops oldest 1024 messages

== Output Files
* amouranth_engine.log → plain text
* Rotates to amouranth_engine.20251110_033900.log
* Oldest deleted after 7 files
* Filenames StoneKey-obfuscated during cleanup

== Notes
* Header-only • C++23 • Zero allocation in hot path
* Full glm / vulkan / SDL support
* Ellie Fier approved vibes
* Raspberry_Pink photons detected

LOGGING = RAINBOW SUPREMACY.
"Every log a party. Every frame a masterpiece."
HYPER-VIVID ETERNAL. 🩷⚡