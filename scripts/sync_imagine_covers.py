#!/usr/bin/env python3
"""Deploy AMOURANTH brand covers — copy only, no PIL."""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "images" / "cast" / "brand"
IMAGES = ROOT / "images"

# Brand masters — edit images/cast/brand/ then rerun gen_full_wiki.py
BRAND_FILES = {
    "home": "amouranth_home.png",
    "reign": "amouranth_reign.png",
    "vulkan": "amouranth_vulkan.png",
    "die": "amouranth_die.png",
    "friends": "amouranth_friends.png",
    "commercial": "amouranth_commercial.png",
}

HEROES: dict[str, str] = {
    "heroes/main_hero_amouranthrtx.png": "home",
    "heroes/main_hero_field_die.png": "die",
    "heroes/main_hero_friends.png": "friends",
}

ADS: dict[str, str] = {
    "ads/ad_amouranthrtx_main.png": "commercial",
}

# Every wiki panel — Amouranth brand only (old Ellie/archetype art discarded)
WIKI_BY_PATH: dict[str, str] = {
    # start
    "wiki/start/getting_started/01_amouranth.png": "home",
    "wiki/start/getting_started/02_newbie.png": "reign",
    "wiki/start/getting_started/03_ellie.png": "reign",
    "wiki/start/glossary/01_professor.png": "reign",
    "wiki/start/glossary/02_ellie.png": "reign",
    "wiki/start/glossary/03_amouranth.png": "home",
    "wiki/start/build_and_run/01_temple.png": "home",
    "wiki/start/build_and_run/02_amouranth.png": "home",
    "wiki/start/build_and_run/03_professor.png": "reign",
    # stack
    "wiki/stack/architecture/01_professors.png": "vulkan",
    "wiki/stack/architecture/02_amouranth.png": "vulkan",
    "wiki/stack/architecture/03_nerd.png": "vulkan",
    "wiki/stack/field_die/01_amouranth.png": "die",
    "wiki/stack/field_die/02_biggrin.png": "die",
    "wiki/stack/field_die/03_professor.png": "die",
    "wiki/stack/data_bus/01_ellie.png": "vulkan",
    "wiki/stack/data_bus/02_techs.png": "vulkan",
    "wiki/stack/data_bus/03_amouranth.png": "vulkan",
    "wiki/stack/ammoos/01_amouranth.png": "reign",
    "wiki/stack/ammoos/02_ellie.png": "reign",
    "wiki/stack/ammoos/03_dosfan.png": "reign",
    "wiki/stack/chips/01_gamers.png": "vulkan",
    "wiki/stack/chips/02_professor.png": "vulkan",
    "wiki/stack/chips/03_amouranth.png": "vulkan",
    "wiki/stack/canvas_shaders/01_amouranth.png": "vulkan",
    "wiki/stack/canvas_shaders/02_ellie.png": "vulkan",
    "wiki/stack/canvas_shaders/03_split.png": "vulkan",
    # physics
    "wiki/physics/field_fabric/01_physicists.png": "vulkan",
    "wiki/physics/field_fabric/02_amouranth.png": "vulkan",
    "wiki/physics/field_fabric/03_professor.png": "vulkan",
    "wiki/physics/thermo_accountant/01_professor.png": "vulkan",
    "wiki/physics/thermo_accountant/02_ellie.png": "vulkan",
    "wiki/physics/thermo_accountant/03_ops.png": "vulkan",
    "wiki/physics/observability/01_ellie.png": "vulkan",
    "wiki/physics/observability/02_amouranth.png": "vulkan",
    "wiki/physics/observability/03_ci.png": "vulkan",
}


def _copy_brand(brand_key: str, rel_dst: str) -> None:
    src = BRAND / BRAND_FILES[brand_key]
    dst = IMAGES / rel_dst
    if not src.exists():
        raise FileNotFoundError(src)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"deployed {rel_dst} ← brand/{BRAND_FILES[brand_key]}")


def main() -> None:
    count = 0
    for rel_dst, key in HEROES.items():
        _copy_brand(key, rel_dst)
        count += 1
    for rel_dst, key in ADS.items():
        _copy_brand(key, rel_dst)
        count += 1
    for rel_dst, key in WIKI_BY_PATH.items():
        _copy_brand(key, rel_dst)
        count += 1
    print(f"\nDeployed {count} AMOURANTH brand covers (no Ellie/archetype art).")


if __name__ == "__main__":
    main()