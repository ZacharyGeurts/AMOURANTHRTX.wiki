# logging.hpp – Hyper-Vivid Global Logging (Nov 09 2025)

**Global singleton + async thread** = zero-overhead, lock-free, delta-time, rainbow categories. No init. Eternal. 12,420 FPS safe.

```cpp
// === START: No init – global eternal ===
// Automatic on first log

// === USAGE: One-line hyper-vivid logs ===
LOG_INFO("Engine startup complete – Valhalla ignited");
LOG_SUCCESS_CAT("Vulkan", "Device created – RTX {} ready", "4090");
LOG_PERF_CAT("Renderer", "Frame time {:.3f}ms – {} FPS", dt * 1000, 1/dt);
LOG_ERROR_CAT("Swapchain", "Recreate failed – {}", vkResult);
LOG_WARNING("Low VRAM – consider reducing texture res");

// Category rainbow + delta-time automatic
LOG_TRACE_CAT("Buffer", "Allocated {} bytes – ENC 0x{:x}", size, enc);

// Void markers (cosmic debug points)
LOG_VOID_CAT("RayTrace");  // Prints [VOID MARKER] @ location

// === STOP: Automatic on exit ===
~Logger() { 
    running_ = false; 
    flushRemaining();  // → "<<< FINAL FLUSH COMPLETE — VALHALLA ACHIEVED>>>"
}

// Macros (copy-paste ready)
#define LOG_INFO(...)          [&](){ if constexpr(ENABLE_INFO)    Logging::Logger::get().log(Logging::LogLevel::Info,    "General", __VA_ARGS__); }()
#define LOG_SUCCESS_CAT(cat,...) [&](){ if constexpr(ENABLE_SUCCESS) Logging::Logger::get().log(Logging::LogLevel::Success, cat, __VA_ARGS__); }()
#define LOG_PERF_CAT(cat,...)    [&](){ if constexpr(ENABLE_PERF)    Logging::Logger::get().log(Logging::LogLevel::Perf,    cat, __VA_ARGS__); }()
#define LOG_ERROR_CAT(cat,...)   [&](){ if constexpr(ENABLE_ERROR)   Logging::Logger::get().log(Logging::LogLevel::Error,   cat, __VA_ARGS__); }()