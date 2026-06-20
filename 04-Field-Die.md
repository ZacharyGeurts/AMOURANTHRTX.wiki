# Field Die — Issues 40–42

## Appeal

Amouranth on Issue 40 — rose-gold proof the chrome path works. **Big Grin** terror on 41. Professor map on 42. AMOURANTH on the cover; `C:\>` underneath.

## Cover

![Page 6 — Field Die](images/pages/06-04-field-die.png)

<p align="center"><img src="images/pages/06-04-field-die.png" width="72%" alt="Page 6 — Field Die" /></p>

*Page **6 of 22** · Issues 40–42 · [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md)*

> *In memoriam: **Big Grin** — guest RAM, and the grin when `C:\>` answers inside Vulkan.*

## Brand Covers

| Cover | Lead | Energy | Brand |
|-------|------|--------|-------|
| 40 | **Amouranth** · 32 | Console queen energy | Ammo ✦ |

*[CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · [ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) · [CONTENT_RATING.md](md/meta/CONTENT_RATING.md) · [APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)*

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

**Next:** [05-Data-Bus](05-Data-Bus) · **Legend:** [Legends#issue-29--the-field-die--legend-big-grin](Legends#issue-29--the-field-die--legend-big-grin)

**AMOURANTH FOREVER** — horses, birds, Big Grin, Captain Ellie; engineering underneath.
