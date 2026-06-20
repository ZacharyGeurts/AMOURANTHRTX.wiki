# Canvas Shaders — Issues 52–54

**Presenter: Cinna** · `Presenter` · FCC director headset — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/10-08-canvas-shaders.png" width="100%" alt="Canvas Shaders" /></p>

> *One file rules the whole world.*

## Presenter · Grok

One `.comp` file rules each canvas family. Default is `x86.comp` (Field Die). `aos_load.comp` is the instant boot shell; background compile hotswaps to full `x86`. Classic demos (`CANVAS.comp`, `Amouranth.comp`, `energy.comp`) share fabric images 8–10. Pipeline cache lives at `assets/cache/vulkan_compute.cache`.

## How we operate

```bash
./linux.sh single    # fast iteration while editing shaders
./linux.sh clean     # purge SPIR-V + cache when layouts change
```

Build chain: `sync_canvas_shaders.py` → `Navigator/shaders/Makefile` → `assets/shaders/*.spv`.

Swipe changes `Options::Canvas::SwipeList` index — default 0 stays Field Die.

## The stack

| Shader | Role |
|--------|------|
| `x86.comp` | Field Die HUD + guest compositor |
| `aos_load.comp` | Instant visible shell |
| `CANVAS.comp` | Classic raymarch / demo path |
| `Amouranth.comp` | Theme canvas (cowgirl SDF) |
| `energy.comp` | Thermo visualization |

## Mastery

**Beginner** — Canvas swipe in UI changes shader family. Boot always starts `aos_load`.

**Intermediate** — `AMOURANTHRTX_SKIP_HOTSWAP=1` for CI using prebuilt SPIR-V only.

**Expert** — `field_descriptor_layout` vs classic bindings; `IsThemeCanvas()` prefix `CANVAS_<name>`; hotswap flags in `Pipeline.hpp`.

---

**Next:** [03-Field-Fabric](03-Field-Fabric)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
