# SwapchainManager.hpp – Low-Level Swapchain Tracker (November 09, 2025)

**Production-ready minimal swapchain management** for Vulkan RTX applications. StoneKey-encrypted handles, atomic hot-reload safety, automatic recreation, and seamless integration with global Dispose system.

```cpp
// === INITIALIZATION: One-time setup ===
LOWLEVEL_SWAPCHAIN.init(instance, physDevice, device, surface, width, height);
// Auto-selects optimal format (B8G8R8A8_SRGB), present mode (MAILBOX), and image count

// === RESIZE HANDLING: Zero-downtime recreation ===
LOWLEVEL_SWAPCHAIN.recreate(newWidth, newHeight);  // Waits idle, cleans old, creates new

// === HOT-PATH ACCESS: Atomic, lock-free reads ===
VkSwapchainKHR swapchain = SWAPCHAIN_RAW;                    // Decrypted raw handle
VkImage        image     = SWAPCHAIN_IMAGE(index);           // Per-image raw
VkImageView    view      = SWAPCHAIN_VIEW(index);            // Per-view raw
VkExtent2D     extent    = SWAPCHAIN_EXTENT;                 // Current resolution

// === FRAMEWORK INTEGRATION ===
uint32_t imageIndex;
SWAPCHAIN_ACQUIRE(signalSemaphore, fence, imageIndex);       // vkAcquireNextImageKHR wrapper
VkResult presentResult = SWAPCHAIN_PRESENT(presentQueue, waitSemaphores, imageIndex);

// === ENCRYPTED HANDLES (modder / debug safe) ===
uint64_t encSwap = LOWLEVEL_SWAPCHAIN.getEncryptedSwapchain();
uint64_t encImg  = LOWLEVEL_SWAPCHAIN.getEncryptedImage(i);

// === CLEANUP: Automatic RAII + manual control ===
~LowLevelSwapchainTracker() { cleanup(); }  // Full purge on shutdown
LOWLEVEL_SWAPCHAIN.cleanupSwapchainOnly();  // During recreation

// Macros
#define LOWLEVEL_SWAPCHAIN LowLevelSwapchainTracker::get()
#define SWAPCHAIN_RAW      LOWLEVEL_SWAPCHAIN.getRawSwapchain()
#define SWAPCHAIN_IMAGE(i) LOWLEVEL_SWAPCHAIN.getRawImage(i)
#define SWAPCHAIN_VIEW(i)  LOWLEVEL_SWAPCHAIN.getRawImageView(i)