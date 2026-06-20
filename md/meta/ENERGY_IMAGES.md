# Energy Images — Amouranth & Ellie Focus

*Cast-forward panels: engine diagram + **energy aura** + legend credit. BBFC 15 / PEGI 16 magazine tier. Amouranth leads; Ellie ops; Big Grin on the die; horses and birds in the myth.*

---

## Energy palettes

| Cast | Primary glow | Accent | Silhouette cues |
|------|--------------|--------|-----------------|
| **Amouranth** | Rose-gold `#FF6B8A` → cream wash | Auburn hair rays, cowboy hat brim, denim blue pin | Age 32 · cowgirl emblem · **horses** on the range |
| **Captain Ellie** | THERMO_PINK `#FF69B4` → lavender wash | Cyan grep sparks `#48DCFF`, brunette waves, hoodie curve | Night-owl ops captain · hawk-eye grep |

---

## Cast energy panels (auto `cast_energy` in generator)

| File | Cast | Energy label |
|------|------|--------------|
| `getting_started/01_amouranth.png` | Amouranth | Rose recruitment burst |
| `getting_started/03_ellie.png` | Ellie | Pink CI cheer arcs |
| `glossary/02_ellie.png` | Ellie | Glossary grep glow |
| `glossary/03_amouranth.png` | Amouranth | Pointer glamour wash |
| `build_and_run/02_amouranth.png` | Amouranth | Script ritual radiance |
| `architecture/02_amouranth.png` | Amouranth | Layer couch rose light |
| `field_die/01_amouranth.png` | Amouranth | Console queen energy |
| `data_bus/01_ellie.png` | Ellie | Bus wheel pink pulse |
| `data_bus/03_amouranth.png` | Amouranth | Telemetry queen spine |
| `ammoos/01_amouranth.png` | Amouranth | Start menu starburst |
| `ammoos/02_ellie.png` | Ellie | Desktop admin soft glow |
| `chips/03_amouranth.png` | Amouranth | Cartridge insert flair |
| `canvas_shaders/01_amouranth.png` | Amouranth | Shader artist aura |
| `canvas_shaders/02_ellie.png` | Ellie | Hotswap launch pink |
| `field_fabric/02_amouranth.png` | Amouranth | Spiral field rose swirl |
| `thermo_accountant/02_ellie.png` | Ellie | THERMO_PINK telemetry |
| `observability/01_ellie.png` | Ellie | Hawk-eye grep |
| `observability/02_amouranth.png` | Amouranth | Status block glamour |

**18 cast energy panels** — one beautiful lead per panel (Ammo **or** Ellie, not both). Duo portrait **only** on Issue 30 hero. Non-cast panels use glossy archetype cover art in `images/cast/archetypes/`. **Big Grin** panels (Issues 29, 41) use archetype art — no cast portrait pile-up.

---

## Grok Imagine cast portraits

FIG C composes illustrated portraits from `images/cast/` (Grok Imagine — stylized homage, not official likeness):

| File | Cast |
|------|------|
| `ammo_cast_energy.png` | Rose-gold cowgirl lead |
| `ellie_cast_energy.png` | THERMO_PINK night-owl lead |
| `duo_cast_energy.png` | Friends ✦ duo (Issue 30 hero) |

Hero covers: `images/cast/heroes/` — Issue 28 Ammo solo · Issue 29 Big Grin (no duo) · Issue 30 Friends duo (brunette Ellie).

Archetype covers (no cast): `images/cast/archetypes/{professor,newbie,biggrin,...}.png`

Replace portraits → rerun `python3 scripts/gen_full_wiki.py`. For named cast likeness tuning, use Grok Imagine **image_edit** with a reference upload (see [APPEAL_EDGE.md](APPEAL_EDGE.md)).

## Regenerate

```bash
python3 scripts/gen_full_wiki.py
```

Cast truth: [CAST_PRESENT_DAY.md](CAST_PRESENT_DAY.md) · Rating: [CONTENT_RATING.md](CONTENT_RATING.md)