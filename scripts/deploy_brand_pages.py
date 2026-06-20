#!/usr/bin/env python3
"""Deploy images/cast/brand/ masters → comics/ + pages/ (copy only, no PIL)."""
from __future__ import annotations

import shutil
from pathlib import Path

from wiki_manifest import WIKI_22, comic_source, cover_path

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "images" / "cast" / "brand"

BRAND_FILES = {
    "home": "amouranth_home.png",
    "reign": "amouranth_reign.png",
    "vulkan": "amouranth_vulkan.png",
    "die": "amouranth_die.png",
    "friends": "amouranth_friends.png",
    "commercial": "amouranth_commercial.png",
}

# 22 wiki pages → brand master (from sync_imagine_covers.py topic map)
PAGE_BRAND: dict[str, str] = {
    "Home.md": "home",
    "01-Getting-Started.md": "home",
    "12-Glossary.md": "reign",
    "11-Build-And-Run.md": "home",
    "02-Architecture.md": "vulkan",
    "04-Field-Die.md": "die",
    "05-Data-Bus.md": "vulkan",
    "06-AmmoOS.md": "reign",
    "07-Emulators-CHIPS.md": "vulkan",
    "08-Canvas-Shaders.md": "vulkan",
    "03-Field-Fabric.md": "vulkan",
    "09-Thermo-Accountant.md": "vulkan",
    "10-Observability.md": "vulkan",
    "Article-28-AMOURANTHRTX.md": "home",
    "Article-29-Field-Die.md": "die",
    "Article-30-Friends.md": "friends",
    "Commercial.md": "commercial",
    "GameDevelopers.md": "vulkan",
    "Performance.md": "vulkan",
    "WorkingWithGrok.md": "reign",
    "Legends.md": "friends",
    "Memoriums.md": "home",
}


def _copy(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"  {dst.relative_to(ROOT)} ← {src.name}")


def main() -> None:
    count = 0
    for page in WIKI_22:
        key = PAGE_BRAND[page.file]
        src = BRAND / BRAND_FILES[key]
        if not src.exists():
            raise FileNotFoundError(src)
        comic_dst = ROOT / comic_source(page.num, page.file)
        page_dst = ROOT / cover_path(page)
        _copy(src, comic_dst)
        _copy(src, page_dst)
        count += 2
    print(f"\nDeployed {count} AMOURANTH brand covers ({len(WIKI_22)} pages × comics + pages).")


if __name__ == "__main__":
    main()