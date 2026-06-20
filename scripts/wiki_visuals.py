#!/usr/bin/env python3
"""Derive cover chips + taglines from wiki markdown (read pages, then render)."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from wiki_manifest import WIKI_22, WikiPage

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "images" / "cast" / "brand"
BRAND_HOME = BRAND / "amouranth_home.png"

HOSTESS_HOME_TAGLINE = "Hostess 7 got ahold of the brilliance of EVERYTHING RTX"


@dataclass(frozen=True)
class PageVisual:
    num: int
    title: str
    chips: tuple[str, ...]
    tagline: str
    hero_src: Path | None = None  # optional meme/brand master


def _overview_sentences(text: str, max_sentences: int = 2) -> str:
    m = re.search(r"## Overview\n\n(.+?)(?:\n\n## |\n---|\Z)", text, re.S)
    if not m:
        return ""
    block = m.group(1).strip()
    block = re.sub(r"\*\*([^*]+)\*\*", r"\1", block)
    block = re.sub(r"`([^`]+)`", r"\1", block)
    parts = re.split(r"(?<=[.!?])\s+", block)
    return " ".join(p.strip() for p in parts[:max_sentences] if p.strip())


def _clean_chip(raw: str) -> str:
    s = raw.strip()
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s.strip()[:42]


_SKIP_CHIP_HEADERS = frozenset({
    "Subsystem", "Concern", "Layer", "#", "Stage", "Step", "Term", "Binding",
    "Slots", "Bus slot", "Directory", "Command", "Macro family", "Tree",
    "Tier", "Signal", "Order", "Issue", "Dedication", "Region", "Slot region",
})


def _table_chips(text: str, limit: int = 4) -> list[str]:
    chips: list[str] = []
    for line in text.splitlines():
        if not line.startswith("|") or line.startswith("|--") or "---" in line:
            continue
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) < 2:
            continue
        chip = _clean_chip(cols[0])
        if not chip or chip in _SKIP_CHIP_HEADERS or chip.isdigit():
            continue
        if chip not in chips:
            chips.append(chip)
        if len(chips) >= limit:
            break
    return chips


def _code_tokens(text: str, limit: int = 4) -> list[str]:
    found = re.findall(r"`([A-Za-z0-9_./:-]+)`", text)
    out: list[str] = []
    for tok in found:
        if len(tok) < 3 or tok in out:
            continue
        out.append(tok[:36])
        if len(out) >= limit:
            break
    return out


def visual_for(page: WikiPage) -> PageVisual:
    path = ROOT / page.file
    text = path.read_text(encoding="utf-8")
    title = text.split("\n", 1)[0].lstrip("# ").strip()

    if page.num == 1:
        chips = (
            "Vulkan 1.4 field computer",
            "Field Die · x86.comp",
            "./linux.sh run",
            "RTX-DOS 7.0",
        )
        hero = BRAND_HOME if BRAND_HOME.exists() else None
        return PageVisual(1, title, chips, HOSTESS_HOME_TAGLINE, hero)

    chips_list = _table_chips(text) or _code_tokens(text)
    if not chips_list:
        chips_list = [w for w in re.split(r"[\s—–-]+", title) if len(w) > 3][:4]
    chips = tuple(chips_list[:4]) if chips_list else (title[:40],)

    tagline = _overview_sentences(text, 1)
    if len(tagline) > 118:
        tagline = tagline[:115] + "…"

    hero = None
    if "Amouranth" in text[:400] and page.num in (14, 15, 16, 17, 22):
        brand = ROOT / "images" / "cast" / "brand"
        mapping = {
            14: "amouranth_reign.png",
            15: "amouranth_die.png",
            16: "amouranth_friends.png",
            17: "amouranth_commercial.png",
            22: "amouranth_home.png",
        }
        bf = brand / mapping.get(page.num, "amouranth_home.png")
        if bf.exists():
            hero = bf

    return PageVisual(page.num, title, chips, tagline, hero)


def all_visuals() -> dict[int, PageVisual]:
    return {p.num: visual_for(p) for p in WIKI_22}