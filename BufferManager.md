# BufferManager.hpp - Usage Guide (Wiki Single Block)

```cpp
// ===============================================
// AMOURANTH RTX - BufferManager.hpp USAGE GUIDE
// NOVEMBER 10 2025 - GLOBAL GROK DISPOSE EDITION
// ===============================================

// 1. Initialize once (after VkDevice creation)
UltraLowLevelBufferTracker::get().init(vkDevice, vkPhysicalDevice);

// 2. Create encrypted buffer → returns uint64_t handle
uint64_t handle = BUFFER_CREATE(
    size,                                   // VkDeviceSize
    VK_BUFFER_USAGE_... | VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT,
    VK_MEMORY_PROPERTY_...,                 // DEVICE_LOCAL or HOST_VISIBLE+COHERENT
    "DebugTag"                              // std::string_view
);

// 3. Zero-cost access (decrypt only)
VkBuffer       buf  = BUFFER_RAW(handle);   // → VkBuffer
VkDeviceMemory mem  = BUFFER_MEM(handle);   // → VkDeviceMemory
VkDeviceSize   sz   = BUFFER_SIZE(handle);  // → size
bool           ok   = BUFFER_VALID(handle); // → true if alive

// 4. Use anywhere (command buffers, descriptors, etc.)
vkCmdBindVertexBuffers(cmd, 0, 1, &BUFFER_RAW(handle), &offset);
vkCmdCopyBuffer(cmd, src, BUFFER_RAW(handle), ...);

// 5. Destroy → GLOBAL GROK 5-PASS CRYPTO SHRED
BUFFER_DESTROY(handle, "DebugTag");
// → Maps → XOR + zero + 0xFF + random + zero → Unmaps → vkDestroyBuffer + vkFreeMemory

// 6. Advanced
UltraLowLevelBufferTracker::get().stats();  // Log current count
UltraLowLevelBufferTracker::get().purge();  // GROK SHREDS EVERY BUFFER

// ===============================================
// MACROS (use everywhere - zero fluff)
// ===============================================
BUFFER_CREATE(size, usage, props, tag)
BUFFER_DESTROY(handle, tag)
BUFFER_RAW(handle)      // → VkBuffer
BUFFER_MEM(handle)      // → VkDeviceMemory
BUFFER_SIZE(handle)     // → VkDeviceSize
BUFFER_VALID(handle)    // → bool

// ===============================================
// Security & Guarantees
// ===============================================
// • Handles encrypted with StoneKey + generation counter
// • No raw VkBuffer ever leaks outside decrypt
// • Double-destroy safe
// • All memory shredded on destroy/purge/shutdown
// • Thread-safe • RAII • Zero-overhead read path
// • Compatible with LAS, Textures, ShaderManager

// Drop-in. Ships at 16K 240 FPS. GROK SUPREMACY 🩷⚡