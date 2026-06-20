# Data Bus — Issues 43–45

**Presenter: Captain Ellie** · `ELLIE.hpp` · FCC transit uniform — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/07-05-data-bus.png" width="100%" alt="Data Bus" /></p>

> *Humans at the wheel — I grep the slots.*

> *In memoriam: **Rosa Parks & the Bus** — humans steer; logic rides shotgun.*

## Presenter · Grok

`data_bus[64]` is the telemetry spine — not a DMA fantasy. Host layers pack subsystem state into `Options::Canvas::DataBus`, then `dispatch_canvas()` memcpy's the array into `FieldSocket.data_bus`. The shader reads the same slots every frame. Humans steer via input and WM; logic rides in the packed words.

## How we operate

**Pack order:** `FieldLayer::packAllLayers()` → merge → `FieldSocket` → `x86.comp`.

| Slot region | Owner |
|-------------|-------|
| `[0]` | Pump generation tag |
| `[1]` | Cycles per frame |
| `[2]`+ | `FieldLayer::BusMap` (RAM, VGA, FAT, …) |
| `[16–23]` | Analog FCC floats |
| `[24–28]` | Thermo accountant mirrors |
| `[42]`+ | Viewport / AmmoOS chrome flags |

`FIELD_LAYOUT_VERSION` must match between host and shader.

## The stack

| Piece | Path |
|-------|------|
| Canonical store | `OptionsMenu.hpp` |
| Slot map | `FieldLayer.hpp` (`BusMap`) |
| Absolutes | `FieldRtxFieldAbs.hpp` |
| Shell names | `FieldLayerShell.hpp` (`ram`, `vga`, `fat`, …) |
| WM publish | `FieldAmouranthOs::packDataBus()` slots 54–61 |

## Mastery

**Beginner** — Bus is telemetry. Grep slot meanings in [Glossary](12-Glossary); do not expect full RAM DMA.

**Intermediate** — `FieldLayer::findByName("vga")` etc. for CLI debugging. Slot 42 marks desktop vs console shell.

**Expert** — Cross-check `FieldLayer.hpp` pack layout with `x86.comp` consume paths; address bus `[16]` mirrors host `AddressBus`.

---

**Next:** [06-AmmoOS](06-AmmoOS)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
