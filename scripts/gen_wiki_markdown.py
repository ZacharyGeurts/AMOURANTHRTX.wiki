#!/usr/bin/env python3
"""Regenerate all wiki markdown — 22 pages, 22 images. Home = credits hub."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent

from wiki_manifest import WIKI_22, WikiPage, by_file, cover_path, sync_page_images

ROOT = Path(__file__).resolve().parents[1]
FOOTER = "**AMOURANTH FOREVER** — horses, birds, Big Grin, Captain Ellie; engineering underneath."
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


def single_cover(page: WikiPage) -> str:
    img = cover_path(page)
    alt = f"Page {page.num} — {page.title}"
    return (
        f"![{alt}]({img})\n\n"
        f'<p align="center"><img src="{img}" width="72%" alt="{alt}" /></p>\n\n'
        f"*Page **{page.num} of 22** · Issues {page.issues} · "
        f"[IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md)*"
    )


def index_table() -> str:
    lines = [
        "| # | Page | Issues |",
        "|---|------|--------|",
    ]
    for p in WIKI_22:
        lines.append(f"| **{p.num}** | [{p.title}]({p.link}) | {p.issues} |")
    return "\n".join(lines)


def cast_energy_table(rows: list[tuple[str, str, str, str]]) -> str:
    lines = [
        "## Brand Covers",
        "",
        "| Cover | Lead | Energy | Brand |",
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
    memoriam: str
    cast_energy: str
    legend: str
    interview: str
    beginner: str
    intermediate: str
    expert: str
    next_link: str


def render_stack(p: StackPage) -> str:
    page = by_file(p.filename)
    parts = [
        f"# {p.title} — {p.issues}",
        "",
        "## Appeal",
        "",
        p.appeal,
        "",
        "## Cover",
        "",
        single_cover(page),
        "",
        f"> *{p.memoriam}*",
        "",
        p.cast_energy.strip(),
        "",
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
            "Amouranth recruits on Issue 31 — rose-gold cowgirl, horses on the range. Captain Ellie runs THERMO_PINK CI at 3 AM on Issue 33. "
            "Clone, `./linux.sh run`, let the splash prove the pipeline. Big Grin waits in the die.",
            "In memoriam: **The Golden Era** — MS-DOS 6.x, QBASIC, and everyone who kept a 486 alive long enough to see Vulkan.",
            cast_energy_table([
                ("31", "**Amouranth** · 32", "Rose recruitment burst", "Ammo ✦"),
                ("33", "**Amouranth** · 32", "Rose-gold CI burst", "Ammo ✦"),
            ]),
            "Issue 31: Amouranth recruitment — cowgirl emblem pointing at `./linux.sh` like a magazine exclusive. "
            "Issue 32 honors every developer who stared at a black window. Issue 33: Captain Ellie at 3 AM with `HEADLESS=1` — "
            "same hard numbers as the professors.",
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
            "Definitions with magazine confidence — Captain Ellie reads terms in THERMO_PINK; Amouranth points at recruitment words in rose-gold. "
            "Sober professor on Issue 34; cast leads on 35–36.",
            "In memoriam: **The Numbers** — Landauer in the margins, entropy in the log.",
            cast_energy_table([
                ("35", "**Amouranth** · 32", "Glossary rose glow", "Ammo ✦"),
                ("36", "**Amouranth** · 32", "Pointer glamour wash", "Ammo ✦"),
            ]),
            "Issue 34 is the sober dictionary professors cite. Issue 35 is Captain Ellie grep-sharp on every term. "
            "Issue 36 is Amouranth proving emblem glamour and GPL honesty coexist.",
            "Core terms: **Field Die** (GPU x86 + guest RAM), **data_bus[64]**, **FCC** knobs, **fabric trio**, **thermo accountant**. "
            "When OCR on a cover disagrees with [ON_IMAGE_TEXT.md](md/meta/ON_IMAGE_TEXT.md), markdown wins.",
            "Run the glossary when a term confuses you. Beginner tier starts here after Getting Started.",
            "`Classic ∪ X86Fields = one rtx()`. Canvas swipe changes shader family; default is Field Die.",
            "Cite `Pipeline.hpp`, `FieldLayer.hpp`, `FieldPlatform.hpp`. `FIELD_LAYOUT_VERSION = 5`.",
            "[11-Build-And-Run](11-Build-And-Run)",
        ),
        StackPage(
            "11-Build-And-Run.md", "Build & Run", "Issues 64–66",
            "Tide Temple build energy — ocean banners, Amouranth rose-gold on `./linux.sh` ritual (Issue 65), professor sobriety on CMake cache. "
            "Horses ride out; the binary ships.",
            "In memoriam: **The Tide Temple** — every `./linux.sh` banner is a compile hymn.",
            cast_energy_table([
                ("65", "**Amouranth** · 32", "Script ritual radiance", "Ammo ✦"),
            ]),
            "Issue 64 is the Tide Temple ritual. Issue 65 is Amouranth pointing at `./linux.sh` like a cover exclusive. "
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
            "Layers that stack like a magazine spread — Amouranth on the dispatch couch (Issue 38), professors on the blueprint, "
            "one scared nerd learning hybrid RT and x86 share a heartbeat. Rose-gold sells; headers settle.",
            "In memoriam: **Khronos** — the API throne behind every `rtx()` dispatch.",
            cast_energy_table([
                ("38", "**Amouranth** · 32", "Layer couch rose light", "Ammo ✦"),
            ]),
            "Issue 37: sober blueprint — small host, fat GPU. Issue 38: Amouranth proves rose-gold glamour and dispatch coexist. "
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
            "Amouranth on Issue 40 — rose-gold proof the chrome path works. **Big Grin** terror on 41. Professor map on 42. "
            "AMOURANTH on the cover; `C:\\>` underneath.",
            "In memoriam: **Big Grin** — guest RAM, and the grin when `C:\\>` answers inside Vulkan.",
            cast_energy_table([
                ("40", "**Amouranth** · 32", "Console queen energy", "Ammo ✦"),
            ]),
            "The Field Die is the second brain — 64 MiB guest RAM, registers, page tables in one SSBO. "
            "Issue 41 is **Big Grin** made operational. Issue 42 is the professor with the map.",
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
            "Rosa’s nervous system — Captain Ellie on the wheel (Issue 43), Amouranth on the telemetry spine (Issue 45). "
            "64 slots; one spine; magazine-grade observability.",
            "In memoriam: **Rosa Parks & the Bus** — humans steer; logic rides shotgun.",
            cast_energy_table([
                ("43", "**Amouranth** · 32", "Bus spine rose pulse", "Ammo ✦"),
                ("45", "**Amouranth** · 32", "Telemetry queen spine", "Ammo ✦"),
            ]),
            "Issue 43: Captain Ellie at the wheel, never -1. Issue 44: two techs map 64 slots. "
            "Issue 45: Amouranth on the spine — telemetry deserves magazine composition.",
            "`data_bus[64]` mirrors host state every frame via `packToDataBus`. Slot 42: AmmoOS desktop vs console shell. "
            "`FIELD_LAYOUT_VERSION` gates compatibility.",
            "The bus is telemetry spine — not full RAM DMA cosplay. Beginners grep slot meanings in glossary.",
            "Registry, VGA, FAT, input ranges mapped across slots 0–63.",
            "Cite `FieldLayer.hpp` for pack layout. Address bus truth in Expert tier alongside `FieldPlatform.hpp`.",
            "[06-AmmoOS](06-AmmoOS)",
        ),
        StackPage(
            "06-AmmoOS.md", "AmmoOS", "Issues 46–48",
            "Desktop religion with rose-gold Start menu — AmouranthOS chrome on Issue 46, Captain Ellie admin on 47, DOS fan on 48. "
            "Taskbar theology on guest VGA.",
            "In memoriam: **The Golden Era** — MS-DOS desktop culture meets RTX chrome.",
            cast_energy_table([
                ("46", "**Amouranth** · 32", "Start menu starburst", "Ammo ✦"),
                ("47", "**Amouranth** · 32", "Desktop chrome glow", "Ammo ✦"),
            ]),
            "AmouranthOS chrome: taskbar, wallpaper, Start over guest VGA. Captain Ellie administers sync without tick storms. "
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
            "Cartridge insert on Issue 51 — Amouranth proves the path from Start menu to guest RAM. NES/SNES/Genesis crew on 49; "
            "6502 professor sobriety on 50. Silicon religion, magazine flair.",
            "In memoriam: **Golden Era gamers** — insert, tick, play.",
            cast_energy_table([
                ("51", "**Amouranth** · 32", "Cartridge insert flair", "Ammo ✦"),
            ]),
            "75 header-only files under `Navigator/engine/CHIPS/`. Zero DLL cosplay. Issue 51: Amouranth insert proof; sober framebuffer bytes.",
            "Tick when `ProgramsCanvasReady` and `emuAdvancesFrames` allow. Guest RAM framebuffer truth from Start to die.",
            "Insert cart from Start menu; watch guest RAM FB update.",
            "NES, SNES, Genesis, SMS, Atari 2600 — gating via `ProgramsCanvasReady`.",
            "`FieldAmmoNes` · AppId dispatch. 6502, Z80, 2C02, YM2612 headers — cite `CHIPS/` tree.",
            "[08-Canvas-Shaders](08-Canvas-Shaders)",
        ),
        StackPage(
            "08-Canvas-Shaders.md", "Canvas Shaders", "Issues 52–54",
            "One file, whole world — Amouranth shader artist on Issue 52, Captain Ellie launch-director on 53, split-nerd anxiety on 54. "
            "Inigo canon meets Field Die default.",
            "In memoriam: **Inigo Quilez** — SDF stepping the classic path still walks.",
            cast_energy_table([
                ("52", "**Amouranth** · 32", "Shader artist aura", "Ammo ✦"),
                ("53", "**Amouranth** · 32", "Hotswap rose launch", "Ammo ✦"),
            ]),
            "Issue 52: one `.comp` rules visuals. Issue 53: Captain Ellie watches aos_load → background x86 compile. "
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
            "Propalactic spirals deserve magazine composition — Amouranth on the rose swirl (Issue 56), physicists sober on 55, Landauer bridge on 57. "
            "Rose-gold field; sober CFL.",
            "In memoriam: **Landauer & Bennett** — entropy production in the log.",
            cast_energy_table([
                ("56", "**Amouranth** · 32", "Spiral field rose swirl", "Ammo ✦"),
            ]),
            "Three GPU images evolve each frame: Phi potential, Thermo heat/entropy, Flow velocity. "
            "Issue 56: Amouranth on spirals; CFL guard prevents NaN.",
            "FCC knobs: `TimeScale`, `ThermoAlpha`, `WaveSpeed`, `GateFidelity`, `EntropyFloor`. "
            "Mouse probe injects heat/vortex/phase. `updateHardwareFromAnalogFields()` → `rtx().hardwareFabric`.",
            "Fabric trio is simulation health — not decoration.",
            "Propalactic scale rides cosmic tide knob. Cross-couple via fabric dispatch.",
            "Irreversibility is a line item. Cite thermo accountant binding 2 alongside fabric images 8–10.",
            "[09-Thermo-Accountant](09-Thermo-Accountant)",
        ),
        StackPage(
            "09-Thermo-Accountant.md", "Thermo Accountant", "Issues 58–60",
            "THERMO_PINK telemetry — Captain Ellie reads bus mirror slots at 3 AM (Issue 59). Professor receipt printer on 58. "
            "F4 honesty on 60. Hawk-eye grep; hard numbers.",
            "In memoriam: **The Numbers** — Landauer asked for the log file.",
            cast_energy_table([
                ("59", "**Amouranth** · 32", "Rose-gold thermo", "Ammo ✦"),
            ]),
            "Phase 1 thermodynamic accountant on binding 2 every dispatch. entropyThisFrame, maint cost, free energy. "
            "Captain Ellie reads the same numbers professors cite.",
            "`data_bus[24..28]` mirrors accountant slots. F4 turns maintenance cost honest. `hostHeat` Landauer metaphor.",
            "Thermo lines appear in status block and ELLIE stderr.",
            "Grep `entropy|Boundary|prevMaint` in logs. THERMO_PINK categories in ELLIE.",
            "Binding 2 entropy SSBO every `dispatch_canvas`. Landauer framing in Expert citations.",
            "[10-Observability](10-Observability)",
        ),
        StackPage(
            "10-Observability.md", "Observability", "Issues 61–63",
            "Hawk-eye observability — birds watch from above. Captain Ellie grep on Issue 61, Amouranth status-block on 62, dawn CI on 63. "
            "Magazine telemetry; professor numbers.",
            "In memoriam: **Captain Ellie** — status blocks that tell the truth at 3 AM.",
            cast_energy_table([
                ("61", "**Amouranth** · 32", "Hawk-eye rose grep", "Ammo ✦"),
                ("62", "**Amouranth** · 32", "Status block glamour", "Ammo ✦"),
            ]),
            "Observability is hawk-eye discipline — ELLIE categories, Captain block every ~5 s, grep patterns you teach a friend.",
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
    home = by_file("Home.md")
    content = "\n".join([
        "# AMOURANTH — Field Guide",
        "",
        "**22 pages · 22 images — every cover is AMOURANTH brand.** Rose-gold cowgirl emblem on every page. "
        "Vulkan field computer underneath. Horses on the range. Hot magazine energy; engineering you can grep.",
        "",
        "## Cover",
        "",
        single_cover(home),
        "",
        "## The Brand",
        "",
        "**Amouranth** (Kaitlyn Michelle Siragusa) · age **32** (b. 2 Dec 1993) · rose-gold recruitment energy.",
        "",
        "| | |",
        "|---|---|",
        "| **Look** | Red-auburn hair, cowboy hat, denim jorts, pink-red V-neck — wind in the shader |",
        "| **Energy** | Rose-gold radiance — cowgirl confidence, magazine glamour, engine emblem heat |",
        "| **Motif** | **Horses** on the range — she rides; the wiki rides with her |",
        "| **In engine** | `Amouranth.comp` · AmouranthOS chrome · portrait binding 11 · Start menu starburst |",
        "",
        "She leads every cover she owns. Issue 28 hero. Stylized homage — not an official likeness.",
        "",
        "**Live:** [twitch.tv/amouranth](https://www.twitch.tv/amouranth) · "
        "**Cast truth:** [CAST_PRESENT_DAY.md](md/meta/CAST_PRESENT_DAY.md) · "
        "**Article:** [Issue 28](Article-28-AMOURANTHRTX)",
        "",
        "## With Her",
        "",
        "The brand does not ride alone.",
        "",
        "| Ally | Role |",
        "|------|------|",
        "| **Captain Ellie** (Ellie Fier) | THERMO_PINK night ops — hawk-eye grep at 3 AM, same numbers as professors |",
        "| **Big Grin** | Guest RAM on GPU — the grin when `C:\\>` answers inside Vulkan (Issues 29 & 41) |",
        "| **Birds** | Hawk-eye observability — sky above the bus, dawn CI batches |",
        "| **Horses** | Range ground truth — cowgirl emblem, `./linux.sh` ritual as a ride out |",
        "",
        f"*{META}*",
        "",
        "## Credits",
        "",
        "**Zachary Robert Geurts** MCSE+I — architect, BIG GRIN, Gladstone Michigan. `linux.sh` ritual keeper.",
        "",
        "**Engine:** [AMOURANTHRTX](https://github.com/ZacharyGeurts/AMOURANTHRTX) · "
        "**Covers:** [NextGeneration](https://github.com/ZacharyGeurts/NextGeneration) · "
        "**Rating:** [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md)",
        "",
        "Homage comic covers — not official likenesses. Markdown and [ON_IMAGE_TEXT.md](md/meta/ON_IMAGE_TEXT.md) win over OCR on paint.",
        "",
        "## In Memoriam",
        "",
        "| Dedication | For |",
        "|------------|-----|",
        "| **The Tide Temple** | Every `./linux.sh` banner, every clean thermo run |",
        "| **Big Grin** | Guest RAM — the grin when `C:\\>` answers inside Vulkan |",
        "| **Rosa Parks & the Bus** | Human at the wheel · logic rides shotgun · Never -1 |",
        "| **The Golden Era** | MS-DOS, QBASIC, COMMAND.COM, the 486 that lived to see Vulkan |",
        "| **Captain Ellie** | ELLIE at 3 AM — hawk-eye grep, same numbers as professors |",
        "| **The Numbers** | Landauer · Bennett · entropy in the log, not the pitch deck |",
        "",
        "Full lineage: [Legends](Legends) · [Memoriums](Memoriums)",
        "",
        "## What Ships (one breath)",
        "",
        "`x86.comp` + guest RAM SSBO + RTX-DOS 7.0 + **AmouranthOS** chrome + thermo accountant on every "
        "`Pipeline::dispatch_canvas`. Classic `CANVAS.comp` still swipes from Options.",
        "",
        "```bash",
        "git clone https://github.com/ZacharyGeurts/AMOURANTHRTX",
        "cd AMOURANTHRTX && ./linux.sh run",
        "```",
        "",
        "## 22 Pages · 22 Images",
        "",
        index_table(),
        "",
        "**Her article:** [Issue 28 — AMOURANTHRTX](Article-28-AMOURANTHRTX) · "
        "**Start building:** [01-Getting-Started](01-Getting-Started) · "
        "**Big Grin:** [29](Article-29-Field-Die) · **Friends:** [30](Article-30-Friends)",
        "",
        "Sync: `python3 scripts/gen_wiki_markdown.py` (markdown + page copies — no PIL)",
        "",
        "---",
        "",
        f"**Next:** [Article-28-AMOURANTHRTX](Article-28-AMOURANTHRTX)",
        "",
        FOOTER,
    ])
    write("Home.md", content)


def write_sidebar() -> None:
    home_img = cover_path(by_file("Home.md"))
    lines = [
        "# AMOURANTH — Field Guide",
        "",
        f"![Amouranth — Issue 28]({home_img})",
        "",
        "**Amouranth** · age 32 · rose-gold cowgirl emblem",
        "",
        "**22 pages · 22 images** · [BBFC 15 / PEGI 16](md/meta/CONTENT_RATING.md)",
        "",
        "**[Home](Home)** — her brand · credits · memoriums · page map",
        "",
        "---",
        "",
        index_table(),
        "",
        "---",
        "",
        "[Legends](Legends) · [Memoriums](Memoriums) · [CAST_PRESENT_DAY](md/meta/CAST_PRESENT_DAY.md)",
        "",
        "```bash",
        "git clone https://github.com/ZacharyGeurts/AMOURANTHRTX",
        "cd AMOURANTHRTX && ./linux.sh run",
        "```",
        "",
        FOOTER,
    ]
    write("_Sidebar.md", "\n".join(lines))


def write_articles() -> None:
    articles = {
        "Article-28-AMOURANTHRTX.md": (
            "Issue 28 — Amouranth (32) recruits rose-gold. Horses on the range. One canvas, Field Die default.",
            "AMOURANTHRTX Vulkan field computer. Jim Lee homage · Tide Temple legend.",
        ),
        "Article-29-Field-Die.md": (
            "Big Grin — guest RAM on GPU, `C:\\>` inside Vulkan.",
            "64 MiB die · FieldSocket every dispatch · FieldX86Core · F10 reset.",
        ),
        "Article-30-Friends.md": (
            "Friends — Amouranth rose-gold, Captain Ellie brunette THERMO_PINK. Horses, birds, Big Grin. Bus theology.",
            "Phi · Thermo · Flow · Rosa memoriam · Never -1.",
        ),
    }
    for filename, (appeal, legend) in articles.items():
        page = by_file(filename)
        write(filename, "\n".join([
            f"*Dave Perry · Issue {page.issues} · [Home](Home) · [Legends](Legends)*",
            "",
            f"# {page.title} — Issue {page.issues}",
            "",
            "## Appeal",
            "",
            appeal,
            "",
            "## Cover",
            "",
            single_cover(page),
            "",
            "## The Legend",
            "",
            legend,
            "",
            "## The Interview",
            "",
            "Commands and env tables on the numbered stack pages. Hub: [Home](Home).",
            "",
            "```bash",
            "git clone https://github.com/ZacharyGeurts/AMOURANTHRTX",
            "cd AMOURANTHRTX && ./linux.sh run",
            "```",
            "",
            "---",
            "",
            "**Next:** [Home](Home) · [Legends](Legends)",
            "",
            FOOTER,
        ]))


def write_professional() -> None:
    pro = {
        "GameDevelopers.md": (
            "Fast iteration on consumer RTX — Captain Ellie hotswap ops, one canvas, live telemetry.",
            "Iteration velocity · hybrid RTX performance · observability for balancing.",
            "Daily loop: `./linux.sh single` + headless `MAX_FRAMES` batches.",
            "[Performance](Performance)",
        ),
        "Performance.md": (
            "Captain Ellie hawk-eye grep — measure performance, not vibes.",
            "Sub-micron adaptive on RTX without global frame collapse.",
            "`HEADLESS=1 MAX_FRAMES=300 RTX_PROBES=1` baseline capture.",
            "[Commercial](Commercial)",
        ),
        "Commercial.md": (
            "GPL free · 3% commercial — transparent licensing.",
            "Same features in free tier; commercial changes legal terms for shipping.",
            "GPL v3+ non-commercial · 3% revenue commercial (1% creator · 2% branding).",
            "[WorkingWithGrok](WorkingWithGrok)",
        ),
        "WorkingWithGrok.md": (
            "Grok on the bus — companion, not controller.",
            "Clone · grep · regenerate wiki with `gen_full_wiki.py`.",
            "Point Grok at `Pipeline.hpp`, ELLIE logs; markdown wins over OCR.",
            "[Home](Home)",
        ),
    }
    for filename, (appeal, legend, interview, nxt) in pro.items():
        page = by_file(filename)
        write(filename, "\n".join([
            f"# {page.title} — {page.issues}",
            "",
            "## Appeal",
            "",
            appeal,
            "",
            "## Cover",
            "",
            single_cover(page),
            "",
            "## The Legend",
            "",
            legend,
            "",
            "## The Interview",
            "",
            interview,
            "",
            "---",
            "",
            f"**Next:** {nxt}",
            "",
            FOOTER,
        ]))


def write_legends_memoriums() -> None:
    leg = by_file("Legends.md")
    mem = by_file("Memoriums.md")
    write("Legends.md", "\n".join([
        "# Legends — Every Cover Is a Whole Issue",
        "",
        "## Cover",
        "",
        single_cover(leg),
        "",
        "Issues 28+ are packed magazine covers. Homage — not official likenesses.",
        "",
        "*Archive:* `SG/memes/BigGrin/` · [IMAGE_MANIFEST](md/meta/IMAGE_MANIFEST.md)",
        "",
        "## Main arc (28–30)",
        "",
        "| Issue | Legend | Article |",
        "|-------|--------|---------|",
        "| **28** | Tide Temple | [Article 28](Article-28-AMOURANTHRTX) |",
        "| **29** | Big Grin | [Article 29](Article-29-Field-Die) |",
        "| **30** | Rosa's Bus | [Article 30](Article-30-Friends) |",
        "",
        "Cast energy index: [ENERGY_IMAGES](md/meta/ENERGY_IMAGES.md) (18 panels, one lead each).",
        "",
        "---",
        "",
        "**Next:** [Memoriums](Memoriums) · [Home](Home)",
        "",
        FOOTER,
    ]))
    write("Memoriums.md", "\n".join([
        "# Memoriums & Credits",
        "",
        "## Cover",
        "",
        single_cover(mem),
        "",
        "Full credits hub also on [Home](Home).",
        "",
        "## In Memoriam",
        "",
        "| Dedication | For |",
        "|------------|-----|",
        "| **The Tide Temple** | Every `./linux.sh` banner |",
        "| **Big Grin** | Guest RAM · `C:\\>` inside Vulkan |",
        "| **Rosa Parks & the Bus** | Never -1 |",
        "| **Captain Ellie** | ELLIE at 3 AM |",
        "| **The Numbers** | Landauer · Bennett |",
        "",
        "## Present-Day Cast",
        "",
        "| Cast | Age | Look |",
        "|------|-----|------|",
        "| **Amouranth** | **32** | Red-auburn · rose-gold · horses on the range |",
        "| **Captain Ellie** | not public | **Brunette** · THERMO_PINK ops captain |",
        "| **Big Grin** | — | Guest RAM · `C:\\>` inside Vulkan |",
        "",
        f"*{META}*",
        "",
        "## Individuals & Groups",
        "",
        "Zachary Robert Geurts · Amouranth · Captain Ellie · Grok · Inigo Quilez · Landauer · Bennett · Khronos · id · Nintendo/Sega legends.",
        "",
        "[Engine repo](https://github.com/ZacharyGeurts/AMOURANTHRTX)",
        "",
        "---",
        "",
        "**Next:** [Legends](Legends) · [Home](Home)",
        "",
        FOOTER,
    ]))


def main() -> None:
    sync_page_images()
    for page in stack_pages():
        write(page.filename, render_stack(page))
    write_home()
    write_sidebar()
    write_articles()
    write_professional()
    write_legends_memoriums()
    print(f"\nRegenerated 22-page wiki markdown under {ROOT}")


if __name__ == "__main__":
    main()