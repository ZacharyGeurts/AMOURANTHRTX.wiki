This is the main after main.

= RTXHandler: RAII-Powered Vulkan RTX Engine – Effortless Ray Tracing Dominance

Elevate your Vulkan development with *RTXHandler*, the header-only powerhouse that transforms complex RTX pipelines into a seamless, leak-proof symphony. Say goodbye to manual resource wrangling and hello to battle-tested RAII wrappers, auto-aligned buffers, and thread-safe context magic. Dual-licensed for indie creators (CC BY-NC 4.0) or commercial titans—contact gzac5314@gmail.com to unlock full potential. Pink photons eternal; dominance assured.

== Why RTXHandler? Bulletproof Simplicity Meets RTX Fury
In a world of dangling handles and memory pitfalls, RTXHandler delivers:

* **Zero-Leak RAII Everywhere**: Our `Handle<T>` template auto-destroys Vulkan objects on scope exit, with optional shredding for small allocations and StoneKey obfuscation for in-flight protection. Log every birth and death—track like a pro.
* **Buffer Bliss**: `UltraLowLevelBufferTracker` spits out gigabyte-scale buffers (64MB to 8GB presets) with device alignment, mapping, and obfuscated handles. No more min-offset headaches; just `uint64_t buf = tracker.make_1G(VK_BUFFER_USAGE_STORAGE_BIT, VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT);`.
* **RTX-Ready Context**: One-call init (`ctx().init(window, w, h);`) bootstraps instance, device, queues, ray tracing extensions, and even async compute. Thread-safe `ready_` flag ensures renderer sync without tears.
* **Global Magic, Zero Boilerplate**: `ctx()` accessor, macros like `HANDLE_CREATE(myBuf, raw, dev, destroyer, size, "MyEpicBuffer")`, and forward-declared helpers for swapchains, BLAS/TLAS builds, and frame rendering.
* **Future-Proofed**: SDL3 integration, GLM vectors, colored logging, and beta Vulkan extensions. Scales from desktop nukes to mobile skirmishes.

Ready to render? Drop this header, call `initContext`, and watch rays fly. *Your engine, unbreakable.*

=== RAII Handles: The Sentinel of Your Vulkan Realm
`Handle<T>` is your RAII guardian—moveable, non-copyable, and destructively precise. Wrap any Vulkan handle with a destroyer lambda, tag it for debugging, and let scope do the rest.

[source,c++]
----
template<typename T>
struct Handle {
    // ... (core: raw T, device, destroyer fn, size, tag)
    
    Handle(T h, VkDevice d, DestroyFn del = nullptr, size_t sz = 0, std::string_view t = "") 
        : raw(h), device(d), destroyer(std::move(del)), size(sz), tag(t) {
        LOG_INFO_CAT("RTX", "Handle created: {} @ 0x{:x} | Tag: {}", typeid(T).name(), reinterpret_cast<uint64_t>(raw), tag);
    }
    
    ~Handle() { reset(); }  // Auto-cleanup: destroy, shred, log, zero.
    
    // Usage: HANDLE_CREATE(swapchain, vkCreateSwapchainKHR(...), device, [](VkDevice d, VkSwapchainKHR s, auto*) { vkDestroySwapchainKHR(d, s, nullptr); }, 0, "MainSwap");
};
----

* **Sell Points**:
  - **Safe Moves**: Steals ownership in `move ctor/assign`; resets source to null.
  - **Validation**: `operator bool()` checks validity; `get()` or `*` for raw access.
  - **Shredding Smarts**: Poisons small handles post-destroy (skips giants >16MB for perf).
  - **Macros for Speed**: `HANDLE_CREATE`, `HANDLE_GET`, `HANDLE_RESET`—type less, code more.

No more `vkDestroy` forgetfulness. RAII ensures every allocation has a funeral.

=== Buffers: Gigascale Allocation, Zero Friction
`UltraLowLevelBufferTracker` is your buffer forge—create, map, destroy with obfuscated IDs. Aligns to device limits (uniform/storage/AS), supports host-visible or device-local, and purges on demand. Presets for lazy devs: `make_4G()` for those VRAM feasts.

[source,c++]
----
struct UltraLowLevelBufferTracker {
    uint64_t create(VkDeviceSize size, VkBufferUsageFlags usage, VkMemoryPropertyFlags props, std::string_view tag);  // Returns obfuscated handle
    void* map(uint64_t handle) noexcept;  // Direct pointer access
    BufferData* getData(uint64_t handle) noexcept;  // Inspect usage, size, memory
    
    // Presets: Add extras like TRANSFER_SRC_BIT
    uint64_t make_1G(VkBufferUsageFlags extra, VkMemoryPropertyFlags props) noexcept {
        return create(1_GB, VK_BUFFER_USAGE_STORAGE_BUFFER_BIT | extra, props, "1G Preset");
    }
    
    // Alignment Magic (via ctx().getBufferAlignment(usage))
    static uint32_t findMemoryType(VkPhysicalDevice physDev, uint32_t typeFilter, VkMemoryPropertyFlags props) noexcept;
};
----

* **Sell Points**:
  - **Obfuscation Built-In**: Handles are XOR'd with StoneKey—probe-proof.
  - **Thread-Safe**: Mutex-guarded map; atomic counters.
  - **Purge Power**: `purge_all()` for hot-reloads; `destroy(handle)` for individuals.
  - **Alignment Auto**: Fixes "offset must be multiple of X" crashes—uses phys props for uniform/storage/AS.

From 64MB scratch pads to 8GB behemoths, buffers bend to your will. Map, fill with GLM matrices, unmap—done.

=== Context: The Heart of RTX Harmony
`Context` orchestrates your Vulkan orchestra: instance to rays, queues to caches. Init once, access everywhere via `ctx()`. Includes blue noise textures, reservoir buffers, and render passes out-of-the-box.

[source,c++]
----
struct Context {
    // Cores: instance_, device_, queues (graphics/present/compute), pools
    // RTX Extensions: vkCmdTraceRaysKHR_, vkCreateRayTracingPipelinesKHR_, etc.
    // Props: rayTracingProps_, physProps_ for alignments
    // Wrappers: blueNoiseView_, reservoirBuffer_, renderPass_ (Handle<VkRenderPass>)
    
    void init(SDL_Window* window, int width, int height);  // Full bootstrap
    void cleanup() noexcept;  // RAII-friendly teardown
    
    [[nodiscard]] bool isReady() const noexcept { return ready_.load(std::memory_order_acquire); }  // Thread-safe flag
    VkDeviceSize getBufferAlignment(VkBufferUsageFlags usage) const noexcept;  // Anti-crash hero
};
----

* **Sell Points**:
  - **One-Stop Init**: Handles extensions, device pick, queue families, even debug messengers.
  - **Accessors Galore**: `ctx().device()`, `ctx().vkCmdTraceRaysKHR()`, `ctx().renderPass()`.
  - **Async Ready**: Compute queue/pool for offloading BVH builds.
  - **Validity Guards**: `isValid()` pre-flight checks; `markReady()` post-init signal.

Global `extern Context g_context_instance; inline Context& ctx() { return g_context_instance; }`—no passing, just using.

== Get Started: Rays in 3 Lines
[source,c++]
----
#include "RTXHandler.hpp"  // Header-only bliss

int main() {
    SDL_Window* win = SDL_CreateWindow("RTX Glory", 1920, 1080, 0);
    RTX::ctx().init(win, 1920, 1080);  // Boom: RTX context live
    RTX::initRenderer(1920, 1080);    // Renderer primed
    // Render loop: RTX::renderFrame(camera, delta);
    RTX::shutdown();  // Auto-cleanup
}
----

== Legacy? Upgraded. Tomorrow? Conquered.
RTXHandler isn't just code—it's your unfair advantage. From BLAS builds to TLAS instances, swapchain recreates to frame deltas, we've got you. https://github.com/[your-repo] for samples. *Join the pink photon revolution.*

// Pink Photons Eternal – Dominance Eternal © 2025 Zachary Geurts