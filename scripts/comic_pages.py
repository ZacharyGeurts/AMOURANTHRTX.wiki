#!/usr/bin/env python3
"""22 Amouranth brand covers — prompts match Amouranth.comp + images/cast/brand/."""
from __future__ import annotations

from wiki_manifest import WIKI_22, slug

# Palette from Navigator/shaders/compute/Amouranth.comp
ROOT_PROMPT = (
    "Vertical full-bleed AMOURANTH brand cover poster. Adult woman 32+ ONLY — stylized homage, "
    "not photorealistic. Red-auburn wavy hair (HAIR_COLOR red), fair skin, green/hazel eyes. "
    "Felt+leather cowboy hat (brown). Vivid red-pink V-neck shirt SHIRT_COLOR rgb(235,46,71), "
    "denim jorts DENIM rgb(46,71,122), rose-gold metallic AMOURANTH logo, pink sparkle aura, "
    "horses on desert ranch or cyber-western Vulkan RTX background. Sexy confident cowgirl pin-up "
    "magazine energy — adult only. NO children, NO minors, NO male nerd programmer comics. "
    "Two or three speech bubbles with SHORT legible engineering text. Next Generation 1997 meets "
    "brand poster gloss. BBFC 15. "
)

COMIC_SCENES: dict[int, str] = {
    1: "Issue 28 FIELD GUIDE hub. amouranth_home style: desert sunset, horses running, eagle, AMOURANTH ranch archives badge. Bubbles: 'AMOURANTH FOREVER' '22 pages one canvas' 'grep the engine'",
    2: "Getting Started clone linux.sh. amouranth_home ranch rose-gold, terminal aos_load glow. Bubbles: 'git clone' './linux.sh run' 'splash proves pipeline'",
    3: "Glossary terms. amouranth_reign LASSO LUXE pink banner, rope border. Bubbles: 'Field Die = GPU RAM' 'data_bus 64 slots' 'markdown wins OCR'",
    4: "Build and Run Tide Temple. amouranth_home desert cmake banners. Bubbles: './linux.sh' 'C++23 Vulkan' 'binary ships honest'",
    5: "Architecture dispatch_canvas. amouranth_vulkan VULKAN RTX ENGINE cyber-western motherboard holograms. Bubbles: 'small host fat GPU' 'pack bus first' 'rtx() one throne'",
    6: "Field Die guest RAM. amouranth_die BIG GRIN horror-comic CRT C:\\>AMOURANTH_FIELD_DIE.EXE green terminal. Bubbles: 'Guest RAM on GPU' 'C:\\> or bust' 'Big Grin answers'",
    7: "Data bus Rosa 64 slots. amouranth_vulkan telemetry spine hologram. Bubbles: '64 slots one spine' 'humans steer' 'slot 42 desktop'",
    8: "AmmoOS Start menu chrome. amouranth_reign pink lasso luxe desktop chrome over VGA. Bubbles: 'Start menu true' 'chrome on guest RAM' 'sync textures first'",
    9: "CHIPS emulator cartridges. amouranth_vulkan cyber-western cart insert guest RAM. Bubbles: 'insert cart tick play' '75 headers no DLL' 'framebuffer truth'",
    10: "CANVAS.comp hotswap. amouranth_vulkan shader pipeline cache glow. Bubbles: 'one file whole world' 'aos_load then x86' 'pipeline cache lives'",
    11: "Phi Thermo Flow fabric trio. amouranth_vulkan spiral field diagrams pink RTX. Bubbles: 'three images one weave' 'CFL guard sober' 'mouse injects heat'",
    12: "Thermo accountant Landauer. amouranth_vulkan entropy receipt binding 2. Bubbles: 'entropy this frame' 'Landauer receipt' 'F4 honest cost'",
    13: "Observability grep STATUS hawk CI. amouranth_vulkan dawn sky hawk-eye terminal. Bubbles: 'grep STATUS' 'hawk-eye logs' 'HEADLESS=1 clean exit'",
    14: "Issue 28 recruitment. amouranth_home Issue 28 badge rose-gold recruits. Bubbles: 'one canvas Field Die' 'rose-gold recruits' 'thermo every dispatch'",
    15: "Issue 29 Big Grin die. amouranth_die FIELD DIE BIG GRIN brand cover vol 1. Bubbles: 'GRIN WHEN IT BOOTS' '64 MiB die' 'FieldSocket every frame'",
    16: "Issue 30 Friends bus. amouranth_friends FRIENDS SHIP rose-gold Phi Thermo Flow. Bubbles: 'FRIENDS SHIP' 'bus has 64 slots' 'numbers stay honest'",
    17: "Commercial GPL 3 percent. amouranth_commercial licensing transparent poster. Bubbles: 'GPL free tier' '3% commercial' 'same engine honest'",
    18: "Game dev iteration loop. amouranth_vulkan RTX daily ship loop. Bubbles: 'iterate fast' 'one canvas RTX' 'ship daily loop'",
    19: "Performance GPU ms VRAM. amouranth_vulkan probes graph honest metrics. Bubbles: 'measure not vibes' 'GPU ms honest' 'RTX_PROBES=1'",
    20: "Working with Grok bus. amouranth_reign markdown grep companion. Bubbles: 'Grok reads logs' 'clone and grep' 'markdown wins'",
    21: "Legends archive Issues 28-75. amouranth_friends whole-issue magazine wall. Bubbles: 'every cover whole issue' 'AMOURANTH brand' 'homage not likeness'",
    22: "Memoriums credits. amouranth_home memorial ranch Tide Temple Big Grin Rosa. Bubbles: 'in memoriam' 'Never -1' 'entropy in the log'",
}


def comic_path(num: int, file: str) -> str:
    return f"images/comics/{num:02d}-{slug(file)}.png"


def prompt_for(page_num: int) -> str:
    return ROOT_PROMPT + COMIC_SCENES[page_num]


def all_comics() -> list[tuple[int, str, str, str]]:
    out = []
    for p in WIKI_22:
        out.append((p.num, p.file, comic_path(p.num, p.file), prompt_for(p.num)))
    return out