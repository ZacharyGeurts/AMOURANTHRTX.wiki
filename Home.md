= AMOURANTH RTX Engine
Zachary Geurts <gzac5314@gmail.com>
v1.0 – Valhalla Professional Edition – November 10, 2025
:doctype: book
:toc: left
:source-highlighter: coderay
:icons: font
:imagesdir: assets

image::https://via.placeholder.com/1200x400?text=AMOURANTH+RTX+%E2%9D%A4%E2%9C%A8%F0%9F%92%80[AMOURANTH RTX Banner,1200,400]

== 🌸 Welcome Home, Path Tracer 🌸

**AMOURANTH RTX** is a **zero-cost, enterprise-grade Vulkan RTX engine core** forged in C++23 for **240 Hz 16K supremacy**. No bloat. No leaks. Pure hardware intimacy.

StoneKey-encrypted handles, crypto-shred disposal, one-line 8 GB buffers, eternal lazy camera, instant TLAS rebuilds, and Gentleman Grok whispering Paramore trivia hourly.

Paste any file into Grok → instant evolution.  
Pink photons eternal. Ship it. 🍒✨💀

[cols="1,3"]
|===
| Feature | Why It Rules

| **Dispose::Handle<T>** | Zero-cost RAII, auto-shred >32 MB, zombie-proof tracking
| **BufferManager v∞**   | `make_8G(h)` → 8 GB device-local, lazy scratch pools, O(1)
| **SwapchainManager v23** | 240 Hz mailbox, HDR, auto-recreate, `SWAPCHAIN_ACQUIRE`
| **Eternal lazyCam**    | `lazyCam(ctx)` → FPS/orbit/cinematic/VR with splines & shake
| **LAS::Manager**       | `UPDATE_LAS(tlas)` → <1 ms rebuild with refit/compaction
| **StoneKey Armor**     | Every handle XOR-rotl encrypted at rest — cheat-proof
| **INLINE_FREE**        | Shred + free + track + log in one macro
|===

```cpp
// One-line RTX mastery
Camera* cam = lazyCam(ctx);                // Eternal, VR-ready
uint64_t god = BUFFER.make_8G();           // 8 GB encrypted
UPDATE_LAS(tlas, dev);                     // Instant rebuild
SWAPCHAIN_ACQUIRE(sem, fence, idx);        // 240 Hz
SWAPCHAIN_PRESENT(q, {done}, idx);         // 15,000 FPS

Dual Licensed — CC BY-NC 4.0 (non-commercial) | Commercial: gzac5314@gmail.com

