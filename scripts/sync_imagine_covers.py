#!/usr/bin/env python3
"""Deploy Grok Imagine art to wiki paths — copy only, no PIL grid compositor."""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAST = ROOT / "images" / "cast"
ARCH = CAST / "archetypes"
HERO_SRC = CAST / "heroes"
IMAGES = ROOT / "images"

HEROES: dict[str, str] = {
    "heroes/main_hero_amouranthrtx.png": "hero_issue_28.png",
    "heroes/main_hero_field_die.png": "hero_issue_29_biggrin.png",
    "heroes/main_hero_friends.png": "hero_issue_30.png",
}

CAST_BY_PATH: dict[str, str] = {
    "wiki/start/getting_started/01_amouranth.png": "ammo_cast_energy.png",
    "wiki/start/getting_started/03_ellie.png": "ellie_cast_energy.png",
    "wiki/start/glossary/02_ellie.png": "ellie_cast_energy.png",
    "wiki/start/glossary/03_amouranth.png": "ammo_cast_energy.png",
    "wiki/start/build_and_run/02_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/architecture/02_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/field_die/01_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/data_bus/01_ellie.png": "ellie_cast_energy.png",
    "wiki/stack/data_bus/03_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/ammoos/01_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/ammoos/02_ellie.png": "ellie_cast_energy.png",
    "wiki/stack/chips/03_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/canvas_shaders/01_amouranth.png": "ammo_cast_energy.png",
    "wiki/stack/canvas_shaders/02_ellie.png": "ellie_cast_energy.png",
    "wiki/physics/field_fabric/02_amouranth.png": "ammo_cast_energy.png",
    "wiki/physics/thermo_accountant/02_ellie.png": "ellie_cast_energy.png",
    "wiki/physics/observability/01_ellie.png": "ellie_cast_energy.png",
    "wiki/physics/observability/02_amouranth.png": "ammo_cast_energy.png",
}

ARCHETYPE_BY_PATH: dict[str, str] = {
    "wiki/start/getting_started/02_newbie.png": "newbie.png",
    "wiki/start/glossary/01_professor.png": "professor.png",
    "wiki/start/build_and_run/01_temple.png": "temple.png",
    "wiki/start/build_and_run/03_professor.png": "professor.png",
    "wiki/stack/architecture/01_professors.png": "professor.png",
    "wiki/stack/architecture/03_nerd.png": "nerd.png",
    "wiki/stack/field_die/02_biggrin.png": "biggrin.png",
    "wiki/stack/field_die/03_professor.png": "professor.png",
    "wiki/stack/data_bus/02_techs.png": "techs.png",
    "wiki/stack/ammoos/03_dosfan.png": "dos.png",
    "wiki/stack/chips/01_gamers.png": "gamers.png",
    "wiki/stack/chips/02_professor.png": "professor.png",
    "wiki/stack/canvas_shaders/03_split.png": "nerd.png",
    "wiki/physics/field_fabric/01_physicists.png": "physicists.png",
    "wiki/physics/field_fabric/03_professor.png": "professor.png",
    "wiki/physics/thermo_accountant/01_professor.png": "professor.png",
    "wiki/physics/thermo_accountant/03_ops.png": "ci.png",
    "wiki/physics/observability/03_ci.png": "ci.png",
}


def _copy(src: Path, rel_dst: str) -> None:
    dst = IMAGES / rel_dst
    if not src.exists():
        raise FileNotFoundError(src)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"deployed {rel_dst} ← {src.relative_to(ROOT)}")


def main() -> None:
    count = 0
    for rel_dst, hero_file in HEROES.items():
        _copy(HERO_SRC / hero_file, rel_dst)
        count += 1
    for rel_dst, cast_file in CAST_BY_PATH.items():
        _copy(CAST / cast_file, rel_dst)
        count += 1
    for rel_dst, arch_file in ARCHETYPE_BY_PATH.items():
        _copy(ARCH / arch_file, rel_dst)
        count += 1
    print(f"\nDeployed {count} Imagine covers under {IMAGES} (copy only — no PIL grid).")


if __name__ == "__main__":
    main()