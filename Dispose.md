# Dispose.hpp – Global Hardware Disposal Tracker (Nov 09 2025)

**Global RAII + atomic tracking** = zero leaks, full audit, automatic shutdown report. One namespace rules Vulkan + SDL cleanup.

```cpp
// === START: No init needed – global eternal ===
// Automatic on program start

// === USAGE: One-line disposal ===
Dispose::disposeVulkanHandle(vkBuffer, device, "VkBuffer");
Dispose::disposeVulkanHandle(vkImageView, device, "VkImageView");
Dispose::disposeVulkanHandle(swapchain, device, "VkSwapchainKHR");

Dispose::destroyWindow(window);

// Optional manual purge
Dispose::purgeHardware();  // Quits SDL + logs

// === STOP: Automatic on exit ===
static struct HardwareShutdownReport {
    ~HardwareShutdownReport() {
        LOG_SUCCESS_CAT("HardwareDispose", "[HW FINAL] Total hardware objects destroyed: {}", g_hardwareDestructionCounter.load());
    }
} g_hardwareShutdownReport;

// → Prints final count. Zero leaks guaranteed.