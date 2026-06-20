# Field Die — Issues 40–42

For **scientists**, **professionals**, and **experts** — sexy magazine flair on the adult cover, sober engineering underneath.

<p align="center"><img src="images/pages/06-04-field-die.png" width="100%" alt="Field Die — science comic" /></p>

> *In memoriam: **Big Grin** — guest RAM, and the grin when `C:\>` answers inside Vulkan.*

## The Legend

The Field Die is the second brain — 64 MiB guest RAM, registers, page tables in one SSBO. Issue 41 is **Big Grin** made operational. Issue 42 is the professor with the map.

## The Interview

| Quantity | Value |
|----------|-------|
| `GUEST_RAM_BYTES` | 64 MiB |
| VGA text | `0xB8000` |
| C: mirror | `0x01000000` |
| Default cycles/frame | 131072 |

**FieldSocket** every dispatch. F10 resets the die. `./linux.sh dos` for RTX-DOS image.

## Beginner

Default canvas is Field Die (`x86.comp`), not classic raymarch unless you swipe.

## Intermediate

`ControlRtxDos` (64), `ControlAmmoExec` (1024), `ControlFieldDebugHud` (2048). Skip hotswap: `AMOURANTHRTX_SKIP_HOTSWAP=1`.

## Expert

SSBO: registers + `RAM[0x800000/4]` + GDT/IDT/TLB. `DIE_HEADER_UINTS = 39`. FieldX86Core lineage. Boot: `FieldDos::bootGuest` → AMMOFAT → chrome.

---

**Next:** [05-Data-Bus](05-Data-Bus) · [Legends#issue-29--the-field-die--legend-big-grin](Legends#issue-29--the-field-die--legend-big-grin)

**AMOURANTH FOREVER** — sexy adult cover flair; science for scientists, professionals, and experts underneath. No minors. Horses, birds, Big Grin, Captain Ellie.