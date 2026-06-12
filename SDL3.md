# SDL3 — Window, Input & Dynamic Audio

The thin platform layer that lets the fields be seen and heard.

## Responsibilities

- Window creation with Vulkan surface, resizable + high-DPI flags.
- Event pumping (keyboard, mouse deltas/normalized/wheel, gamepad including modern paddles and touchpad).
- Dynamic audio system (16+ rotating slots, no fixed count). The canvas writes magic float commands; the host maps the buffer and triggers WAVs.
- Gamepad support with deadzones, sensitivities, rumble, gyro.

All the rich analog values (sticks, triggers) and the digital bitfield are aggregated here and injected into the push constants every frame so the distance fields can react continuously.

See: [OptionsMenu](OptionsMenu) (SDL3 + Input namespaces), [Pipeline](Pipeline) (how analogs become breath), [HandleInput](HandleInput), [RayCanvas](RayCanvas) (event handling inside the loop).

AMOURANTH FOREVER 💖