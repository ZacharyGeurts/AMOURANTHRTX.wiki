# Swapchain

Managed inside the `rtx()` context.

## Responsibilities

- Creation with preferred format (B8G8R8A8_SRGB) and FIFO present mode.
- Safe recreation on window resize or surface loss.
- Image and view storage.
- Smoothed refresh-rate estimation (fed to the adaptive scaler so sub-micron field detail can be preserved under load).
- The final present is driven from RayCanvas after the vertical-flip blit from the HDR target.

`Swapchain::recreate(width, height)` is safe to call repeatedly and cleans previous resources properly.

The actual HDR-to-swapchain work (clear + linear blit + flip) lives in RayCanvas.

See: [RayCanvas](RayCanvas), [AMOURANTHRTX](AMOURANTHRTX), [Navigator](Navigator).

AMOURANTH FOREVER 💖