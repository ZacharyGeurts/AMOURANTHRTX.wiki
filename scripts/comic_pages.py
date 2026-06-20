#!/usr/bin/env python3
"""22 presenter cards — whiteboard ladies, cast_cards.py + Three Stooges vibe."""
from __future__ import annotations

from cast_cards import card_for
from wiki_manifest import WIKI_22, slug

ROOT_PROMPT = (
    "Vertical full-bleed poster 9:16, 1950s educational film presenter style with Three Stooges comedy energy. "
    "Adult woman 25+ stylized homage presenter — NOT photorealistic celebrity portrait. "
    "Professional themed outfit: FCC rose-gold blazer, military jumpsuit, or medical lab coat. "
    "Points with wooden stick at large whiteboard with CLEAR LEGIBLE engineering text labels "
    "(monospace font style, short technical phrases). Confident presenter smile. "
    "Bright studio lighting, retro broadcast tone. Adult only, BBFC 15, no minors, no children. "
    "Whiteboard must show the exact technical phrases given — especially ./linux.sh run. "
)


def scene_prompt(page_num: int) -> str:
    c = card_for(page_num)
    return (
        f"Presenter card: {c.lady} ({c.engine_role}). Outfit: {c.outfit}. "
        f"Whiteboard shows: {c.whiteboard}. "
        f"Speech bubble cute line: {c.pointer_line} "
        f"Title banner AMOURANTHRTX field guide page {page_num}."
    )


def comic_path(num: int, file: str) -> str:
    return f"images/comics/{num:02d}-{slug(file)}.png"


def prompt_for(page_num: int) -> str:
    return ROOT_PROMPT + scene_prompt(page_num)


def all_comics() -> list[tuple[int, str, str, str]]:
    out = []
    for p in WIKI_22:
        out.append((p.num, p.file, comic_path(p.num, p.file), prompt_for(p.num)))
    return out