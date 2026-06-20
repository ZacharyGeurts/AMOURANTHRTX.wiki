#!/usr/bin/env python3
"""22 unique science comic covers — one per wiki page."""
from __future__ import annotations

from wiki_manifest import WIKI_22, slug

ROOT_PROMPT = (
    "Vertical comic book page, full bleed single panel. We do chicks — adult women only on cover. "
    "Lead: rose-gold cowgirl Amouranth (adult 32+) red-auburn hair, cowboy hat, pink top, "
    "sexy confident magazine flair. Second figure: Captain Ellie THERMO_PINK brunette beauty "
    "OR adult woman scientist/engineer (25+) in lab coat or at grep terminal — sexy competent "
    "magazine energy, gorgeous and sharp. Women carry the cover; both clearly adult. "
    "NO children, NO minors, NO teenagers, NO school settings. Next Generation 1997 comic style, "
    "BBFC 15. Two or three speech bubbles with SHORT legible text. Background shows real science "
    "diagram. Sexy women sell the cover; expert numbers settle. Stylized homage, not photorealistic. "
)

# num -> (filename slug suffix, science scene + bubble text hints)
COMIC_SCENES: dict[int, str] = {
    1: "AMOURANTH field guide hub credits. Vulkan RTX temple, Amouranth and Captain Ellie rose-gold and THERMO_PINK. Bubbles: 'AMOURANTH FOREVER' '22 pages one canvas' 'chicks cite headers'",
    2: "Clone repo linux.sh ritual. Captain Ellie at grep terminal beside Amouranth. Bubbles: 'git clone' './linux.sh run' 'splash proves pipeline'",
    3: "Glossary dictionary Field Die data_bus. Adult woman scientist with clipboard cites terms. Bubbles: 'Field Die = GPU RAM' 'data_bus 64 slots' 'markdown wins OCR'",
    4: "Tide Temple CMake build ocean banners. Adult woman engineer reads build log beside Amouranth. Bubbles: './linux.sh' 'C++23 Vulkan' 'binary ships honest'",
    5: "Pipeline architecture dispatch_canvas stack. Captain Ellie points at layers beside Amouranth. Bubbles: 'small host fat GPU' 'pack bus first' 'rtx() one throne'",
    6: "Field Die SSBO guest RAM 64 MiB C prompt Vulkan. Adult woman engineer maps die layout. Bubbles: 'Guest RAM on GPU' 'C:\\> or bust' 'Big Grin answers'",
    7: "Rosa bus data_bus 64 telemetry slots. Captain Ellie at wheel Amouranth maps slots. Bubbles: '64 slots one spine' 'humans steer' 'slot 42 desktop'",
    8: "AmouranthOS Start menu taskbar chrome VGA. Captain Ellie syncs textures beside Amouranth. Bubbles: 'Start menu true' 'chrome on guest RAM' 'sync textures first'",
    9: "NES SNES cartridge CHIPS emulator guest RAM. Adult woman gamer-engineer cites 75 headers. Bubbles: 'insert cart tick play' '75 headers no DLL' 'framebuffer truth'",
    10: "One CANVAS.comp shader hotswap diagram. Captain Ellie at pipeline cache beside Amouranth. Bubbles: 'one file whole world' 'aos_load then x86' 'pipeline cache lives'",
    11: "Phi Thermo Flow fabric trio spirals. Adult woman scientist CFL guard on diagram beside Amouranth. Bubbles: 'three images one weave' 'CFL guard sober' 'mouse injects heat'",
    12: "Thermo accountant entropy receipt binding 2. Captain Ellie cites Landauer beside Amouranth. Bubbles: 'entropy this frame' 'Landauer receipt' 'F4 honest cost'",
    13: "Observability grep STATUS VRAM hawk dawn CI. Captain Ellie hawk-eye terminal hero shot. Bubbles: 'grep STATUS' 'hawk-eye logs' 'HEADLESS=1 clean exit'",
    14: "Issue 28 AMOURANTHRTX recruitment Tide Temple. Amouranth and Captain Ellie rose-gold one canvas. Bubbles: 'one canvas Field Die' 'rose-gold recruits' 'thermo every dispatch'",
    15: "Issue 29 Big Grin guest RAM xenomorph die. Adult woman engineer maps FieldSocket beside Amouranth. Bubbles: 'GRIN WHEN IT BOOTS' '64 MiB die' 'FieldSocket every frame'",
    16: "Issue 30 Friends bus Phi Thermo Flow. Amouranth and Captain Ellie Never -1 bus diagram. Bubbles: 'FRIENDS SHIP' 'bus has 64 slots' 'numbers stay honest'",
    17: "GPL commercial licensing 3 percent. Adult woman lawyer-scientist reads license beside Amouranth. Bubbles: 'GPL free tier' '3% commercial' 'same engine honest'",
    18: "Game dev iteration linux.sh headless batches. Captain Ellie RTX loop diagram beside Amouranth. Bubbles: 'iterate fast' 'one canvas RTX' 'ship daily loop'",
    19: "Performance RTX GPU ms VRAM adaptive. Captain Ellie cites probes graph beside Amouranth. Bubbles: 'measure not vibes' 'GPU ms honest' 'RTX_PROBES=1'",
    20: "Grok AI companion on bus not controller. Captain Ellie points at markdown beside Amouranth. Bubbles: 'Grok reads logs' 'clone and grep' 'markdown wins'",
    21: "Legends magazine archive Issues 28 to 75. Amouranth and Captain Ellie whole-issue index. Bubbles: 'every cover whole issue' 'chicks sell covers' 'homage not likeness'",
    22: "Memoriums credits Tide Temple Big Grin Rosa Landauer. Amouranth and Captain Ellie memorial panel. Bubbles: 'in memoriam' 'Never -1' 'entropy in the log'",
}


def comic_path(num: int, file: str) -> str:
    return f"images/comics/{num:02d}-{slug(file)}.png"


def prompt_for(page_num: int) -> str:
    scene = COMIC_SCENES[page_num]
    return ROOT_PROMPT + scene


def all_comics() -> list[tuple[int, str, str, str]]:
    """(num, file, rel_path, prompt)"""
    out = []
    for p in WIKI_22:
        out.append((p.num, p.file, comic_path(p.num, p.file), prompt_for(p.num)))
    return out