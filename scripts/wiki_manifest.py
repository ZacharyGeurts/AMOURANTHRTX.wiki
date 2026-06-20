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


# 22 pages · 22 images — primary cover per IMAGE_MANIFEST (unique sources)
WIKI_22: list[WikiPage] = [
    WikiPage(1, "Home.md", "Home", "Amouranth", "images/heroes/main_hero_amouranthrtx.png", "28 · brand hub"),
    WikiPage(2, "01-Getting-Started.md", "01-Getting-Started", "Getting Started", "images/wiki/start/getting_started/01_amouranth.png", "31–33"),
    WikiPage(3, "12-Glossary.md", "12-Glossary", "Glossary", "images/wiki/start/glossary/03_amouranth.png", "34–36"),
    WikiPage(4, "11-Build-And-Run.md", "11-Build-And-Run", "Build & Run", "images/wiki/start/build_and_run/02_amouranth.png", "64–66"),
    WikiPage(5, "02-Architecture.md", "02-Architecture", "Architecture", "images/wiki/stack/architecture/02_amouranth.png", "37–39"),
    WikiPage(6, "04-Field-Die.md", "04-Field-Die", "Field Die", "images/wiki/stack/field_die/01_amouranth.png", "40–42"),
    WikiPage(7, "05-Data-Bus.md", "05-Data-Bus", "Data Bus", "images/wiki/stack/data_bus/03_amouranth.png", "43–45"),
    WikiPage(8, "06-AmmoOS.md", "06-AmmoOS", "AmmoOS", "images/wiki/stack/ammoos/01_amouranth.png", "46–48"),
    WikiPage(9, "07-Emulators-CHIPS.md", "07-Emulators-CHIPS", "Emulators (CHIPS)", "images/wiki/stack/chips/03_amouranth.png", "49–51"),
    WikiPage(10, "08-Canvas-Shaders.md", "08-Canvas-Shaders", "Canvas Shaders", "images/wiki/stack/canvas_shaders/01_amouranth.png", "52–54"),
    WikiPage(11, "03-Field-Fabric.md", "03-Field-Fabric", "Field Fabric", "images/wiki/physics/field_fabric/02_amouranth.png", "55–57"),
    WikiPage(12, "09-Thermo-Accountant.md", "09-Thermo-Accountant", "Thermo Accountant", "images/wiki/physics/thermo_accountant/02_ellie.png", "58–60"),  # path name legacy; cover is Amouranth brand
    WikiPage(13, "10-Observability.md", "10-Observability", "Observability", "images/wiki/physics/observability/02_amouranth.png", "61–63"),
    WikiPage(14, "Article-28-AMOURANTHRTX.md", "Article-28-AMOURANTHRTX", "AMOURANTHRTX", "images/heroes/main_hero_amouranthrtx.png", "28"),
    WikiPage(15, "Article-29-Field-Die.md", "Article-29-Field-Die", "The Field Die", "images/heroes/main_hero_field_die.png", "29"),
    WikiPage(16, "Article-30-Friends.md", "Article-30-Friends", "AMOURANTH FOREVER", "images/heroes/main_hero_friends.png", "30"),
    WikiPage(17, "Commercial.md", "Commercial", "Commercial Licensing", "images/ads/ad_amouranthrtx_main.png", "73–75"),
    WikiPage(18, "GameDevelopers.md", "GameDevelopers", "Game Developers", "images/wiki/stack/canvas_shaders/02_ellie.png", "67–69"),
    WikiPage(19, "Performance.md", "Performance", "Performance", "images/wiki/physics/observability/01_ellie.png", "70–72"),
    WikiPage(20, "WorkingWithGrok.md", "WorkingWithGrok", "Working with Grok", "images/wiki/start/getting_started/03_ellie.png", "31–33"),
    WikiPage(21, "Legends.md", "Legends", "Legends", "images/heroes/main_hero_amouranthrtx.png", "28–75 index"),
    WikiPage(22, "Memoriums.md", "Memoriums", "Memoriums & Credits", "images/wiki/start/glossary/01_professor.png", "credits"),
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