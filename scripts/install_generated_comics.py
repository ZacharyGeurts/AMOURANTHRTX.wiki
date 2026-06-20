#!/usr/bin/env python3
"""Install session-generated JPGs → comics/ + pages/ PNGs."""
from __future__ import annotations

import subprocess
from pathlib import Path

from wiki_manifest import WIKI_22, comic_source, cover_path

SESSION = Path(
    "/home/default/.grok/sessions/%2Fhome%2Fdefault%2FDesktop%2FSG/"
    "019ee500-1ec4-7211-9616-c5a56c51aef6/images"
)
ROOT = Path(__file__).resolve().parents[1]

# Generation order: pages 1..22 → 34.jpg .. 55.jpg
FIRST_ID = 78  # batch start id in session images/ folder (pages 1..22 → 78..99)


def main() -> None:
    for i, page in enumerate(WIKI_22):
        src = SESSION / f"{FIRST_ID + i}.jpg"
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