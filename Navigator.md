# Navigator — Main Entry Point & Engine Bootstrap

`navigator_main()` is the single, tiny entry point. The host is deliberately minimal — the temple caretaker, not the rite itself.

## What It Does

- Installs the apocalypse handler and starts ELLIE (sealed clock + categorized logging).
- Initializes SDL3 for window, high-DPI, input, and the dynamic audio system.
- Creates a resizable, Vulkan-flagged, high-pixel-density window.
- Bootstraps the full `rtx()` singleton (instance, device, queues, surface, transient pool, extension pointers).
- Shows the 3-second skippable sacrificial splash (ammo branding, themed sound).
- Instantiates the persistent `RayCanvas`.
- Runs the main loop by delegating to `raycanvas->maybeUpdateCanvas()`.
- Performs clean reverse-order shutdown.

`main.cpp` is literally five lines:

```cpp
#include "Navigator.hpp"
int main(int argc, char* argv[]) {
    return navigator_main(argc, argv);
}
```

## The Sacrificial Splash

Borderless centered window. Loads `assets/textures/ammo.png` (hot pink fallback). Plays `assets/audio/splash.wav` through the dynamic slot system. Waits 3 s or any input. Stops lingering tracks. Logs the skip or success.

It sets the tone before the fields start marching.

## Main Loop & Shutdown

The loop is one call: poll events inside RayCanvas → hybrid dispatch via Pipeline → timestamp → blit with vertical flip → present.

Shutdown is strict reverse creation order so Vulkan resources are released cleanly.

## Design Spirit

Top-down. The host owns almost nothing. All the living world, sub-micron field evaluation, analog modulation, and hybrid choice live downstream in the canvas and the options that feed the push constants.

Fail loud. High-DPI and resize from the first frame. No busy-waiting.

Everything else — the `rtx()` god object, sealed time, distance fields, analog breath — is delegated to the components the canvas actually touches.

See: [RayCanvas](RayCanvas), [Pipeline](Pipeline), [main.cpp](main.cpp), [AMOURANTHRTX](AMOURANTHRTX)

AMOURANTH FOREVER 💖