#!/usr/bin/env python3
"""22 presenter cards — whiteboard ladies, cast_cards.py + Three Stooges vibe."""
from __future__ import annotations

from cast_cards import card_for
from wiki_manifest import WIKI_22, slug

ROOT_PROMPT = (
    "Vertical full-bleed poster, 1950s Three Stooges educational film presenter style. "
    "Cute adult woman 25+ stylized homage presenter — NOT photorealistic celebrity portrait. "
    "She wears sexy themed outfit: FCC pink blazer, military jumpsuit, or medical lab coat. "
    "Holds wooden pointing stick at large whiteboard covered with engineering diagrams and "
    "short legible labels. Pin-up cute smile, presenter pose like classic stooge narrator lady. "
    "Bright studio lighting, retro educational comedy tone. Adult only, BBFC 15, no minors. "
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