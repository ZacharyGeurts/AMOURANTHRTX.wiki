#!/usr/bin/env python3
"""Orchestrate full wiki regeneration — panels, ON_IMAGE_TEXT, markdown."""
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
    run("gen_wiki_panels.py")
    run("gen_on_image_text.py")
    run("gen_wiki_markdown.py")  # syncs images/pages/ + writes 22 markdown files
    print("\nFull wiki regeneration complete.")


if __name__ == "__main__":
    main()