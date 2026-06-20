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
    run("sync_imagine_covers.py")
    run("gen_wiki_markdown.py")
    print("\nWiki sync complete — Imagine covers deployed + pages copied.")


if __name__ == "__main__":
    main()