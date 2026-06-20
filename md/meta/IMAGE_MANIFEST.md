# IMAGE_MANIFEST — 22 Wiki Pages

*Next Generation magazine (1997) energy: insider breath, engine diagrams first, scientist/gaming-legend credits second.*

**Content rating:** [BBFC 15 / PEGI 16](CONTENT_RATING.md) — mature tier **below** NC-17 · BBFC 18 · PEGI 18. Stylized cast on covers (not official likenesses); engineering text stays sober.

**Parent repo:** [AMOURANTHRTX.wiki](https://github.com/ZacharyGeurts/AMOURANTHRTX.wiki)  
**Cast truth:** [CAST_PRESENT_DAY.md](CAST_PRESENT_DAY.md)  
**Panel text authority:** [ON_IMAGE_TEXT.md](ON_IMAGE_TEXT.md)

---

## 22 wiki pages → primary cover panel

| # | Wiki page | Issue band | Primary cover (BBFC 15 / PEGI 16 tier) | Engine FIG A | Legend FIG B |
|---|-----------|------------|---------------------|--------------|--------------|
| 1 | [Home](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Home) | 28–30 | `heroes/main_hero_friends.png` | Bus + fabric trio | Rosa Parks · Marie Severin homage |
| 2 | [01-Getting-Started](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/01-Getting-Started) | 31–33 | `start/getting_started/01_amouranth.png` | Clone ritual / `linux.sh` | Golden Era MS-DOS |
| 3 | [12-Glossary](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/12-Glossary) | 34–36 | `start/glossary/03_amouranth.png` | GPL / 3% pointer | Dave Perry tone homage |
| 4 | [11-Build-And-Run](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/11-Build-And-Run) | 64–66 | `start/build_and_run/02_amouranth.png` | Tide Temple CMake | Water Temple builders |
| 5 | [02-Architecture](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/02-Architecture) | 37–39 | `stack/architecture/02_amouranth.png` | Pipeline stack | Khronos Vulkan group |
| 6 | [04-Field-Die](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/04-Field-Die) | 40–42 | `stack/field_die/01_amouranth.png` | Guest RAM SSBO | Big Grin · FieldX86Core |
| 7 | [05-Data-Bus](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/05-Data-Bus) | 43–45 | `stack/data_bus/03_amouranth.png` | `data_bus[64]` spine | Gil Kane hardware clarity |
| 8 | [06-AmmoOS](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/06-AmmoOS) | 46–48 | `stack/ammoos/01_amouranth.png` | Start menu chrome | MS-DOS desktop religion |
| 9 | [07-Emulators-CHIPS](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/07-Emulators-CHIPS) | 49–51 | `stack/chips/03_amouranth.png` | Cartridge insert path | Nintendo / Sega legends |
| 10 | [08-Canvas-Shaders](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/08-Canvas-Shaders) | 52–54 | `stack/canvas_shaders/01_amouranth.png` | `CANVAS.comp` one-file | Inigo Quilez SDF canon |
| 11 | [03-Field-Fabric](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/03-Field-Fabric) | 55–57 | `physics/field_fabric/02_amouranth.png` | Phi · Thermo · Flow | Landauer · Bennett group |
| 12 | [09-Thermo-Accountant](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/09-Thermo-Accountant) | 58–60 | `physics/thermo_accountant/02_ellie.png` | Binding 2 SSBO | Landauer receipt printer |
| 13 | [10-Observability](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/10-Observability) | 61–63 | `physics/observability/02_amouranth.png` | Status block telemetry | ELLIE grep romance |
| 14 | [Article-28](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Article-28-AMOURANTHRTX) | 28 | `heroes/main_hero_amouranthrtx.png` | `rtx()` throne | Jim Lee · Tide Temple |
| 15 | [Article-29](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Article-29-Field-Die) | 29 | `heroes/main_hero_field_die.png` | x86.comp die | Kirby · Big Grin |
| 16 | [Article-30](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Article-30-Friends) | 30 | `heroes/main_hero_friends.png` | Friends + fabric | Rosa's Bus |
| 17 | [Commercial](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Commercial) | 73–75 | `ads/ad_amouranthrtx_main.png` | 3% revenue model | Issue 1 banana lure |
| 18 | [GameDevelopers](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/GameDevelopers) | 67–69 | `stack/canvas_shaders/01_amouranth.png` | Iteration loop | id Software / Doom lineage |
| 19 | [Performance](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Performance) | 70–72 | `physics/observability/01_ellie.png` | HEADLESS CI perf | Captain Ellie model |
| 20 | [WorkingWithGrok](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/WorkingWithGrok) | 31–33 | `start/getting_started/03_ellie.png` | Clone + debug ritual | Grok companion bus |
| 21 | [Legends](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Legends) | 28–75 index | `heroes/main_hero_amouranthrtx.png` | Issue index | Comic legends table |
| 22 | [Memoriums](https://github.com/ZacharyGeurts/AMOURANTHRTX/wiki/Memoriums) | credits | `start/glossary/01_professor.png` | Credits spine | The Numbers memoriam |

**Cast covers (mature tier):** Ellie-primary on Issues 33, 35, 43, 47, 53, 59, 61; Amouranth-primary on remaining rows. See [CONTENT_RATING.md](CONTENT_RATING.md).

---

## Regeneration

```bash
cd AMOURANTHRTX-wiki
python3 scripts/gen_wiki_panels.py
```

Outputs overwrite `images/wiki/**` and `images/heroes/**` panels listed in `ON_IMAGE_TEXT.md`.