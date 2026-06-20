#!/usr/bin/env python3
"""Install session-generated JPGs → comics/ + pages/ PNGs."""
from __future__ import annotations

import subprocess
from pathlib import Path

from wiki_manifest import WIKI_22, comic_source, cover_path

ROOT = Path(__file__).resolve().parents[1]
GENERATED = ROOT / "images" / "generated"

# pages 1..22 → generated/1.jpg .. 22.jpg (Imagine output, mememe style)
FIRST_ID = 1


def main() -> None:
    for i, page in enumerate(WIKI_22):
        src = GENERATED / f"{FIRST_ID + i}.jpg"
        if not src.exists():
            raise FileNotFoundError(src)
        for rel in (comic_source(page.num, page.file), cover_path(page)):
            dst = ROOT / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                ["convert", str(src), str(dst)],
                check=True,
            )
            print(f"{rel} ← {src.name}")
    print(f"\nInstalled {len(WIKI_22)} unique covers.")


if __name__ == "__main__":
    main()