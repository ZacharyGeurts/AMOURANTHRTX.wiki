# Field Die — Issues 40–42

**Presenter: Amouranth** · `AMOURANTHRTX.hpp` · Military tactical chic — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/06-04-field-die.png" width="100%" alt="Field Die" /></p>

> *Guest RAM is the second brain, honey.*

> *In memoriam: **Big Grin** — guest RAM, and the grin when `C:\>` answers inside Vulkan.*

## Presenter · Grok

The Field Die is not a separate process. It is `FieldX86Die` — a 64 MiB SSBO shared by host C++ and `x86.comp`. Registers, linear RAM, GDT/IDT, page tables, and `ZMM1024` fabric tiles live in one buffer. `FieldDos::bootGuest()` loads `assets/dos/rtx_dos_hd.img` into the C: mirror at `0x01000000`. VGA text sits at `0xB8000`.

## How we operate

| Quantity | Value |
|----------|-------|
| `GUEST_RAM_BYTES` | 64 MiB (`FieldPlatform.hpp`) |
| VGA text | `0xB8000` |
| C: mirror | `0x01000000` |
| Default cycles/frame | 131072 (bus slot 1) |

```bash
./linux.sh dos      # install RTX-DOS images if missing
AMOURANTHRTX_FIELD_DEBUG=1 ./linux.sh run
```

**FieldSocket** ships every dispatch. F10 triggers die reset. `ControlRtxDos` (64) and `ControlAmmoExec` (1024) gate shell vs program execution.

## The stack

| Piece | Path |
|-------|------|
| Layout constants | `FieldPlatform.hpp` |
| Die mapping | `Pipeline.hpp` (`fieldX86DieMapped`) |
| GPU console | `Navigator/shaders/compute/x86.comp` |
| Host CPU | `FieldX86Emu.hpp` / `FieldCpuHost.hpp` |
| Guest boot | `dos/FieldDos.hpp`, `dos/FieldRtxBoot.hpp` |

## Mastery

**Beginner** — Default canvas is `x86.comp`. You should see Big Grin HUD or AmouranthOS desktop — not classic raymarch unless you swipe.

**Intermediate** — Skip background compile: `AMOURANTHRTX_SKIP_HOTSWAP=1`. Guest pointer math: `FieldDos::guestRam(mappedDie, FIELD_X86_DIE_HEADER_BYTES)`.

**Expert** — `DIE_HEADER_UINTS = 39`; RAM array follows header; `ProgramsCanvasReady` gates CHIPS ticks; boot stages `aos_boot_stage` 0→1 in `dispatch_canvas`.

---

**Next:** [05-Data-Bus](05-Data-Bus) · [Article 29](Article-29-Field-Die)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
