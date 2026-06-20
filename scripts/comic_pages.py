#!/usr/bin/env python3
"""22 unique science comic covers — one per wiki page."""
from __future__ import annotations

from wiki_manifest import WIKI_22, slug

ROOT_PROMPT = (
    "Vertical comic book page, full bleed single panel. Hot rose-gold cowgirl woman, "
    "red-auburn hair, cowboy hat, pink top, denim, glamorous confident smile. "
    "Next Generation 1997 comic style, BBFC 15 magazine energy. "
    "Two or three clean speech bubbles with SHORT legible English text. "
    "Background illustrates the science visually. Horses or birds subtle in scene. "
    "Stylized homage illustration, not photorealistic. "
)

# num -> (filename slug suffix, science scene + bubble text hints)
COMIC_SCENES: dict[int, str] = {
    1: "AMOURANTH field guide hub. Vulkan RTX temple, rose-gold aura. Bubbles: 'AMOURANTH FOREVER' '22 pages one canvas' 'grep the engine'",
    2: "Clone repo and run linux.sh ritual. Terminal splash aos_load. Bubbles: 'git clone' './linux.sh run' 'splash proves pipeline'",
    3: "Glossary dictionary of Field Die and data_bus terms. Bubbles: 'Field Die = GPU RAM' 'data_bus has 64 slots' 'markdown wins OCR'",
    4: "Tide Temple CMake build ocean banners. Bubbles: './linux.sh' 'C++23 Vulkan' 'binary ships honest'",
    5: "Pipeline architecture layers dispatch_canvas stack. Bubbles: 'small host fat GPU' 'pack bus first' 'rtx() one throne'",
    6: "Field Die SSBO guest RAM 64 MiB console C prompt inside Vulkan. Bubbles: 'Guest RAM on GPU' 'C:\\> or bust' 'Big Grin answers'",
    7: "Rosa bus data_bus 64 telemetry slots packToDataBus. Bubbles: '64 slots one spine' 'humans steer' 'slot 42 desktop flag'",
    8: "AmouranthOS Start menu taskbar chrome over VGA. Bubbles: 'Start menu true' 'chrome on guest RAM' 'sync textures first'",
    9: "NES SNES cartridge insert into CHIPS emulator guest RAM. Bubbles: 'insert cart tick play' '75 headers no DLL' 'framebuffer truth'",
    10: "One CANVAS.comp shader file rules whole world hotswap. Bubbles: 'one file whole world' 'aos_load then x86' 'pipeline cache lives'",
    11: "Phi Thermo Flow fabric trio GPU images spiral fields. Bubbles: 'three images one weave' 'CFL guard sober' 'mouse injects heat'",
    12: "Thermo accountant entropy receipt every dispatch binding 2. Bubbles: 'entropy this frame' 'Landauer receipt' 'F4 honest cost'",
    13: "Observability grep STATUS VRAM hawk in sky dawn CI. Bubbles: 'grep STATUS' 'hawk-eye logs' 'HEADLESS=1 clean exit'",
    14: "Issue 28 AMOURANTHRTX recruitment Tide Temple one canvas. Bubbles: 'one canvas Field Die' 'rose-gold recruits' 'thermo every dispatch'",
    15: "Issue 29 Big Grin guest RAM xenomorph tamper abort. Bubbles: 'GRIN WHEN IT BOOTS' '64 MiB die' 'FieldSocket every frame'",
    16: "Issue 30 Friends bus Phi Thermo Flow Never -1. Bubbles: 'FRIENDS SHIP' 'bus has 64 slots' 'numbers stay honest'",
    17: "GPL commercial licensing 3 percent transparent. Bubbles: 'GPL free tier' '3% commercial' 'same engine honest'",
    18: "Game dev iteration loop linux.sh single headless batches. Bubbles: 'iterate fast' 'one canvas RTX' 'ship daily loop'",
    19: "Performance RTX GPU ms VRAM adaptive sub-micron. Bubbles: 'measure not vibes' 'GPU ms honest' 'RTX_PROBES=1'",
    20: "Grok AI companion on the bus not controller. Bubbles: 'Grok reads logs' 'clone and grep' 'markdown wins'",
    21: "Legends index every cover is whole issue magazine archive. Bubbles: 'every cover whole issue' 'Issues 28 to 75' 'homage not likeness'",
    22: "Memoriums credits Tide Temple Big Grin Rosa Landauer. Bubbles: 'in memoriam' 'Never -1' 'entropy in the log'",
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