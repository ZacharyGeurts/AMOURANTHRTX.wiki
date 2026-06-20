#!/usr/bin/env python3
"""Install images/staging/*.jpg → comics/ + pages/ PNGs."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from wiki_manifest import WIKI_22, comic_source, cover_path

ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / "images" / "staging"


def main() -> None:
    for page in WIKI_22:
        src = STAGING / f"{page.num:02d}.jpg"
        if not src.exists():
            print(f"MISSING {src}", file=sys.stderr)
            sys.exit(1)
        for rel in (comic_source(page.num, page.file), cover_path(page)):
            dst = ROOT / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["convert", str(src), str(dst)], check=True)
            print(f"{rel} ← {src.name}")
    print(f"\nInstalled {len(WIKI_22)} SDF covers from staging.")


if __name__ == "__main__":
    main()