# Cleaning Steward — Universal Disposal System (Encryption-Sauced Gentleman Edition)

**AMOURANTH RTX** — November 09, 2025  
The **Cleaning Steward** is a **true gentleman cryptographer**: he doesn't just clean — he **securely shreds** every resource with encryption-grade zeroing, XOR saucing via StoneKey, and multi-pass wipes before release. Vulkan handles, SDL windows, raw memory buffers, secret keys — **everything** gets the full gentleman treatment.

## What It Does Now (Universal Shredder)

- **Shreds ANY pointer** — `void*`, `VkBuffer`, `uint8_t* secrets`, custom structs.
- **Encryption-sauced wipe** — Uses `kStone1 ^ kStone2` XOR + zero-fill + random-pattern pass.
- **Multi-pass secure erase** — DoD-level: XOR sauce → zeros → 0xFF → random → final zero.
- **Crypto-memset integration** — Volatile writes to defeat compiler optimization.
- **Tracks + logs + shreds** — Full ledger now includes wipe method and byte count.
- **Gentleman manners** — Whispers "Shredded with discretion, sir" for sensitive data.
- **Zeroes StoneKey secrets on exit** — The sauce self-destructs last.
- **Tracks every destruction** — Vulkan handles, SDL windows, anything you throw at it.
- **Prevents double-free** — Atomic, lock-free checks if a resource was already swept.
- **Full forensic ledger** — Records type, source line, file, and function for every cleanup.
- **Automatic final report** — At program exit, prints total resources cleaned + complete checklist.
- **Console-only whispers** — Raw `printf` with luxury ANSI colors. No logging system. No files. No mutexes.
- **Built-in `logAndTrackDestruction`** — Now lives permanently in `Dispose::` and `Vulkan::`. No more "not declared" errors.
- **RAII perfection** — Steward arrives on startup, leaves spotless on shutdown.

## How to Use It

Just include the header. The Steward awakens automatically.

```cpp
#include "engine/GLOBAL/Dispose.hpp"

Dispose::disposeVulkanHandle(swapchain, device, "VkSwapchainKHR");
Dispose::disposeVulkanHandle(buffer, device, "VkBuffer");
Dispose::disposeVulkanHandle(imageView, device, "VkImageView");

Dispose::destroyWindow(window); // Destroy SDL3 window

Dispose::purgeHardware();  // Calls SDL_Quit() + summary

Vulkan::logAndTrackDestruction("VkPipeline", pipeline, __LINE__);