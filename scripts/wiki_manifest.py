#!/usr/bin/env python3
"""Canonical 22 wiki pages → one cover image each."""
from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES_DIR = ROOT / "images" / "pages"


@dataclass(frozen=True)
class WikiPage:
    num: int
    file: str
    link: str
    title: str
    source_image: str
    issues: str = ""


def slug(file: str) -> str:
    return "home" if file == "Home.md" else file.replace(".md", "").lower()


def cover_path(page: WikiPage) -> str:
    return f"images/pages/{page.num:02d}-{slug(page.file)}.png"


def by_file(filename: str) -> WikiPage:
    for p in WIKI_22:
        if p.file == filename:
            return p
    raise KeyError(filename)


def comic_source(num: int, file: str) -> str:
    return f"images/comics/{num:02d}-{slug(file)}.png"


# 22 pages · 22 unique science comics (images/comics/ → synced to images/pages/)
WIKI_22: list[WikiPage] = [
    WikiPage(1, "Home.md", "Home", "Amouranth", comic_source(1, "Home.md"), "28 · brand hub"),
    WikiPage(2, "01-Getting-Started.md", "01-Getting-Started", "Getting Started", comic_source(2, "01-Getting-Started.md"), "31–33"),
    WikiPage(3, "12-Glossary.md", "12-Glossary", "Glossary", comic_source(3, "12-Glossary.md"), "34–36"),
    WikiPage(4, "11-Build-And-Run.md", "11-Build-And-Run", "Build & Run", comic_source(4, "11-Build-And-Run.md"), "64–66"),
    WikiPage(5, "02-Architecture.md", "02-Architecture", "Architecture", comic_source(5, "02-Architecture.md"), "37–39"),
    WikiPage(6, "04-Field-Die.md", "04-Field-Die", "Field Die", comic_source(6, "04-Field-Die.md"), "40–42"),
    WikiPage(7, "05-Data-Bus.md", "05-Data-Bus", "Data Bus", comic_source(7, "05-Data-Bus.md"), "43–45"),
    WikiPage(8, "06-AmmoOS.md", "06-AmmoOS", "AmmoOS", comic_source(8, "06-AmmoOS.md"), "46–48"),
    WikiPage(9, "07-Emulators-CHIPS.md", "07-Emulators-CHIPS", "Emulators (CHIPS)", comic_source(9, "07-Emulators-CHIPS.md"), "49–51"),
    WikiPage(10, "08-Canvas-Shaders.md", "08-Canvas-Shaders", "Canvas Shaders", comic_source(10, "08-Canvas-Shaders.md"), "52–54"),
    WikiPage(11, "03-Field-Fabric.md", "03-Field-Fabric", "Field Fabric", comic_source(11, "03-Field-Fabric.md"), "55–57"),
    WikiPage(12, "09-Thermo-Accountant.md", "09-Thermo-Accountant", "Thermo Accountant", comic_source(12, "09-Thermo-Accountant.md"), "58–60"),
    WikiPage(13, "10-Observability.md", "10-Observability", "Observability", comic_source(13, "10-Observability.md"), "61–63"),
    WikiPage(14, "Article-28-AMOURANTHRTX.md", "Article-28-AMOURANTHRTX", "AMOURANTHRTX", comic_source(14, "Article-28-AMOURANTHRTX.md"), "28"),
    WikiPage(15, "Article-29-Field-Die.md", "Article-29-Field-Die", "The Field Die", comic_source(15, "Article-29-Field-Die.md"), "29"),
    WikiPage(16, "Article-30-Friends.md", "Article-30-Friends", "AMOURANTH FOREVER", comic_source(16, "Article-30-Friends.md"), "30"),
    WikiPage(17, "Commercial.md", "Commercial", "Commercial Licensing", comic_source(17, "Commercial.md"), "73–75"),
    WikiPage(18, "GameDevelopers.md", "GameDevelopers", "Game Developers", comic_source(18, "GameDevelopers.md"), "67–69"),
    WikiPage(19, "Performance.md", "Performance", "Performance", comic_source(19, "Performance.md"), "70–72"),
    WikiPage(20, "WorkingWithGrok.md", "WorkingWithGrok", "Working with Grok", comic_source(20, "WorkingWithGrok.md"), "31–33"),
    WikiPage(21, "Legends.md", "Legends", "Legends", comic_source(21, "Legends.md"), "28–75 index"),
    WikiPage(22, "Memoriums.md", "Memoriums", "Memoriums & Credits", comic_source(22, "Memoriums.md"), "credits"),
]


def sync_page_images() -> None:
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    for page in WIKI_22:
        src = ROOT / page.source_image
        dst = ROOT / cover_path(page)
        if not src.exists():
            print(f"skip missing {src}")
            continue
        shutil.copy2(src, dst)
        print(f"synced {cover_path(page)} ← {page.source_image}")