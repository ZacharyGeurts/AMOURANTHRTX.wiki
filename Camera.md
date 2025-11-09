# camera.hpp – Global Camera Singleton Heaven (Nov 09 2025)

**One eternal camera** = zero-cost, StoneKey-encrypted, hot-reload safe, callback heaven. LazyCam proxy for modders. Cheaters obliterated.

```cpp
// === START: No init needed – defaults ready ===
// Auto position (0,5,10) / FOV 60

// Optional init
GLOBAL_CAM.init(glm::vec3(0,5,10), 60.0f);

// === USAGE: Direct global macros (zero-cost) ===
CAM_ROTATE(yawDelta, pitchDelta);
CAM_FORWARD(speed * dt);
CAM_RIGHT(speed * dt);
CAM_UP(speed * dt);
CAM_ZOOM(mouseWheel);

// Raw data (renderer hot path)
glm::vec3 pos = CAM_POS();
glm::mat4 view = CAM_VIEW();
glm::mat4 proj = CAM_PROJ(aspect);

// === LAZYCAM: Clean modder API ===
g_lazyCam.forward(speed * dt);
g_lazyCam.right(speed * dt);
g_lazyCam.rotate(yaw, pitch);
auto view = g_lazyCam.view();

// === CALLBACKS: React to any change ===
GLOBAL_CAM.subscribe([](const GlobalCamera& cam){
    LOG_INFO_CAT("CAM", "Camera moved – POS {}", glm::to_string(cam.getRawPosition()));
});

// === ENCRYPTED: Anti-cheat debug ===
uint64_t encPos = CAM_ENC_POS();   // Cheaters see garbage
uint64_t encView = CAM_ENC_VIEW(); // Hash only

// === STOP: Automatic invalidation + RAII ===
GLOBAL_CAM.invalidate();  // All encrypted handles die instantly

// Macros
#define GLOBAL_CAM GlobalCamera::get()
#define CAM_ROTATE(y,p)     GLOBAL_CAM.rotate(y,p)
#define CAM_FORWARD(s)      GLOBAL_CAM.moveForward(s)
#define CAM_VIEW()          GLOBAL_CAM.getRawViewMatrix()