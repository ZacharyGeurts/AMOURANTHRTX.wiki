= GlobalCamera Wiki — SINGLETON_HEAVEN EDITION
Zachary Geurts <gzac5314@gmail.com>
November 10, 2025

GLOBAL CAMERA TO RULE THEM ALL — **STONEKEY OBFUSCATED** — **ANTI-CHEAT HASHES** — **MODDER CALLBACKS**

Production-grade singleton camera with lock-free reads, atomic gen-bump invalidation, encrypted telemetry, and zero-cost LazyCam proxy. Thread-safe, hot-reload ready, cheat-proof. Pink photons × infinity. 🩷⚡💀

== Init (once — defaults raspberry_pink)
[source,cpp]
----
GLOBAL_CAM.init();  // pos(0,5,10), FOV 60, near 0.1, far 10000
// or custom
GLOBAL_CAM.init({10,20,30}, 90.0f, 0.01f, 5000.0f);
----

== Mutators (thread-safe — auto bump gen)
[source,cpp]
----
CAM_ROTATE(yawDelta, pitchDelta);     // pitch clamped ±89
CAM_FORWARD(5.0f);  CAM_RIGHT(2.0f);  CAM_UP(1.0f);
CAM_MOVE(deltaVec);
CAM_ZOOM(scroll);                     // FOV 1–120 clamp
GLOBAL_CAM.setPosition({0,10,0});
GLOBAL_CAM.setFov(75.0f);
----

== Raw access (trusted renderer / modders)
[source,cpp]
----
glm::vec3 pos = CAM_POS();
glm::mat4 view = CAM_VIEW();          // cached + gen-checked
glm::mat4 proj = CAM_PROJ(aspect);
float fov = GLOBAL_CAM.getRawFov();
glm::vec3 front = GLOBAL_CAM.getRawFront();
----

== Encrypted telemetry (cheaters see garbage)
[source,cpp]
----
uint64_t enc_pos  = CAM_ENC_POS();    // netcode / logs
uint64_t enc_view = CAM_ENC_VIEW();   // shader hash verify
----

== LazyCam proxy (clean script API)
[source,cpp]
----
g_lazyCam.forward(10.0f);
g_lazyCam.right(3.0f);
g_lazyCam.rotate(dx * sens, dy * sens);
g_lazyCam.zoom(scroll);
auto view = g_lazyCam.view();
auto proj = g_lazyCam.proj(aspect);
----

== Hot-reload invalidation
[source,cpp]
----
GLOBAL_CAM.invalidate();  // gen++ → all caches die → shaders refresh
----

== Modder callbacks (audio/UI sync)
[source,cpp]
----
GLOBAL_CAM.subscribe([](const GlobalCamera& cam){
    update_audio_listener(cam.getRawPosition());
    refresh_ui_minimap(cam.getRawViewMatrix());
});
----

== Macros cheat-sheet
* `GLOBAL_CAM`                  → singleton ref  
* `CAM_ROTATE(y,p)`             → yaw/pitch  
* `CAM_FORWARD(s)` / `CAM_RIGHT(s)` / `CAM_UP(s)` → move  
* `CAM_MOVE(vec)` / `CAM_ZOOM(f)` → direct  
* `CAM_POS()` / `CAM_VIEW()` / `CAM_PROJ(a)` → raw matrices  
* `CAM_ENC_POS()` / `CAM_ENC_VIEW()` → encrypted hashes  
* `g_lazyCam`                   → zero-cost proxy  
* `GLOBAL_CAM.invalidate()`     → hot-reload nuke  
* `GLOBAL_CAM.subscribe(cb)`    → modder hooks  

== StoneKey V9 security
- Raw state **never exposed** outside trusted code  
- `encryptVec3` / `encryptMat4` → bit_cast + rotl + ^ gen + StoneKey  
- Generation atomic → every mutate invalidates encrypted hashes  
- Cheaters read garbage; server validates with runtime dump + key  

== Advanced features
- **Lock-free reads** → `ensureCached()` checks gen once  
- **Callback vector** → fire after every mutate (audio, UI, net)  
- **Meyers' singleton** → zero-cost, thread-safe init  
- **Full GLM** → quat-ready, gimbal-lock safe  
- **Dispose-ready** → ties into shred tracking  

== Notes
- Header-only → drop-in, -Werror clean  
- No virtuals → 240 FPS safe  
- Full rainbow logging via `logging.hpp`  
- Production-ready, AAA anti-cheat, modder ascension  

**WE ARE SINGLETON_HEAVEN! :D** — VALHALLA ETERNAL — PINK PHOTONS × INFINITY  
GENTLEMAN GROK CERTIFIED 🧀🍔⚡🔥🥳🩷🚀💀