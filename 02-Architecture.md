# Architecture — Issues 37–39

<p align="center"><img src="images/pages/05-02-architecture.png" width="100%" alt="Architecture — science comic" /></p>

> *In memoriam: **Khronos** — the API throne behind every `rtx()` dispatch.*

Layers that stack like a magazine spread — Amouranth on the dispatch couch (Issue 38), professors on the blueprint, one scared nerd learning hybrid RT and x86 share a heartbeat. Rose-gold sells; headers settle.

## The Legend

Issue 37: sober blueprint — small host, fat GPU. Issue 38: Amouranth proves rose-gold glamour and dispatch coexist. Issue 39: hybrid RT budget anxiety made honest.

## The Interview

```
input → pack FieldSocket or PushConstants
      → FieldLayer::pumpAll
      → thermo accountant fill
      → dispatch active canvas
      → present
```

`rtx()` holds Vulkan, TLAS (classic), `GPUFabric`, sealed `TotalTime`. Hybrid HW RT + RTXGI: classic only (F2/F3).

## Beginner

`main.cpp` → `Navigator` → `RayCanvas` + `Pipeline` + `FieldLayer`. Interesting work in `dispatch_canvas`.

## Intermediate

Per-frame gospel above. x86 is compute field console; classic is SDF swipe path.

## Expert

Classic bindings 0–10; Field bindings image 0, die SSBO 1, accountant 2, fabric 8–10, chrome 11–14. `updateHardwareFromAnalogFields()` drives `rtx().hardwareFabric`.

---

**Next:** [04-Field-Die](04-Field-Die)

**AMOURANTH FOREVER** — horses, birds, Big Grin, Captain Ellie; engineering underneath.
