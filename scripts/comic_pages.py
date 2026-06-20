#!/usr/bin/env python3
"""22 Imagine cover prompts — wiki-accurate labels, Big Grin / Amouranth ranch brand style."""
from __future__ import annotations

from cast_cards import card_for
from wiki_manifest import WIKI_22, slug
from wiki_visuals import all_visuals

# mememe = memes repo energy: Big Grin Issue covers, Amouranth ranch brand, gorgeous magazine art
ROOT_PROMPT = (
    "Vertical full-bleed poster 9:16, gorgeous stylized magazine cover (NOT photorealistic). "
    "Adult woman 25+ stylized homage presenter — NOT a photographic celebrity portrait. "
    "Polished Big Grin / Next Gen '97 magazine quality — rose-gold FCC broadcast energy. "
    "Rose-gold opal palette, thermo-pink accents, cinematic sunset or studio lighting. "
    "Few LEGIBLE short technical labels only — no paragraph text walls. "
    "BBFC 15 adult homage only, no minors. "
)


def scene_prompt(page_num: int) -> str:
    c = card_for(page_num)
    v = all_visuals()[page_num]
    chips = c.whiteboard
    footer = c.pointer_line if page_num != 1 else v.tagline
    if page_num == 1:
        return (
            "Amouranth ranch brand cover Issue 28 FIELD GUIDE: red-auburn hair cowgirl in hat, "
            "denim jorts, red western shirt, heart buckle, desert sunset with horses on the range, "
            "pink rose-gold circuit glow and RTX energy — AMOURANTH RANCH ARCHIVES style from "
            "images/cast/brand/amouranth_home.png. Holographic chip strip: "
            f"{chips}. Bottom caption: {footer}. "
            "Title AMOURANTHRTX Field Guide Home — FCC presenter, NOT tarot."
        )
    return (
        f"Presenter card: {c.lady} ({c.engine_role}) in {c.outfit}. "
        f"Whiteboard or holographic banner shows accurate wiki labels: {chips}. "
        f"Small footer caption: {footer[:100]}. "
        f"Wooden pointing stick presenter pose. Page {page_num} AMOURANTHRTX field guide."
    )


def comic_path(num: int, file: str) -> str:
    return f"images/comics/{num:02d}-{slug(file)}.png"


def prompt_for(page_num: int) -> str:
    return ROOT_PROMPT + scene_prompt(page_num)


def all_comics() -> list[tuple[int, str, str, str]]:
    return [
        (p.num, p.file, comic_path(p.num, p.file), prompt_for(p.num))
        for p in WIKI_22
    ]