#!/usr/bin/env python3
"""Regenerate all wiki markdown with appeal edge — we love appeal."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
FOOTER = "**AMOURANTH FOREVER** 💖 — appeal on the cover; grep underneath."
META = (
    "[CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · "
    "[ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) · "
    "[CONTENT_RATING.md](md/meta/CONTENT_RATING.md) · "
    "[APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)"
)


def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n")
    print(f"wrote {rel}")


def cover_block(img1: str, img2: str, img3: str, *, alt1: str = "Cover 1", alt2: str = "Cover 2", alt3: str = "Cover 3") -> str:
    return (
        f"| Cover 1 | Cover 2 | Cover 3 |\n"
        f"| :---: | :---: | :---: |\n"
        f"| ![{alt1}]({img1}) | ![{alt2}]({img2}) | ![{alt3}]({img3}) |\n"
        f"\n"
        f'<p align="center">\n'
        f'  <img src="{img1}" width="32%" alt="{alt1}" />\n'
        f'  <img src="{img2}" width="32%" alt="{alt2}" />\n'
        f'  <img src="{img3}" width="32%" alt="{alt3}" />\n'
        f"</p>"
    )


def cast_energy_table(rows: list[tuple[str, str, str, str]]) -> str:
    lines = [
        "## Cast Energy",
        "",
        "| Cover | Cast | Energy | FIG C |",
        "|-------|------|--------|-------|",
    ]
    for cover, cast, energy, fig in rows:
        lines.append(f"| {cover} | {cast} | {energy} | {fig} |")
    lines += ["", f"*{META}*", ""]
    return "\n".join(lines)


@dataclass
class StackPage:
    filename: str
    title: str
    issues: str
    appeal: str
    imgs: tuple[str, str, str]
    memoriam: str
    cover_table: str
    cast_energy: str
    legend: str
    interview: str
    beginner: str
    intermediate: str
    expert: str
    next_link: str


def render_stack(p: StackPage) -> str:
    parts = [
        f"# {p.title} — {p.issues}",
        "",
        "## Appeal",
        "",
        p.appeal,
        "",
        "## BIG GRIN Covers",
        "",
        cover_block(*p.imgs),
        "",
        f"> *{p.memoriam}*",
        "",
        p.cover_table.strip(),
        "",
        p.cast_energy.strip(),
        "## The Legend",
        "",
        p.legend,
        "",
        "## The Interview",
        "",
        p.interview.strip(),
        "",
        "## Beginner",
        "",
        p.beginner,
        "",
        "## Intermediate",
        "",
        p.intermediate,
        "",
        "## Expert",
        "",
        p.expert,
        "",
        "---",
        "",
        f"**Next:** {p.next_link}",
        "",
        FOOTER,
    ]
    return "\n".join(parts)


def stack_pages() -> list[StackPage]:
    W = "images/wiki"
    return [
        StackPage(
            "01-Getting-Started.md", "Getting Started", "Issues 31–33",
            "You want the grin *now* — rose-gold recruitment on Issue 31, Ellie’s THERMO_PINK cheer at 2 AM on Issue 33. "
            "Clone, `./linux.sh run`, and let the splash prove the pipeline is real. Magazine magnetism; engineering underneath.",
            (f"{W}/start/getting_started/01_amouranth.png", f"{W}/start/getting_started/02_newbie.png", f"{W}/start/getting_started/03_ellie.png"),
            "In memoriam: **The Golden Era** — MS-DOS 6.x, QBASIC, and everyone who kept a 486 alive long enough to see Vulkan.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | First boot | **31** | Amouranth · rose-gold | clone · `./linux.sh` · splash |
                | Scared newbie | **32** | First-build panic | deps · black screen |
                | Headless cheer | **33** | Captain Ellie · THERMO_PINK | CI · grep · exit codes |"""),
            cast_energy_table([
                ("31", "**Amouranth** · 32", "Rose recruitment burst", "Ammo ✦"),
                ("33", "**Ellie Fier** · not public", "Pink CI cheer arcs", "Ellie ✦"),
            ]),
            "Issue 31 is the recruitment cover — beautiful cowgirl energy pointing at the ritual like a magazine exclusive. "
            "Issue 32 honors every developer who stared at a black window. Issue 33 is Ellie at 2 AM with `HEADLESS=1` — "
            "**cute does not mean helpless**.",
            dedent("""\
                Next Generation honest start — no fake one-click magic. Linux. Vulkan 1.4+ GPU. C++23. SDL3 via `linux.sh`.

                ```bash
                git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
                cd AMOURANTHRTX
                chmod +x linux.sh
                ./linux.sh
                ./linux.sh run
                ```

                **First run:** `aos_load` splash → taskbar/wallpaper → Captain status block every ~5 s. ELLIE: FPS, GPU ms, VRAM, thermo.

                Headless CI — Ellie cover Issue 33:
                ```bash
                AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=60 ./build/bin/Linux/AMOURANTHRTX
                ```

                | Env | Effect |
                |-----|--------|
                | `HEADLESS=1` | No window |
                | `MAX_FRAMES=N` | Bounded exit |
                | `SKIP_HOTSWAP=1` | Skip background x86 compile |
                | `FIELD_DEBUG=1` | Field HUD |
                | `RTX_PROBES=1` | RTX probe buffer |

                Console: `level puny|adept|tidewalker`."""),
            "Clone, build, run — commands above. First grin when `C:\\>` or desktop answers.",
            "Headless pattern and env table above. Read logs from terminal; do not trust the painting's OCR.",
            "`boot_x86_canvas()` loads `aos_load`, queues hotswap to `x86`, sets `ProgramsCanvasReady` when Vk pipeline live. "
            "`sync_x86_compile_active` vs `hotswap_compile_active` split boot splash from background compile.",
            "[12-Glossary](12-Glossary)",
        ),
        StackPage(
            "12-Glossary.md", "Glossary", "Issues 34–36",
            "Definitions with magazine confidence — Ellie reads terms in THERMO_PINK; Ammo points at recruitment words in rose-gold. "
            "Sober professor on Issue 34; beautiful leads on 35–36.",
            (f"{W}/start/glossary/01_professor.png", f"{W}/start/glossary/02_ellie.png", f"{W}/start/glossary/03_amouranth.png"),
            "In memoriam: **The Numbers** — Landauer in the margins, entropy in the log.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Professor dict | **34** | Sober terms | Field Die · bus · FCC |
                | Ellie reads | **35** | Captain Ellie | glossary · ELLIE categories |
                | Ammo pointer | **36** | Amouranth · 32 | GPL · 3% · hotswap |"""),
            cast_energy_table([
                ("35", "**Ellie Fier**", "Glossary grep glow", "Ellie ✦"),
                ("36", "**Amouranth** · 32", "Pointer glamour wash", "Ammo ✦"),
            ]),
            "Issue 34 is the sober dictionary professors cite. Issue 35 is Ellie making grep romantic. "
            "Issue 36 is Ammo proving emblem glamour and GPL honesty coexist.",
            "Core terms: **Field Die** (GPU x86 + guest RAM), **data_bus[64]**, **FCC** knobs, **fabric trio**, **thermo accountant**. "
            "When OCR on a cover disagrees with [ON_IMAGE_TEXT.md](md/meta/ON_IMAGE_TEXT.md), markdown wins.",
            "Run the glossary when a term confuses you. Beginner tier starts here after Getting Started.",
            "`Classic ∪ X86Fields = one rtx()`. Canvas swipe changes shader family; default is Field Die.",
            "Cite `Pipeline.hpp`, `FieldLayer.hpp`, `FieldPlatform.hpp`. `FIELD_LAYOUT_VERSION = 5`.",
            "[11-Build-And-Run](11-Build-And-Run)",
        ),
        StackPage(
            "11-Build-And-Run.md", "Build & Run", "Issues 64–66",
            "Tide Temple build energy — ocean banners, rose-gold `./linux.sh` ritual on Issue 65, professor sobriety on CMake cache. "
            "You want the binary; we make the path gorgeous.",
            (f"{W}/start/build_and_run/01_temple.png", f"{W}/start/build_and_run/02_amouranth.png", f"{W}/start/build_and_run/03_professor.png"),
            "In memoriam: **The Tide Temple** — every `./linux.sh` banner is a compile hymn.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Water Temple | **64** | Builders | CMake · C++23 · SDL3 |
                | linux.sh ritual | **65** | Amouranth · 32 | script · binary path |
                | CMake sober | **66** | Professor | pipeline cache · CI grep |"""),
            cast_energy_table([
                ("65", "**Amouranth** · 32", "Script ritual radiance", "Ammo ✦"),
            ]),
            "Issue 64 is the Tide Temple ritual. Issue 65 is Ammo pointing at `./linux.sh` like a cover exclusive. "
            "Issue 66 is professor CMake — cache, embed, grep gates.",
            dedent("""\
                ```bash
                ./linux.sh          # full build
                ./linux.sh single   # one target during shader edits
                ./linux.sh run      # build + launch
                ./linux.sh dos      # embed RTX-DOS image
                ```

                Binary: `build/bin/Linux/AMOURANTHRTX`. Demos/ holds prebuilts. Pipeline cache: `assets/cache/vulkan_compute.cache`."""),
            "`./linux.sh` then `./linux.sh run`. Grep `STATUS` before you celebrate.",
            "Parallel build on `dos_slice_embed` is fixed upstream. Windows: `windows.ps1` mirrors targets.",
            "CMake C++23, Vulkan 1.4+, SDL3. `vulkan_compute.cache` speeds hotswap. CI: `HEADLESS=1 MAX_FRAMES=N`.",
            "[02-Architecture](02-Architecture)",
        ),
        StackPage(
            "02-Architecture.md", "Architecture", "Issues 37–39",
            "Layers that stack like a magazine spread — Ammo on the couch of dispatch graphs (Issue 38), professors on the blueprint, "
            "one scared nerd learning hybrid RT and x86 share a heartbeat. Glamour sells; headers settle.",
            (f"{W}/stack/architecture/01_professors.png", f"{W}/stack/architecture/02_amouranth.png", f"{W}/stack/architecture/03_nerd.png"),
            "In memoriam: **Khronos** — the API throne behind every `rtx()` dispatch.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Blueprint | **37** | Professors | host → Navigator → Pipeline |
                | Layer couch | **38** | Amouranth · 32 | RayCanvas · dispatch |
                | rtx() scared | **39** | Pipeline nerd | Classic TLAS vs x86 |"""),
            cast_energy_table([
                ("38", "**Amouranth** · 32", "Layer couch rose light", "Ammo ✦"),
            ]),
            "Issue 37: sober blueprint — small host, fat GPU. Issue 38: sexy-tame proof glamour and dispatch coexist. "
            "Issue 39: hybrid RT budget anxiety made honest.",
            dedent("""\
                ```
                input → pack FieldSocket or PushConstants
                      → FieldLayer::pumpAll
                      → thermo accountant fill
                      → dispatch active canvas
                      → present
                ```

                `rtx()` holds Vulkan, TLAS (classic), `GPUFabric`, sealed `TotalTime`. Hybrid HW RT + RTXGI: classic only (F2/F3)."""),
            "`main.cpp` → `Navigator` → `RayCanvas` + `Pipeline` + `FieldLayer`. Interesting work in `dispatch_canvas`.",
            "Per-frame gospel above. x86 is compute field console; classic is SDF swipe path.",
            "Classic bindings 0–10; Field bindings image 0, die SSBO 1, accountant 2, fabric 8–10, chrome 11–14. "
            "`updateHardwareFromAnalogFields()` drives `rtx().hardwareFabric`.",
            "[04-Field-Die](04-Field-Die)",
        ),
        StackPage(
            "04-Field-Die.md", "Field Die", "Issues 40–42",
            "The console queen on Issue 40 — rose-gold proof the chrome path works. Big Grin terror on 41. Professor map on 42. "
            "Appeal on the cover; `C:\\>` underneath.",
            (f"{W}/stack/field_die/01_amouranth.png", f"{W}/stack/field_die/02_biggrin.png", f"{W}/stack/field_die/03_professor.png"),
            "In memoriam: **Big Grin** — guest RAM, and the grin when `C:\\>` answers inside Vulkan.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Die console | **40** | Amouranth · 32 | FieldSocket · chrome |
                | Big Grin crew | **41** | Scared funny | SSBO · tamper abort |
                | SSBO map | **42** | Professor | GDT/IDT/TLB · layout v5 |"""),
            cast_energy_table([
                ("40", "**Amouranth** · 32", "Console queen energy", "Ammo ✦"),
            ]),
            "The Field Die is the second brain — 64 MiB guest RAM, registers, page tables in one SSBO. "
            "Issue 41 is the meme made operational. Issue 42 is the professor with the map.",
            dedent("""\
                | Quantity | Value |
                |----------|-------|
                | `GUEST_RAM_BYTES` | 64 MiB |
                | VGA text | `0xB8000` |
                | C: mirror | `0x01000000` |
                | Default cycles/frame | 131072 |

                **FieldSocket** every dispatch. F10 resets the die. `./linux.sh dos` for RTX-DOS image."""),
            "Default canvas is Field Die (`x86.comp`), not classic raymarch unless you swipe.",
            "`ControlRtxDos` (64), `ControlAmmoExec` (1024), `ControlFieldDebugHud` (2048). Skip hotswap: `AMOURANTHRTX_SKIP_HOTSWAP=1`.",
            "SSBO: registers + `RAM[0x800000/4]` + GDT/IDT/TLB. `DIE_HEADER_UINTS = 39`. FieldX86Core lineage. Boot: `FieldDos::bootGuest` → AMMOFAT → chrome.",
            "[05-Data-Bus](05-Data-Bus) · **Legend:** [Legends#issue-29--the-field-die--legend-big-grin](Legends#issue-29--the-field-die--legend-big-grin)",
        ),
        StackPage(
            "05-Data-Bus.md", "Data Bus", "Issues 43–45",
            "Rosa’s nervous system with beautiful operators — Ellie on the wheel (Issue 43), Ammo glamorous on the telemetry spine (Issue 45). "
            "64 slots; one spine; magazine-grade observability.",
            (f"{W}/stack/data_bus/01_ellie.png", f"{W}/stack/data_bus/02_techs.png", f"{W}/stack/data_bus/03_amouranth.png"),
            "In memoriam: **Rosa Parks & the Bus** — humans steer; logic rides shotgun.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Bus operator | **43** | Captain Ellie | `data_bus[64]` · slot 42 |
                | Tech pair | **44** | Gil Kane clarity | registry · VGA · FAT |
                | Telemetry queen | **45** | Amouranth · 32 | packToDataBus |"""),
            cast_energy_table([
                ("43", "**Ellie Fier**", "Bus wheel pink pulse", "Ellie ✦"),
                ("45", "**Amouranth** · 32", "Telemetry queen spine", "Ammo ✦"),
            ]),
            "Issue 43: Ellie cute at the wheel, never -1. Issue 44: two techs map 64 slots. "
            "Issue 45: glamour on the spine because telemetry deserves magazine composition.",
            "`data_bus[64]` mirrors host state every frame via `packToDataBus`. Slot 42: AmmoOS desktop vs console shell. "
            "`FIELD_LAYOUT_VERSION` gates compatibility.",
            "The bus is telemetry spine — not full RAM DMA cosplay. Beginners grep slot meanings in glossary.",
            "Registry, VGA, FAT, input ranges mapped across slots 0–63.",
            "Cite `FieldLayer.hpp` for pack layout. Address bus truth in Expert tier alongside `FieldPlatform.hpp`.",
            "[06-AmmoOS](06-AmmoOS)",
        ),
        StackPage(
            "06-AmmoOS.md", "AmmoOS", "Issues 46–48",
            "Desktop religion with rose-gold Start menu energy — Amouranth chrome on Issue 46, Ellie admin glow on 47, DOS fan scared face on 48. "
            "Taskbar theology you *want* on your wallpaper.",
            (f"{W}/stack/ammoos/01_amouranth.png", f"{W}/stack/ammoos/02_ellie.png", f"{W}/stack/ammoos/03_dosfan.png"),
            "In memoriam: **The Golden Era** — MS-DOS desktop culture meets RTX chrome.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Start menu | **46** | Amouranth · 32 | `FieldAmouranthOs::boot` |
                | Desktop admin | **47** | Captain Ellie | texture sync · emu gating |
                | COMMAND.COM | **48** | DOS fan | RTX-DOS 7.0 · shutdown |"""),
            cast_energy_table([
                ("46", "**Amouranth** · 32", "Start menu starburst", "Ammo ✦"),
                ("47", "**Ellie Fier**", "Desktop admin soft glow", "Ellie ✦"),
            ]),
            "AmouranthOS chrome: taskbar, wallpaper, Start over guest VGA. Ellie administers sync without tick storms. "
            "Issue 48 is COMMAND.COM culture on the die.",
            "`FieldAmouranthOs::boot()` seeds chrome RAM. Bindings 11–14: portrait, wallpaper, icons, RTX font SDF. "
            "`sync_aos_textures()` · emu gating. Shutdown via `FieldAmouranthExitConfirm`.",
            "Boot proves chrome path: splash → desktop → status block.",
            "Desktop is not a tick storm — grep texture sync before blaming the emblem.",
            "RTX-DOS 7.0 panel. `ControlAmmoExec` flag. Full boot chain in `FieldDos::bootGuest`.",
            "[07-Emulators-CHIPS](07-Emulators-CHIPS)",
        ),
        StackPage(
            "07-Emulators-CHIPS.md", "Emulators (CHIPS)", "Issues 49–51",
            "Cartridge insert glamour on Issue 51 — Ammo proves the path from Start menu to guest RAM. NES/SNES/Genesis crew on 49; "
            "6502 professor sobriety on 50. Silicon religion, magazine flair.",
            (f"{W}/stack/chips/01_gamers.png", f"{W}/stack/chips/02_professor.png", f"{W}/stack/chips/03_amouranth.png"),
            "In memoriam: **Golden Era gamers** — insert, tick, play.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Cart gamers | **49** | NES·SNES·Genesis | CHIPS/ · 75 headers |
                | 6502 sober | **50** | Professor | header-only silicon |
                | Cartridge insert | **51** | Amouranth · 32 | FieldAmmo* · AppId |"""),
            cast_energy_table([
                ("51", "**Amouranth** · 32", "Cartridge insert flair", "Ammo ✦"),
            ]),
            "75 header-only files under `Navigator/engine/CHIPS/`. Zero DLL cosplay. Issue 51: sexy insert proof; sober framebuffer bytes.",
            "Tick when `ProgramsCanvasReady` and `emuAdvancesFrames` allow. Guest RAM framebuffer truth from Start to die.",
            "Insert cart from Start menu; watch guest RAM FB update.",
            "NES, SNES, Genesis, SMS, Atari 2600 — gating via `ProgramsCanvasReady`.",
            "`FieldAmmoNes` · AppId dispatch. 6502, Z80, 2C02, YM2612 headers — cite `CHIPS/` tree.",
            "[08-Canvas-Shaders](08-Canvas-Shaders)",
        ),
        StackPage(
            "08-Canvas-Shaders.md", "Canvas Shaders", "Issues 52–54",
            "One file, whole world — shader artist aura on Issue 52, Ellie launch-director pink on 53, split-nerd anxiety on 54. "
            "Inigo canon meets Field Die default.",
            (f"{W}/stack/canvas_shaders/01_amouranth.png", f"{W}/stack/canvas_shaders/02_ellie.png", f"{W}/stack/canvas_shaders/03_split.png"),
            "In memoriam: **Inigo Quilez** — SDF stepping the classic path still walks.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Shader artist | **52** | Amouranth · 32 | `CANVAS.comp` one-file |
                | Hotswap Ellie | **53** | Captain Ellie | aos_load → x86 |
                | Split nerd | **54** | Steve Ditko vibe | X86Fields vs Classic |"""),
            cast_energy_table([
                ("52", "**Amouranth** · 32", "Shader artist aura", "Ammo ✦"),
                ("53", "**Ellie Fier**", "Hotswap launch pink", "Ellie ✦"),
            ]),
            "Issue 52: one `.comp` rules visuals. Issue 53: Ellie watches aos_load → background x86 compile. "
            "Issue 54: two canvas kinds, one fabric + accountant.",
            "`CANVAS.comp` / `Amouranth.comp` with push constants. `aos_load` splash → hotswap to `x86`. "
            "Pipeline cache at `assets/cache/vulkan_compute.cache`.",
            "Canvas swipe changes shader family. Default index 0 is Field Die.",
            "X86Fields vs Classic share fabric images 8–10. `field_descriptor_layout` vs classic push blocks.",
            "`ProgramsCanvasReady` gates emulators until live `x86` replaces `aos_load`. Cite `Pipeline.hpp` hotswap.",
            "[03-Field-Fabric](03-Field-Fabric)",
        ),
        StackPage(
            "03-Field-Fabric.md", "Field Fabric", "Issues 55–57",
            "Propalactic spirals deserve magazine composition — Ammo on the rose swirl (Issue 56), physicists sober on 55, Landauer bridge on 57. "
            "Sexy field; sober CFL.",
            (f"{W}/physics/field_fabric/01_physicists.png", f"{W}/physics/field_fabric/02_amouranth.png", f"{W}/physics/field_fabric/03_professor.png"),
            "In memoriam: **Landauer & Bennett** — entropy production in the log.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Phi thermo flow | **55** | Physicists | Phi · Thermo · Flow |
                | Spiral Ammo | **56** | Amouranth · 32 | propalactic inject |
                | Landauer bridge | **57** | Professor | hardwareFabric |"""),
            cast_energy_table([
                ("56", "**Amouranth** · 32", "Spiral field rose swirl", "Ammo ✦"),
            ]),
            "Three GPU images evolve each frame: Phi potential, Thermo heat/entropy, Flow velocity. "
            "Issue 56: glamour on spirals; CFL guard prevents NaN.",
            "FCC knobs: `TimeScale`, `ThermoAlpha`, `WaveSpeed`, `GateFidelity`, `EntropyFloor`. "
            "Mouse probe injects heat/vortex/phase. `updateHardwareFromAnalogFields()` → `rtx().hardwareFabric`.",
            "Fabric trio is simulation health — not decoration.",
            "Propalactic scale rides cosmic tide knob. Cross-couple via fabric dispatch.",
            "Irreversibility is a line item. Cite thermo accountant binding 2 alongside fabric images 8–10.",
            "[09-Thermo-Accountant](09-Thermo-Accountant)",
        ),
        StackPage(
            "09-Thermo-Accountant.md", "Thermo Accountant", "Issues 58–60",
            "THERMO_PINK telemetry romance — Ellie reads bus mirror slots at 3 AM (Issue 59). Professor receipt printer on 58. "
            "F4 honesty on 60. Cute grep; hard numbers.",
            (f"{W}/physics/thermo_accountant/01_professor.png", f"{W}/physics/thermo_accountant/02_ellie.png", f"{W}/physics/thermo_accountant/03_ops.png"),
            "In memoriam: **The Numbers** — Landauer asked for the log file.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | Entropy sober | **58** | Professor | binding 2 SSBO |
                | Captain telemetry | **59** | Captain Ellie | data_bus[24..28] |
                | Maint cost | **60** | Ops scared | F4 · prevMaintCost |"""),
            cast_energy_table([
                ("59", "**Ellie Fier**", "THERMO_PINK telemetry", "Ellie ✦"),
            ]),
            "Phase 1 thermodynamic accountant on binding 2 every dispatch. entropyThisFrame, maint cost, free energy. "
            "Ellie makes grep romantic; professors cite the same numbers.",
            "`data_bus[24..28]` mirrors accountant slots. F4 turns maintenance cost honest. `hostHeat` Landauer metaphor.",
            "Thermo lines appear in status block and ELLIE stderr.",
            "Grep `entropy|Boundary|prevMaint` in logs. THERMO_PINK categories in ELLIE.",
            "Binding 2 entropy SSBO every `dispatch_canvas`. Landauer framing in Expert citations.",
            "[10-Observability](10-Observability)",
        ),
        StackPage(
            "10-Observability.md", "Observability", "Issues 61–63",
            "Grep is love — Ellie romance on Issue 61, Amouranth status-block glamour on 62, dawn CI on 63. "
            "Magazine telemetry; professor numbers.",
            (f"{W}/physics/observability/01_ellie.png", f"{W}/physics/observability/02_amouranth.png", f"{W}/physics/observability/03_ci.png"),
            "In memoriam: **Captain Ellie** — status blocks that tell the truth at 3 AM.",
            dedent("""\
                | Cover | Issue | Cast | Packs |
                |-------|-------|------|-------|
                | ELLIE grep | **61** | Captain Ellie | categories · file:line |
                | Status block | **62** | Amouranth · 32 | FPS · VRAM · GPU ms |
                | HEADLESS CI | **63** | CI nerd | probes · exit codes |"""),
            cast_energy_table([
                ("61", "**Ellie Fier**", "Grep romance sparks", "Ellie ✦"),
                ("62", "**Amouranth** · 32", "Status block glamour", "Ammo ✦"),
            ]),
            "Observability is romance — ELLIE categories, Captain block every ~5 s, grep patterns you teach a friend.",
            dedent("""\
                ```bash
                grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' /tmp/my_rtx_test.log
                ```

                ```bash
                AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \\
                  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
                ```

                `FieldRuntimeInfo` + ELLIE stderr mirror for CI."""),
            "Watch status block in windowed run. Learn three grep patterns.",
            "HEADLESS + MAX_FRAMES for bounded CI. RTX_PROBES for debug ring.",
            "Entropy, boundary thermo, maintenance cost, free energy — cite accountant + bus mirror layout.",
            "[GameDevelopers](GameDevelopers)",
        ),
    ]


def write_home() -> None:
    content = dedent("""\
        # AMOURANTHRTX Field Guide — Issues 28–30

        ## Appeal

        **We love appeal.** Three hero covers you want on your coffee table — rose-gold Amouranth (32), THERMO_PINK Ellie, Friends duo energy on Issue 30. Slightly girly [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md) magnetism; engineering you can grep underneath.

        ## BIG GRIN — Issues 28 · 29 · 30

        | Issue 28 — AMOURANTHRTX | Issue 29 — Field Die | Issue 30 — AMOURANTH FOREVER |
        | :---: | :---: | :---: |
        | ![Issue 28](images/heroes/main_hero_amouranthrtx.png) | ![Issue 29](images/heroes/main_hero_field_die.png) | ![Issue 30](images/heroes/main_hero_friends.png) |

        <p align="center">
          <img src="images/heroes/main_hero_amouranthrtx.png" width="32%" alt="Issue 28" />
          <img src="images/heroes/main_hero_field_die.png" width="32%" alt="Issue 29" />
          <img src="images/heroes/main_hero_friends.png" width="32%" alt="Issue 30" />
        </p>

        > *In memoriam: The Tide Temple · Big Grin · Rosa Parks & the Bus — three covers, one engine.*

        | Cover | Issue | Legend | Style homage |
        |-------|-------|--------|--------------|
        | AMOURANTHRTX | **28** | [Tide Temple](Legends#issue-28--amouranthrtx--legend-the-tide-temple) | Jim Lee · Issue 1 |
        | Field Die | **29** | [Big Grin](Legends#issue-29--the-field-die--legend-big-grin) | Kirby · Issue 10 |
        | AMOURANTH FOREVER | **30** | [Rosa's Bus](Legends#issue-30--amouranth-forever--legend-rosa-parks--the-bus) | Marie Severin · Issue 14 |

        ## Cast Energy

        | Friend | Age | Energy | Role |
        |--------|-----|--------|------|
        | **Amouranth** | **32** | Rose-gold cowgirl radiance | Emblem · wallpaper proof |
        | **Captain Ellie** | not public | THERMO_PINK grep glow | ELLIE logs · status block |
        | **Friends duo** | — | Issue 30 FIG C · Friends ✦ | Bus theology · fabric |

        *""" + META + """*

        ## The Legend

        Issues 28–30 open the Next Generation arc. Issue 28 recruits — one canvas, Field Die default. Issue 29 is scare-and-grin: `C:\\>` on a CRT that should not work. Issue 30 is bus theology: friends, fabric, forever.

        ## The Interview

        **What ships today:** `x86.comp` + guest RAM SSBO + RTX-DOS 7.0 + AmouranthOS chrome + thermo accountant on every `Pipeline::dispatch_canvas`. Classic `CANVAS.comp` still swipes from Options.

        ```bash
        git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
        cd AMOURANTHRTX && ./linux.sh run
        ```

        Splash → desktop → status block → thermo lines you can grep. Sexy on the poster. Sober in the header.

        ## Beginner

        Default runtime is **Field Die** (`x86.comp`). `aos_load` splash → AmouranthOS chrome → ELLIE logs. Keys: F1 adaptive · F7 camera reset · F10 die reset.

        ## Intermediate

        | Kind | Shader | Push |
        |------|--------|------|
        | `X86Fields` | `x86`, `aos_load` | `FieldSocket` + die SSBO |
        | `Classic` | `CANVAS`, `Amouranth`, … | `PushConstants` |

        ## Expert

        Repo anchors: `Pipeline.hpp`, `FieldLayer.hpp`, `FieldPlatform.hpp`, `x86.comp`, `CHIPS/`. `FIELD_LAYOUT_VERSION = 5`.

        ---

        **Next:** [01-Getting-Started](01-Getting-Started)

        """ + FOOTER)
    write("Home.md", content)


def write_sidebar() -> None:
    content = dedent("""\
        # AMOURANTHRTX — BIG GRIN Field Guide

        ## Appeal

        **We love appeal.** 22 pages of Next Generation '97 energy — rose-gold **Amouranth** (32) and beautiful **Ellie Fier** (THERMO_PINK) lead the cast energy images. Slightly girly [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md). Magazine confidence; grep underneath.

        ## BIG GRIN — Issues 28 · 29 · 30

        | Issue 28 | Issue 29 | Issue 30 |
        | :---: | :---: | :---: |
        | ![28](images/heroes/main_hero_amouranthrtx.png) | ![29](images/heroes/main_hero_field_die.png) | ![30](images/heroes/main_hero_friends.png) |

        **Cast:** Amouranth **32**, rose-gold · Ellie beautiful, THERMO_PINK · [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md) · [ENERGY_IMAGES](md/meta/ENERGY_IMAGES.md) · [APPEAL_EDGE](md/meta/APPEAL_EDGE.md)

        **Panels:** FIG A engine → **FIG C cast energy** → FIG B legends → credits ([ON_IMAGE_TEXT](md/meta/ON_IMAGE_TEXT.md))

        Regenerate: `python3 scripts/gen_full_wiki.py`

        ---

        ## Welcome — Start Here

        - [Home](Home) — hero trilogy, appeal hook, interview truth
        - [Getting Started](01-Getting-Started) — clone, `./linux.sh`, first splash
        - [Glossary](12-Glossary) — terms, acronyms, field vocabulary
        - [Build & Run](11-Build-And-Run) — CI, env vars, bounded exit

        ## Run It (Beginner)

        | Page | What You Get |
        |------|--------------|
        | [Getting Started](01-Getting-Started) | Clone ritual, keys, env table |
        | [Glossary](12-Glossary) | Field Die, fabric, push constants |
        | [Build & Run](11-Build-And-Run) | `linux.sh` modes, headless CI |
        | [Home](Home) | Legend, interview, map |

        ```bash
        git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
        cd AMOURANTHRTX && ./linux.sh run
        ```

        ## Map It (Intermediate)

        | Page | System |
        |------|--------|
        | [Architecture](02-Architecture) | `rtx()` singleton, dispatch flow |
        | [Field Die](04-Field-Die) | `x86.comp`, guest RAM SSBO |
        | [Data Bus](05-Data-Bus) | `FieldLayer`, socket layout |
        | [AmmoOS](06-AmmoOS) | Desktop chrome, splash |
        | [CHIPS](07-Emulators-CHIPS) | Emulator gating |
        | [Canvas Shaders](08-Canvas-Shaders) | `CANVAS.comp`, hotswap |

        ## Physics & Telemetry

        | Page | Signal |
        |------|--------|
        | [Field Fabric](03-Field-Fabric) | Phi · Thermo · Flow weave |
        | [Thermo Accountant](09-Thermo-Accountant) | Binding 2, per-dispatch |
        | [Observability](10-Observability) | Entropy, boundary, grep |

        ## Game Dev & Professional

        | Page | Audience |
        |------|----------|
        | [Game Developers](GameDevelopers) | Iteration, SDF, telemetry |
        | [Performance](Performance) | RTX runtime, baselines |
        | [Commercial](Commercial) | 3% model, GPL path |
        | [Working with Grok](WorkingWithGrok) | Clone · debug · wiki ritual |

        ## Dave Perry Articles

        | Article | Issue |
        |---------|-------|
        | [Article 28 — AMOURANTHRTX](Article-28-AMOURANTHRTX) | **28** |
        | [Article 29 — Field Die](Article-29-Field-Die) | **29** |
        | [Article 30 — Friends](Article-30-Friends) | **30** |

        ## Memoriam

        - [Legends](Legends) — issue legends, cast, style homages
        - [Memoriums](Memoriums) — credits, lineage, present-day cast

        ## Ad Gallery

        <p align="center">
          <img src="images/ads/ad_amouranthrtx_main.png" width="48%" alt="AMOURANTHRTX ad" />
          <img src="images/ads/ad_field_die_big_grin.png" width="48%" alt="Field Die ad" />
        </p>

        [Engine repo](https://github.com/ZacharyGeurts/AMOURANTHRTX) · [NextGeneration](https://github.com/ZacharyGeurts/NextGeneration)

        """ + FOOTER)
    write("_Sidebar.md", content)


def write_articles() -> None:
    for name, issue, hero, title, appeal, body in [
        ("Article-28-AMOURANTHRTX.md", 28, "main_hero_amouranthrtx.png", "AMOURANTHRTX",
         "Issue 28 recruits with rose-gold cowgirl magnetism — age 32, beautiful emblem proof that one canvas holds premium stylized character *and* a field die.",
         "AMOURANTHRTX is the Vulkan field computer: one canvas, Field Die default, thermo accountant every dispatch. Jim Lee homage · Tide Temple legend."),
        ("Article-29-Field-Die.md", 29, "main_hero_field_die.png", "The Field Die",
         "Big Grin terror with appeal — guest RAM on GPU, `C:\\>` inside Vulkan, scientists fleeing registry heat on the cover.",
         "64 MiB die · FieldSocket every dispatch · FieldX86Core lineage · F10 reset · tamper abort xenomorph frame."),
        ("Article-30-Friends.md", 30, "main_hero_friends.png", "AMOURANTH FOREVER",
         "Two beautiful friends — Amouranth rose-gold, Ellie THERMO_PINK — on the Friends ✦ duo energy panel. Bus theology with feminine glow.",
         "Phi · Thermo · Flow fabrics cross-couple. Rosa Parks memoriam: human at the wheel, Never -1. GPL free · 3% commercial."),
    ]:
        cast_block = ""
        if issue == 30:
            cast_block = dedent("""\

                ## Cast Energy

                | Friend | Age | Energy | Engine job |
                |--------|-----|--------|------------|
                | **Amouranth** | **32** | Rose-gold cowgirl radiance | Canvas emblem; wallpaper |
                | **Captain Ellie** | not public | THERMO_PINK beauty | ELLIE logs, status block |
                | **Friends duo** | — | FIG C · Friends ✦ | Bus + fabric theology |

                *""" + META + "*\n")
        elif issue == 28:
            cast_block = dedent("""\

                ## Cast Energy

                | Cast | Age | Energy |
                |------|-----|--------|
                | **Amouranth** | **32** | Rose-gold recruitment · FIG C · Ammo ✦ |

                *""" + META + "*\n")
        write(name, dedent(f"""\
            *Dave Perry · Issue {issue} · [Home](Home) · [Legends](Legends)*

            ## Appeal

            {appeal}

            ## BIG GRIN Cover

            ![Issue {issue}](images/heroes/{hero})

            <p align="center"><img src="images/heroes/{hero}" width="85%" alt="Issue {issue}" /></p>

            # {title} — Issue {issue}
            {cast_block}
            ## The Legend

            {body}

            ## The Interview

            See [Home](Home) Interview block and the numbered wiki pages for commands, env tables, and Expert citations.

            ```bash
            git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
            cd AMOURANTHRTX && ./linux.sh run
            ```

            ---

            **Next:** [Home](Home) · [Legends](Legends)

            {FOOTER}"""))


def write_professional() -> None:
    write("GameDevelopers.md", dedent(f"""\
        # For Game Developers with RTX Cards — Issues 67–69

        ## Appeal

        Fast iteration with magazine energy — Amouranth shader-artist aura, Ellie launch-director pink, split-nerd honesty. Ship stylized games on the RTX cards players actually own.

        ## BIG GRIN Covers

        {cover_block(
            "images/wiki/stack/canvas_shaders/01_amouranth.png",
            "images/wiki/stack/canvas_shaders/02_ellie.png",
            "images/wiki/stack/canvas_shaders/03_split.png")}

        ## Cast Energy

        | Cover | Cast | Energy |
        |-------|------|--------|
        | 52 | **Amouranth** · 32 | Shader artist aura |
        | 53 | **Ellie Fier** | Hotswap launch pink |

        *{META}*

        ## The Legend

        Three high-leverage wins: iteration velocity, hybrid RTX-mapped performance, live observability for balancing.

        ## The Interview

        **Daily loop:**
        ```bash
        ./linux.sh single
        AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee /tmp/iter.log
        ```

        Open console (`~`), `level puny`, tweak push constants, watch status block + thermo lines.

        ## Beginner

        Clone, build, run windowed. Feel adaptive + accumulation with live numbers.

        ## Intermediate

        Headless batches for comparable perf data. Grep entropy and boundary signals while iterating shaders.

        ## Expert

        Hybrid classic TLAS vs x86 compute console. Cite `Pipeline.hpp`, fabric FCC knobs, 3% commercial path in [Commercial](Commercial).

        ---

        **Next:** [Performance](Performance)

        {FOOTER}"""))

    write("Performance.md", dedent(f"""\
        # Performance on Consumer RTX — Issues 70–72

        ## Appeal

        Ellie grep romance meets dawn CI sobriety — beautiful telemetry presentation, honest exit codes. Performance you can measure, not vibe.

        ## BIG GRIN Covers

        {cover_block(
            "images/wiki/physics/observability/01_ellie.png",
            "images/wiki/physics/observability/02_amouranth.png",
            "images/wiki/physics/observability/03_ci.png")}

        ## Cast Energy

        | Cover | Cast | Energy |
        |-------|------|--------|
        | 61 | **Ellie Fier** | Grep romance sparks |
        | 62 | **Amouranth** · 32 | Status block glamour |

        *{META}*

        ## The Legend

        Sub-micron adaptive detail on consumer RTX without global frame collapse. Maintenance cost visible so you choose accumulation consciously.

        ## The Interview

        ```bash
        AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=300 AMOURANTHRTX_RTX_PROBES=1 \\
          ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee perf.log
        grep -E 'STATUS|GPU load|adaptive|VRAM|entropy' perf.log
        ```

        Capture baseline before/after shader or FCC knob changes.

        ## Beginner

        Watch FPS + GPU ms in status block. Note adaptive scale during heavy scenes.

        ## Intermediate

        Compare headless runs with fixed MAX_FRAMES. VRAM line helps SKU targeting.

        ## Expert

        Entropy and boundary thermo as complexity signals. Pipeline cache behavior during hotswap exit.

        ---

        **Next:** [Commercial](Commercial)

        {FOOTER}"""))

    write("Commercial.md", dedent(f"""\
        # Commercial Licensing & the 3% Model — Issues 73–75

        ## Appeal

        Honest licensing with magazine ads — rose-gold main hero energy, propalactic fields, thermo accountant receipt printer. GPL free path stays loud; 3% commercial stays transparent.

        ## BIG GRIN Covers

        {cover_block(
            "images/ads/ad_amouranthrtx_main.png",
            "images/ads/ad_propagalactic_fields.png",
            "images/ads/ad_thermo_accountant.png")}

        ## The Interview

        | Use Case | License | Cost |
        |----------|---------|------|
        | Non-commercial / open | GPL v3+ | Free |
        | Commercial shipping | 3% of revenue | 1% creator · 2% branding |

        Same features in free tier — telemetry, headless, hybrid behavior. Commercial changes legal terms for proprietary shipping.

        ```bash
        AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=N ./build/bin/Linux/AMOURANTHRTX
        ```

        ## Beginner

        GPL v3+ for non-commercial. Read [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md) for cast licensing context on emblem use.

        ## Intermediate

        3% buys iteration velocity, observability, headless CI, small auditable host vs heavy middleware.

        ## Expert

        Value comparison tables in repo docs. Ammo & Nick branding on commercial path.

        ---

        **Next:** [WorkingWithGrok](WorkingWithGrok)

        {FOOTER}"""))

    write("WorkingWithGrok.md", dedent(f"""\
        # Working with Grok — Issues 31–33

        ## Appeal

        Grok rides the bus — companion, not controller. Ellie THERMO_PINK at 2 AM, clone ritual rose-gold on Issue 31. Wiki + debug with your AI co-pilot.

        ## BIG GRIN Covers

        {cover_block(
            "images/wiki/start/getting_started/01_amouranth.png",
            "images/wiki/start/getting_started/02_newbie.png",
            "images/wiki/start/getting_started/03_ellie.png")}

        ## Cast Energy

        | Cover | Cast | Energy |
        |-------|------|--------|
        | 31 | **Amouranth** · 32 | Rose recruitment |
        | 33 | **Ellie Fier** | Pink CI cheer |

        *{META}*

        ## The Legend

        Grok helps clone, grep, and regenerate wiki panels — `python3 scripts/gen_full_wiki.py` when cast or appeal docs change.

        ## The Interview

        ```bash
        git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
        cd AMOURANTHRTX && ./linux.sh run
        grep -E 'STATUS|entropy|Boundary' /tmp/my_rtx_test.log
        ```

        Point Grok at `Pipeline.hpp`, `FieldLayer.hpp`, ELLIE logs. Markdown wins over cover OCR.

        ## Beginner

        Clone repo, run headless smoke, paste log snippets to Grok.

        ## Intermediate

        Regenerate wiki: panels → ON_IMAGE_TEXT → markdown.

        ## Expert

        Cross-reference [ON_IMAGE_TEXT.md](md/meta/ON_IMAGE_TEXT.md), [IMAGE_MANIFEST.md](md/meta/IMAGE_MANIFEST.md), memes archive `SG/memes/BigGrin/`.

        ---

        **Next:** [Home](Home)

        {FOOTER}"""))


def write_legends_memoriums() -> None:
    write("Legends.md", dedent(f"""\
        # Legends — Every Cover Is a Whole Issue

        ## Appeal

        **We love appeal.** Issues 28+ are packed magazine covers — Amouranth rose-gold and Ellie THERMO_PINK lead cast energy; professors and gaming legends credit FIG B. Homage, not official likenesses.

        *Archive:* `SG/memes/BigGrin/` · *Manifest:* [IMAGE_MANIFEST.md](md/meta/IMAGE_MANIFEST.md) · *Voice:* [APPEAL_EDGE.md](md/meta/APPEAL_EDGE.md)

        ## How to read a legend

        1. **Appeal** — one breath of magnetism
        2. **FIG A** — engine component first
        3. **FIG C** — cast energy when Ammo or Ellie appear
        4. **FIG B** — scientists & gaming heroes
        5. **Interview** — what the field actually does

        ## Main arc (Issues 28–30)

        ### Issue 28 — *AMOURANTHRTX* · Tide Temple

        Recruitment poster — Amouranth **32**, rose-gold energy. One canvas · Field Die default · `./linux.sh run`.

        ### Issue 29 — *The Field Die* · Big Grin

        Guest RAM on GPU. `C:\\>` inside Vulkan. FieldX86Core lineage · tamper abort.

        ### Issue 30 — *AMOURANTH FOREVER* · Rosa's Bus

        Friends duo FIG C ✦ — Amouranth + Ellie beautiful energy. Bus theology · fabric trio · Never -1.

        ## Cast energy index

        See [ENERGY_IMAGES.md](md/meta/ENERGY_IMAGES.md) — **18 cast-forward panels** across the wiki.

        ## Field stack (31–63)

        Full issue table in [IMAGE_MANIFEST.md](md/meta/IMAGE_MANIFEST.md). Every stack page carries Legend · Interview · Beginner · Intermediate · Expert tiers.

        ---

        **Next:** [Memoriums](Memoriums) · [Home](Home)

        {FOOTER}"""))

    write("Memoriums.md", dedent(f"""\
        # Memoriums & Credits — AMOURANTH FOREVER

        ## Appeal

        Credits with feminine glow — beautiful **Amouranth** (32) and **Ellie Fier** (THERMO_PINK) documented honestly. Cover material is [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md); markdown wins over OCR.

        ## In Memoriam

        | Dedication | For |
        |------------|-----|
        | **The Tide Temple** | Every `./linux.sh` banner |
        | **Big Grin** | Guest RAM and the grin when `C:\\>` answers |
        | **Rosa Parks & the Bus** | Human at the wheel · Never -1 |
        | **Captain Ellie** | ELLIE at 3 AM |
        | **The Numbers** | Landauer · Bennett · entropy in the log |

        ## Present-Day Cast (20 June 2026)

        | Cast | Age | Look | Sources |
        |------|-----|------|---------|
        | **Amouranth** | **32** (b. 2 Dec 1993) | Red-auburn hair, hat, denim, pink-red V-neck | [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md) |
        | **Captain Ellie** | not public | Night-owl musician; THERMO_PINK ELLIE | [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md) |

        Focus: [ENERGY_IMAGES](md/meta/ENERGY_IMAGES.md) · Regenerate: `python3 scripts/gen_full_wiki.py`

        ## Individuals & Groups

        Zachary Robert Geurts · Amouranth · Captain Ellie · Grok · Inigo Quilez · Landauer · Bennett · Dave Perry tone homage · Khronos · id Software lineage · Nintendo / Sega legends.

        Full tables in prior Memoriums revision — see repo history. Engine: [AMOURANTHRTX](https://github.com/ZacharyGeurts/AMOURANTHRTX).

        ---

        **Next:** [Legends](Legends) · [Home](Home)

        {FOOTER}"""))


def main() -> None:
    for page in stack_pages():
        write(page.filename, render_stack(page))
    write_home()
    write_sidebar()
    write_articles()
    write_professional()
    write_legends_memoriums()
    print(f"\nRegenerated wiki markdown under {ROOT}")


if __name__ == "__main__":
    main()