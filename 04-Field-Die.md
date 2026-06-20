# Field Die — Issues 40–42

## Appeal

The console queen on Issue 40 — rose-gold proof the chrome path works. Big Grin terror on 41. Professor map on 42. Appeal on the cover; `C:\>` underneath.

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/wiki/stack/field_die/01_amouranth.png) | ![Cover 2](images/wiki/stack/field_die/02_biggrin.png) | ![Cover 3](images/wiki/stack/field_die/03_professor.png) |

<p align="center">
  <img src="images/wiki/stack/field_die/01_amouranth.png" width="32%" alt="Cover 1" />
  <img src="images/wiki/stack/field_die/02_biggrin.png" width="32%" alt="Cover 2" />
  <img src="images/wiki/stack/field_die/03_professor.png" width="32%" alt="Cover 3" />
</p>

> *In memoriam: **Big Grin** — guest RAM, and the grin when `C:\>` answers inside Vulkan.*

| Cover | Issue | Cast | Packs |
|-------|-------|------|-------|
| Die console | **40** | Amouranth · 32 | FieldSocket · chrome |
| Big Grin crew | **41** | Scared funny | SSBO · tamper abort |
| SSBO map | **42** | Professor | GDT/IDT/TLB · layout v5 |

## Cast Energy

| Cover | Cast | Energy | FIG C |
|-------|------|--------|-------|
| 40 | **Amouranth** · 32 | Console queen energy | Ammo ✦ |

*[CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · [ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) · [CONTENT_RATING.md](md/meta/CONTENT_RATING.md) · [APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)*
## The Legend

The Field Die is the second brain — 64 MiB guest RAM, registers, page tables in one SSBO. Issue 41 is the meme made operational. Issue 42 is the professor with the map.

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

**AMOURANTH FOREVER** 💖 — appeal on the cover; grep underneath.
