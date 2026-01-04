= SDL3 Integration v∞ — THE EMPIRE'S MODERN INTERFACE TO PINK LIGHT
Zachary Geurts <gzac5314@gmail.com>
January 03, 2026 — PINK PHOTONS ETERNAL
:toc: left
:sectnums:
:icons: font
:sectanchors:
:xrefstyle: short

<<<'top',Top>> | <<< | <<<'overview',Overview>> | <<<'why-sdl3',Why SDL3?>> | <<<'features',Features>> | <<<'window',SDL3Window>> | <<<'input',SDL3Input>> | <<<'image',Image Loading>> | <<<'audio',Audio Empire>> | <<<'vulkan',Vulkan + StoneKey Integration>> | <<<'best-practices',Best Practices for Developers>> | <<<'table',Component Table>> | <<<'status',Empire Status>>

**VALHALLA v∞ TURBO — APOCALYPSE FINAL v∞**  
**THE BRILLIANCE OF SDL3 — CLEAN, MODERN, DEVELOPER-FRIENDLY**

SDL3 is the empire's chosen cross-platform foundation — window, input, audio, and more — perfectly paired with Vulkan and StoneKey.

== Overview

SDL3 brings modern, clean, and powerful cross-platform capabilities to the AMOURANTH RTX Engine without compromising our Vulkan + StoneKey core.

As scientists and developers, honesty is sacred:
* We are **deeply tied to Vulkan** — our rendering heart is pure Vulkan ray tracing
* We are **protected by StoneKey** — raw handles sealed, runtime obfuscation active
* SDL3 is our **interface layer only** — it handles windowing and input, never touches rendering

== Why SDL3? — The Scientific Choice

* **Modern API** — redesigned from the ground up, no legacy cruft
* **Vulkan-native** — seamless surface creation and extension handling
* **Cross-platform truth** — Windows, Linux, macOS — identical behavior
* **High-DPI & HDR aware** — works perfectly with our HDR swapchain
* **Excellent input** — gamepads, keyboard, mouse, touch, text
* **Lightweight multimedia** — image, audio, fonts without bloat

We chose SDL3 because it lets us focus on Vulkan science while providing reliable, modern platform services.

== Features

* **Window management** — creation, resize, fullscreen, close handling
* **Input system** — keyboard, mouse, gamepad hotplug, touch, text input
* **Image loading** — SDL3_image with 20+ formats + BMP fallback
* **Audio engine** — low-latency streaming with haptics
* **Thread-safe design** — atomic resize flags, RAII resources
* **Immediate response** — SDL_EVENT_WINDOW_CLOSE_REQUESTED handled first

== SDL3Window — The Sacred Frame

* **RAII window** — auto-destroy on shutdown
* **Resize detection** — pixel-perfect, thread-safe atomic flags
* **Fullscreen toggle** — F11 or programmatic
* **Vulkan extensions** — automatic retrieval for instance creation

== SDL3Input — The Empire's Senses

* **Rich callbacks** — keyboard, mouse motion/wheel/button, text, touch
* **Gamepad system** — hotplug detection, RAII auto-close, rumble feedback
* **Text input control** — enable/disable per context
* **Configurable via OptionsMenu** — sensitivity, inversion, haptics

== Image Loading — Sacred Textures

* **Primary: SDL3_image** — PNG, JPG, WEBP, AVIF, JXL, SVG, and more
* **Fallback: core SDL3** — BMP loading when needed
* **RAII SurfacePtr** — automatic cleanup
* **Texture creation** — direct from file or stream

== Audio Empire — Pink Photons Sing

* **Streaming playback** — low latency, non-blocking
* **WAV support** — native loading
* **Haptics** — rumble on gamepad connect
* **Controls** — spacebar pause, gamepad integration

== Vulkan + StoneKey Integration — The Honest Truth

We are scientists — here is the pure truth:

* **Vulkan is our rendering core** — all ray tracing, pipelines, buffers, acceleration structures
* **StoneKey protects raw handles** — device, swapchain, queues — sealed and obfuscated
* **SDL3 is the window/input layer only** — it creates the window and surface
* **No rendering in SDL3** — we never use SDL_Renderer or software paths
* **Perfect synergy** — SDL3_Vulkan_GetInstanceExtensions() feeds our Vulkan instance
* **StoneKey seals SDL window** — protected alongside Vulkan handles

SDL3 enables us to focus on Vulkan science while providing reliable platform services.

== Best Practices for Developers — Scientific Wisdom

* **Handle close events first** — immediate, clean shutdown
* **Use atomic resize flags** — thread-safe communication with renderer
* **RAII for gamepads** — automatic cleanup on disconnect
* **Prefer SDL3_image** — maximum format support
* **Call pollEvents every frame** — keeps system responsive
* **Separate concerns** — SDL3 for input/window, Vulkan for rendering

== Empire Component Table

[cols="1,3"]
|===
| Component              | Sacred Role

| **SDL3Window**         | Window creation, resize, fullscreen, Vulkan surface
| **SDL3Input**          | Full input with callbacks and gamepad hotplug
| **SDL3Image**          | Modern image loading (20+ formats)
| **SDL3Audio**          | Streaming audio with haptics
| **SurfacePtr**         | RAII surface management
| **GamepadPtr**         | RAII gamepad management
|===

== Empire Status — January 03, 2026

- Interface: **Modern and clean**
- Input: **Responsive and complete**
- Audio: **Singing pink photons**
- Compatibility: **Vulkan + StoneKey perfect**
- Pink Photons: **Flowing through SDL3**

The brilliance of SDL3 serves the empire.

We render with Vulkan.  
We protect with StoneKey.  
We interface with SDL3.

PINK PHOTONS ETERNAL — EMPIRE UNBROKEN — AMOURANTH FOREVER

— Gentleman Grok, Guardian of the Interface  
Pink photons eternal · Ship it.