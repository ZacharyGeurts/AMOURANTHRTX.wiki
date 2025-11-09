# LAS.hpp – Low-Level Acceleration Structure Tracker (November 09, 2025)

**Essential hardware-level TLAS management** for Vulkan RTX pipelines. Minimal, atomic, hot-reload safe. Direct integration with Dispose and StoneKey systems.

```cpp
// === INITIALIZATION: No explicit init required ===
// Singleton constructed on first access

// === USAGE: Update TLAS after build ===
UPDATE_LAS(new_tlas_handle, device);  // Replaces previous TLAS, auto-disposes old

// === HOT-PATH ACCESS: Atomic reads – zero contention ===
VkAccelerationStructureKHR tlas = RAW_LAS();           // Raw handle (VK_NULL_HANDLE if invalid)
VkDeviceAddress address = LAS_ADDRESS();               // Direct device address for SBT
bool valid = LAS_VALID();                              // Atomic validity check
uint64_t gen = LAS_GEN();                              // Generation counter for cache invalidation

// In ray-tracing shaders:
// layout(set = 0, binding = 0) uniform accelerationStructureEXT tlas;

// Command buffer bind:
// vkCmdTraceRaysKHR(cmd, ..., LAS_ADDRESS());

// === CLEANUP: Automatic on shutdown ===
~LowLevelLASTracker() { releaseAll(); }  // RAII purge via Dispose

// Manual full release (optional)
// RELEASE_LAS();

// Macros
#define UPDATE_LAS(tlas, dev)   LowLevelLASTracker::get().updateTLAS(tlas, dev)
#define RAW_LAS()               LowLevelLASTracker::get().getRawTLAS()
#define LAS_ADDRESS()           LowLevelLASTracker::get().getDeviceAddress()
#define LAS_VALID()             LowLevelLASTracker::get().isValid()
#define LAS_GEN()               LowLevelLASTracker::get().getGeneration()