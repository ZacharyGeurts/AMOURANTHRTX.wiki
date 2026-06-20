#!/usr/bin/env python3
"""22 wiki covers — SDF-perfect stylized homage (not photorealism)."""
from __future__ import annotations

from cast_cards import card_for
from wiki_manifest import WIKI_22, slug

ROOT_PROMPT = (
    "Ultra-clean signed-distance-field raymarch render aesthetic: mathematically perfect smooth "
    "organic forms, idealized stylized homage figure (NOT photorealistic, NOT photographic). "
    "Porcelain SDF skin, crisp silhouette, opal rose-gold gemstone palette (#E8B4B8 #F5D0C5 #B76E79), "
    "magenta thermo-pink accents, holographic rim light, subtle field-grid void background. "
    "Magazine cover composition 16:9 landscape, cinematic depth, embossed gemstone typography only "
    "for title — NO cluttered whiteboard paragraphs, NO illegible text blocks. "
    "Adult stylized homage 25+, BBFC 15, no minors. Looks like Amouranth.comp SDF cowgirl canvas quality. "
)


def scene_prompt(page_num: int) -> str:
    c = card_for(page_num)
    return (
        f"Subject: {c.lady} as SDF-perfect idealized homage in {c.outfit}. "
        f"Floating holographic diagram nodes (minimal labels) illustrate: {c.whiteboard}. "
        f"Mood line (tiny caption chip only): {c.pointer_line} "
        f"Footer chip: AMOURANTHRTX field guide page {page_num}."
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