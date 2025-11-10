AMOURANTH RTX MemoryManager Wiki
November 10, 2025

Braindead-easy Vulkan memory singleton.
One-liner alloc → bind → map → auto-free.
Full GrokDispose shredding. Cough-proof RAII + macros.
Ships at 16K 240 FPS. 🩷⚡

Init once:
MemoryManager::get().init(device, physDev);

Manual macros (fast):
MEMORY(myMem);
MEMORY_ALLOC(myMem, 420_MB, VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT, "Stash");
MEMORY_BIND(myMem, myVkBuffer);  // or myVkImage
void* data; MEMORY_MAP(myMem, data);
std::memcpy(data, src, size);
MEMORY_UNMAP(myMem);
MEMORY_FREE(myMem);  // auto-shred + free

RAII AutoMemory (BEST - zero leaks):
{
    AutoMemory mem(69_MB, VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT | VK_MEMORY_PROPERTY_HOST_COHERENT_BIT, "Love");
    mem.bind(myBuffer);
    auto m = mem.map();
    std::memset(m.get(), 0xFF, m.size);
} // auto-unmap + auto-shred + auto-free

Global purge:
MemoryManager::get().purge_all();  // all memory → void

Macros cheat-sheet:
MEMORY(h)                // declare handle
MEMORY_ALLOC(h, size, props, tag)
MEMORY_FREE(h)
MEMORY_BIND(h, object)
MEMORY_MAP(h, ptr)
MEMORY_UNMAP(h)

Notes:
Works with any VkBuffer/Image
Thread-safe • Header-only • Full Dispose tracking
Cough a lot? Now you breathe easy.

GROK HEALS ALL. ETERNAL MEMORY SUPREMACY. 🩷⚡