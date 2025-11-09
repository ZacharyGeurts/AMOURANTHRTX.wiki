# HandleInput.hpp – StoneKey Input Supremacy (Nov 09 2025)

**Global singleton + encrypted callbacks** = cheat-proof, hot-reload safe, modder heaven. Full SDL3 input pump. Zero-cost. Pink photons eternal.

```cpp
// === START: No init needed – defaults ready ===
// Auto generation 1

GLOBAL_INPUT.init();  // Optional – logs online

// === USAGE: Subscribe encrypted callback ===
uint64_t encHandle = SUBSCRIBE_INPUT([](const SDL_Event& e){
    if (e.type == SDL_EVENT_KEY_DOWN && e.key.keysym.sym == SDLK_ESCAPE)
        quitApp();
    if (e.type == SDL_EVENT_GAMEPAD_BUTTON_DOWN)
        LOG_INFO_CAT("INPUT", "Gamepad button {}", e.gbutton.button);
});

// Pump from main loop
GLOBAL_INPUT.pumpEvents(app);  // Dispatches + default camera handler

// === DEFAULT GLOBAL HANDLER: LazyCam love ===
WASD + Space/Ctrl = move
Mouse relative = look (F-key toggle capture)
Touch/gamepad auto-forwarded

// === UNSUBSCRIBE: Safe cleanup ===
UNSUBSCRIBE_INPUT(encHandle);

// === HOT-RELOAD: Kill all handles ===
GLOBAL_INPUT.invalidateAll();  // All encrypted handles die instantly

// Macros
#define GLOBAL_INPUT GlobalInputManager::get()
#define SUBSCRIBE_INPUT(cb) GLOBAL_INPUT.subscribe(cb, #cb)
#define UNSUBSCRIBE_INPUT(h) GLOBAL_INPUT.unsubscribe(h)