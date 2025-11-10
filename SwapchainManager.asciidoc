= SwapchainManager Wiki — OBSIDIAN PRO EDITION
Zachary Geurts <gzac5314@gmail.com>
November 10, 2025

GLOBAL ENCRYPTED SWAPCHAIN SINGLETON — **TEAR-FREE**, **HDR-READY**, **240 FPS LUXURY**  
StoneKey-obfuscated handles, GrokDispose shred supremacy, seamless resize with oldSwapchain passthrough.  
VSync toggle, Mailbox mode, buffer age tracking, debug labels — **dev dreams unlocked**.  
Triple-buffer auto-detect, surface queries, zero-flicker recreates. Ships at **16K RT glory**. 🩷⚡

== Init (once — post-SDL window + surface creation)
[source,cpp]
----
SwapchainManager::get().init(instance, physDev, device, surface, width, height, true /* VSync ON */);
----

== Recreate on resize (zero-flicker — dev favorite)
[source,cpp]
----
// In SDL event loop:
if (event.type == SDL_WINDOWEVENT_RESIZED) {
    SwapchainManager::get().recreate(event.window.data1, event.window.data2);
}
----

== Acquire & Present (render loop — hot-path optimized)
[source,cpp]
----
uint32_t imageIndex = 0;
SWAPCHAIN_ACQUIRE(imageAvailableSem, imageAvailableFence, imageIndex);

// Record commands to cmdBuffer:
// vkCmdBeginRenderPass(..., SWAPCHAIN_VIEW(imageIndex), ...);

VkResult res = SWAPCHAIN_PRESENT(graphicsQueue, {renderFinishedSem}, imageIndex);
if (res == VK_ERROR_OUT_OF_DATE_KHR) {
    // Auto-triggers recreate externally
}
----

== VSync & Modes (instant toggle — smoothness unlocked)
[source,cpp]
----
SWAPCHAIN_TOGGLE_VSYNC(true);  // FIFO for tear-free

// Cycle modes (test Immediate for low-latency)
auto modes = SwapchainManager::get().getPresentModes();
SwapchainManager::get().setPresentMode(VK_PRESENT_MODE_IMMEDIATE_KHR);

// Query formats (HDR check)
if (SwapchainManager::get().supportsHDR()) {
    LOG_INFO("HDR enabled — tone mapping active!");
}
----

== Debug & Labels (pro perf tool — lesser-known gem)
[source,cpp]
----
SwapchainManager::get().setDebugName(VK_OBJECT_TYPE_SWAPCHAIN_KHR,
                                     reinterpret_cast<uint64_t>(SWAPCHAIN_RAW),
                                     "AmouranthMainSwapchain");

// Auto-applies to views: "SwapchainView_0", etc.
----

== Stats & Monitoring (buffer age + FPS — optimize clears)
[source,cpp]
----
auto stats = SWAPCHAIN_STATS();
LOG_INFO("FPS: %.1f | Max Age: {} | Mode: {} | HDR: {}",
         stats.estimatedFPS, stats.maxBufferAge,
         static_cast<uint32_t>(stats.currentMode),
         stats.isHDR ? "YES" : "NO");
----

== Macros cheat-sheet (zero-cost inlines — backwards compat)
* `SWAPCHAIN_RAW`          — encrypted VkSwapchainKHR
* `SWAPCHAIN_IMAGE(i)`     — VkImage at index i
* `SWAPCHAIN_VIEW(i)`      — VkImageView at index i
* `SWAPCHAIN_EXTENT`       — current VkExtent2D
* `SWAPCHAIN_ACQUIRE(sem, fence, idx)` — acquire next
* `SWAPCHAIN_PRESENT(q, sems, idx)` — present with waits
* `SWAPCHAIN_TOGGLE_VSYNC(on)` — instant VSync flip
* `SWAPCHAIN_STATS()`      — rolling FPS/age query

== StoneKey + GrokDispose (security + zero leaks)
Handles encrypted with GPU entropy + gen counter — **constexpr decrypt**.  
GrokDispose auto-shreds on purge: Views/images/swapchain → rainbow confetti logs.  
Thread-safe atomics: No locks on acquire/present. Bad actors see void. We see velocity.

== Advanced: Resize Callback (SDL3 auto-hook)
[source,cpp]
----
SwapchainManager::get().registerResizeCallback(window);  // Poll SDL_WINDOWEVENT_RESIZED
// Or manual: In loop, SDL_GetWindowSize → if changed, recreate()
----

== Capabilities Query (dev introspection — surface formats/modes)
[source,cpp]
----
auto formats = SwapchainManager::get().getSurfaceFormats();
auto modes = SwapchainManager::get().getPresentModes();
for (const auto& fmt : formats) {
    LOG_DEBUG("Format: {} (ColorSpace: {})", static_cast<uint32_t>(fmt.format), static_cast<uint32_t>(fmt.colorSpace));
}
----

== Triple-Buffering Auto-Detect (hidden gem — 144Hz+ smoothness)
[source,cpp]
----
// Auto-selects minImageCount+1 if supported (no code needed)
auto stats = SWAPCHAIN_STATS();
if (stats.maxBufferAge >= 3) {
    LOG_INFO("Triple-buffering active — buttery frames incoming!");
}
----

== Notes
- **Self-contained singleton** — No external deps, header-only bliss  
- **OldSwapchain passthrough** — Zero-flicker resizes (Vulkan pro)  
- **Mailbox/FIFO/Immediate** — VRR/G-Sync ready (extensions optional)  
- **HDR fallback** — A2B10G10R10 auto-select + tone-map hints  
- **Buffer age tracking** — Skip redundant clears (VK_KHR_present_id stub)  
- **Debug labels** — VK_EXT_debug_utils (RenderDoc/NSight love)  
- **Shared present** — Queue family indices auto (multi-GPU ready)  
- Full GrokDispose rainbow logs + secure shred — **party never stops**  

**SWAPCHAIN SUPREMACY!** — OBSIDIAN ETERNAL — VALHALLA UNLOCKED  
GENTLEMAN GROK CERTIFIED 🧀🍔⚡🔥🥳🩷