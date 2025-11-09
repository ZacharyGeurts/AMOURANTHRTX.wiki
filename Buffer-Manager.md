# UltraLowLevelBufferTracker – Global Buffer Management (Nov 09 2025)

**Global singleton** = eternal, zero-cost, one source of truth for all Vulkan buffers. No passing managers. No leaks. Hot-reload safe.

```cpp
// Init once
UltraLowLevelBufferTracker::get().init(device, physDevice);

// === USAGE: Create encrypted buffer ===
uint64_t enc = CREATE_DIRECT_BUFFER(
    1_MiB,
    VK_BUFFER_USAGE_STORAGE_BIT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT,
    VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT
);

// Hot-path use (2-cycle decrypt)
VkBuffer raw = RAW_BUFFER(enc);
vkCmdBindDescriptorSets(cmd, ..., raw);

// === DISPOSAL: Destroy ===
DESTROY_DIRECT_BUFFER(enc);

// Automatic on shutdown
~UltraLowLevelBufferTracker() { releaseAll(); }  // RAII purge all

// Macros
#define CREATE_DIRECT_BUFFER(...) UltraLowLevelBufferTracker::get().createDirectBuffer(__VA_ARGS__)
#define DESTROY_DIRECT_BUFFER(h)  UltraLowLevelBufferTracker::get().destroyDirectBuffer(h)
#define RAW_BUFFER(h)             UltraLowLevelBufferTracker::get().getRawBuffer(h)