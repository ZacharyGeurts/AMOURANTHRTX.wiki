# BufferManager.hpp – Ultra Low-Level Buffer Tracker (November 09, 2025)

**Hardware-direct Vulkan buffer management** with zero abstraction. StoneKey-encrypted handles, atomic tracking, and automatic disposal integration. Ideal for high-performance RTX applications requiring precise resource control.

```cpp
// === INITIALIZATION: Bind device once ===
UltraLowLevelBufferTracker::get().init(device, physicalDevice);

// === BUFFER CREATION: Direct allocation + encryption ===
uint64_t encHandle = CREATE_DIRECT_BUFFER(
    size,
    VK_BUFFER_USAGE_STORAGE_BIT | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT,
    VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT
);  // Returns encrypted uint64_t – always enables SHADER_DEVICE_ADDRESS

// === HOT-PATH USAGE: Lock-free decrypt ===
VkBuffer raw = RAW_BUFFER(encHandle);                    // 2-3 cycle decrypt
VkDeviceMemory mem = BUFFER_MEMORY(encHandle);
VkDeviceSize   sz  = BUFFER_SIZE(encHandle);

// Validation
if (!UltraLowLevelBufferTracker::get().isValid(encHandle)) { /* stale */ }

// === DESTRUCTION: Tracked cleanup ===
DESTROY_DIRECT_BUFFER(encHandle);  // Removes from map + vkDestroyBuffer/vkFreeMemory

// === STATS & PURGE ===
UltraLowLevelBufferTracker::get().logStats();  // Console output: tracked count
// Automatic on shutdown:
~UltraLowLevelBufferTracker() { releaseAll(); }  // RAII full purge

// Macros
#define CREATE_DIRECT_BUFFER(...) UltraLowLevelBufferTracker::get().createDirectBuffer(__VA_ARGS__)
#define DESTROY_DIRECT_BUFFER(h)  UltraLowLevelBufferTracker::get().destroyDirectBuffer(h)
#define RAW_BUFFER(h)             UltraLowLevelBufferTracker::get().getRawBuffer(h)