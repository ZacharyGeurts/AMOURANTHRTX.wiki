This is main, other than main.cpp.

This is your Context, the handler, dispose, global buffer, and much of the init.

= RTXHandler: RAII-Powered Vulkan RTX Engine – Effortless Ray Tracing Dominance

Elevate your Vulkan development with *RTXHandler*, the battle-hardened duo of header declarations and cpp implementations that turns RTX chaos into leak-proof elegance. Ditch manual cleanup nightmares with RAII sentinels, auto-aligned gigascale buffers, and a thread-safe context that boots in one call. Dual-licensed for indie warriors (CC BY-NC 4.0) or enterprise overlords—hit up gzac5314@gmail.com for commercial keys. Pink photons eternal; dominance locked in.

== Why RTXHandler? Fortress-Level Simplicity + RTX Thunder
Vulkan's a beast—RTXHandler tames it without the scars:

* **RAII Ramparts**: `Handle<T>` auto-vaporizes objects on exit, shreds small ones, and logs every demise. Obfuscated via StoneKey for anti-probe armor.
* **Buffer Empire**: `UltraLowLevelBufferTracker` crafts 64MB–8GB beasts with device alignment, mapping, and mutex-guarded ops. Presets like `make_4G()` for VRAM feasts—no offset crashes.
* **Context Citadel**: `ctx().init(window, w, h)` ignites instance-to-rays pipeline, async compute, and extensions. Validity flags and accessors keep you sane.
* **Globals? Tamed**: Swapchains, BLAS/TLAS, render passes—all RAII-wrapped, no globals dangling.
* **Production Polish**: SDL3 glue, GLM harmony, colored logs, beta extensions. Scales from 15k FPS desktops to resilient ports.

Drop the files, link 'em, and rays rain. *Your Vulkan, unbreakable.*

=== RAII Handles: The Unyielding Guardians
`Handle<T>`—your move-only, non-copyable shield. Wrap Vulkan handles with destroyers, tag for traces, and scope handles the rest. Full impl in cpp for zero overhead.

[source,c++]
----
template<typename T>
struct Handle {
    // Core: raw T, device, destroyer fn, size, tag
    Handle(T h, VkDevice d, DestroyFn del = nullptr, size_t sz = 0, std::string_view t = "") 
        : raw(h), device(d), destroyer(std::move(del)), size(sz), tag(t) {
        LOG_INFO_CAT("RTX", "Handle forged: {} @ 0x{:x} | Tag: {}", typeid(T).name(), reinterpret_cast<uint64_t>(raw), tag);
    }
    
    ~Handle() { reset(); }  // Destroy, shred (smarts for >16MB), log, nullify.
    
    // Ops: valid() bool, get()/operator*() for raw, reset() for manual purge.
    // Macros: HANDLE_CREATE(myAS, rawAS, dev, destroyer, 0, "BLAS"); HANDLE_GET(myAS);
};
----

* **Power Moves**:
  - **Ownership Theft**: Move ctor/assign nulls the victim—clean transfers.
  - **Validation Lockdown**: `operator bool()` guards ops; StoneKey shreds post-destroy.
  - **Macro Muscle**: `HANDLE_CREATE/GET/RESET`—boilerplate banished.
  - **Cpp Muscle**: Destructors call Vulkan destroys safely, with null-checks.

Forgets `vkDestroy`? RAII laughs. Every resource gets a dignified end.

=== Buffers: Forge Gigascale Without the Forge
`UltraLowLevelBufferTracker`—your obfuscated buffer smithy. Cpp impl handles creation, alloc, bind, map/unmap, destroy. Aligns to phys props (uniform/storage/AS), supports device-address bits, and purges on shutdown.

[source,c++]
----
struct UltraLowLevelBufferTracker {
    uint64_t create(VkDeviceSize size, VkBufferUsageFlags usage, VkMemoryPropertyFlags props, std::string_view tag);  // Obfuscated ID back
    void* map(uint64_t handle) noexcept;  // VK_WHOLE_SIZE full access
    void destroy(uint64_t handle) noexcept;  // Safe teardown
    
    // Presets: Layer on extras (e.g., TRANSFER_DST_BIT)
    uint64_t make_2G(VkBufferUsageFlags extra, VkMemoryPropertyFlags props) noexcept {
        return create(2_GB, VK_BUFFER_USAGE_STORAGE_BUFFER_BIT | extra, props, "2G Beast");
    }
    
    static uint32_t findMemoryType(VkPhysicalDevice phys, uint32_t filter, VkMemoryPropertyFlags props) noexcept;
    
    void purge_all() noexcept;  // Nuke 'em all
};
----

* **Epic Traits**:
  - **StoneKey Veil**: Handles XOR-obfuscated—raw IDs hidden in map_.
  - **Thread Fortress**: Mutex + atomics; no races in multi-thread renders.
  - **Alignment Sage**: Uses `ctx().getBufferAlignment(usage)`—pads memReq smartly, logs driver upsizes.
  - **Error Iron**: Null device? Throws. Bad alloc? Rolls back buffer. Zero-size? Aborts gracefully.

Map a 4GB reservoir, stuff GLM matrices, unmap—rays compute in peace. Presets for the win.

=== Context: The RTX Overlord
`Context`—cpp-fueled heart: queues, pools, extensions, props. Header declares; cpp delivers stepwise init (pick device, load PFNs, validate RayQuery). Global `g_ctx()` accessor, RAII cleanup.

[source,c++]
----
struct Context {
    // Essentials: instance_, device_, queues (graphics/present/compute), pools, surface_
    // RTX Arsenal: vkCmdTraceRaysKHR_ et al., rayTracingProps_
    // Wrappers: renderPass_ (Handle<VkRenderPass>), blueNoiseView_, etc.
    // Guards: valid_, atomic ready_
    
    void init(SDL_Window* window, int width, int height);  // Instance + full bootstrap
    void cleanup() noexcept;  // Idle wait, pool destroys, buffer purge, device nuke
    
    [[nodiscard]] VkDeviceSize getBufferAlignment(VkBufferUsageFlags usage) const noexcept;  // Phys-prop wizard
    [[nodiscard]] bool isReady() const noexcept { return ready_.load(std::memory_order_acquire); }
};
----

* **Command Center**:
  - **Init Cascade**: SDL surface, phys pick, logical device, RT extensions, tracker init—all guarded.
  - **Access Empire**: `ctx().device()`, `ctx().vkCreateRayTracingPipelinesKHR()`, `ctx().renderPass()`.
  - **Compute Ally**: Dedicated queue/pool for BVH offloads.
  - **Validation Vault**: RayQuery check aborts if unsupported; physProps_ fuels alignments.

`extern Context g_context_instance; inline Context& g_ctx() { return g_context_instance; }`—global power, zero pain.

== Ignite: Rays in Minutes
Build: Link RTXHandler.cpp (impls) with Vulkan/SDL3/GLM. Header declares the glory.

[source,c++]
----
#include "engine/GLOBAL/RTXHandler.hpp"  // Declarations + inlines

int main() {
    SDL_Window* win = SDL_CreateWindow("RTX Dominion", 1920, 1080, 0);
    RTX::g_ctx().init(win, 1920, 1080);  // Context alive: rays primed
    RTX::createGlobalRenderPass();       // Pass forged
    // Loop: RTX::buildBLAS(...); RTX::renderFrame(camera, delta);
    RTX::shutdown();  // RAII waves goodbye
}
----

== Legacy Conquered. Future Owned.
From swapchain recreates to TLAS instances, frame deltas to StoneKey SPIR-V xors—RTXHandler delivers. Samples at https://github.com/[your-repo]. *Pink photons eternal—hackers blinded.*

// Pink Photons Eternal – Dominance Eternal © 2025 Zachary Geurts