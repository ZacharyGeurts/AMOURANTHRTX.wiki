# Architecture — Issues 37–39

**Presenter: Valkyrae** · `Presenter` · FCC broadcast blazer — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/05-02-architecture.png" width="100%" alt="Architecture" /></p>

> *Small host, fat GPU — *points with stick**

## Presenter · Grok

AMOURANTHRTX is a thin host around a fat GPU field. `navigator_main()` owns SDL and Vulkan; `RayCanvas` owns HDR images, analog fabric, and descriptor sets; `Pipeline::dispatch_canvas()` is the per-frame throne. Two canvas kinds coexist: `CanvasKind::X86Fields` (Field Die) and `CanvasKind::Classic` (raymarch / HW RT demos). Interesting work happens in dispatch, not in `main`.

## How we operate

```
input → pack FieldSocket + data_bus[64]
      → FieldLayer::pumpAll()
      → ThermoAccountant fill (binding 2)
      → vkCmdDispatch (x86.comp or classic canvas)
      → blit HDR → swapchain → present
```

Headless mode skips acquire/blit/present but still dispatches — use it to measure GPU work without a window.

## The stack

| Layer | Primary files |
|-------|----------------|
| Host loop | `Navigator.hpp`, `RayCanvas.hpp` |
| Integration hub | `Pipeline.hpp` |
| Vulkan fabric | `AMOURANTHRTX.hpp` (`GPUFabric`, probes) |
| Subsystem pump | `FieldLayer.hpp` → `pumpAll()` |
| Clock / logs | `ELLIE.hpp` (`TotalTime`, categories) |
| Options | `OptionsMenu.hpp` (`DataBus`, `Canvas`) |

**Field bindings (x86):** image 0 · die SSBO 1 · accountant 2 · fabric 8–10 · AmmoOS textures 11–14.

## Mastery

**Beginner** — Trace `main.cpp` → `RayCanvas` ctor → first `dispatch_canvas`. Default swipe index 0 is Field Die.

**Intermediate** — `updateHardwareFromAnalogFields()` mirrors Phi/Thermo/Flow into `rtx().hardwareFabric` for status logs. Classic path uses push constants; Field path uses `FieldSocket`.

**Expert** — `FieldSocket` push block: `sealed_time`, `control` (`ControlRtxDos`, `ControlAmmoExec`, …), `data_bus[64]`, `address_bus[16]`, mouse, viewport. `FIELD_LAYOUT_VERSION` gates layout compatibility.

---

**Next:** [04-Field-Die](04-Field-Die)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
