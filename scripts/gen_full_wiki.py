#!/usr/bin/env python3
"""Sync wiki markdown and page covers — never overwrites source artwork."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


def run(script: str) -> None:
    print(f"\n=== {script} ===")
    subprocess.run([sys.executable, str(SCRIPTS / script)], cwd=ROOT, check=True)


def main() -> None:
    # Source art: images/wiki/** and images/heroes/** — edit those directly.
    # gen_wiki_panels.py (PIL grid compositor) is disabled and not invoked here.
    run("gen_wiki_markdown.py")
    print("\nWiki sync complete — markdown + images/pages/ copies only.")


if __name__ == "__main__":
    main()