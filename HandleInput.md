# Input Handling

Input is aggregated in the SDL3 layer and turned into the exact signals the shaders are allowed to receive:

- Digital bitfield (`controllerInput`)
- Analog floats (left/right sticks, triggers, mouse delta/normalized/wheel)

These values are injected fresh into the push constants every frame so the distance fields can be modulated continuously by analog input.

No heavy per-frame logic lives on the host beyond pumping events and updating camera state that also gets pushed.

See: [SDL3](SDL3), [OptionsMenu](OptionsMenu) (Input flags and bindings), [Pipeline](Pipeline) (how they become breath), [CANVAS.comp](CANVAS.comp) (where analog values actually move the fields).

AMOURANTH FOREVER 💖