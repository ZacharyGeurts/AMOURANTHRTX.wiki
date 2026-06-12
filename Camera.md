# Camera — State & Math

Low-level camera: position + orientation (as quat), FOV, near/far, aperture, focus.

No input handling here — that lives in pushed state and controller logic.

## Core

- `CameraState` (position, quat, fovDeg, orthoZoom, planes, aperture, focus)
- Thread-safe singleton `Camera::get()`
- `reset()`, direct setters (used by higher controller / transitions)
- Projection helpers (perspective / ortho) and view matrix from pos + quat

Options (from OptionsMenu) control start position, default FOV (78°), sensitivity, movement speed, head bob, breathing, etc.

The full camera pose (pos + quat) + FOV + planes are pushed every frame so the canvas always has an up-to-date view.

See [Pipeline](Pipeline) (push constants), [OptionsMenu](OptionsMenu), [RayCanvas](RayCanvas) (reset via F7).

AMOURANTH FOREVER 💖