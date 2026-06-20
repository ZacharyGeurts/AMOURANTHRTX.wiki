#!/usr/bin/env python3
"""Inject presenter card lines into wiki markdown from cast_cards.py."""
from __future__ import annotations

import re
from pathlib import Path

from cast_cards import CAST_CARDS
from wiki_manifest import WIKI_22

ROOT = Path(__file__).resolve().parents[1]

SUBTITLE = (
    "**Presenter: {lady}** · `{engine_role}` · {outfit} — "
    "whiteboard + pointing stick. Engine truth underneath."
)

QUOTE = "> *{pointer_line}*"

# After cover image, before next ##
IMG_RE = re.compile(
    r'(<p align="center"><img[^>]+></p>)\s*\n',
    re.MULTILINE,
)


def patch_file(page_num: int, md_name: str) -> None:
    c = CAST_CARDS[page_num]
    path = ROOT / md_name
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    # Replace first subtitle line after title
    for i, line in enumerate(lines):
        if line.startswith("**Presenter:") or line.startswith("**Amouranth brand") or line.startswith("Amouranth brand"):
            lines[i] = SUBTITLE.format(
                lady=c.lady, engine_role=c.engine_role, outfit=c.outfit
            )
            break
    text = "\n".join(lines) + "\n"
    # Insert quote after image if not present
    if c.pointer_line not in text:
        m = IMG_RE.search(text)
        if m:
            insert = f"{m.group(1)}\n\n{QUOTE.format(pointer_line=c.pointer_line)}\n\n"
            text = text[: m.start()] + insert + text[m.end() :]
    # Rename Professor Grok section to Presenter + Grok where applicable
    text = text.replace("## Professor Grok\n", "## Presenter · Grok\n")
    path.write_text(text, encoding="utf-8")
    print(f"patched {md_name} ← {c.lady}")


def main() -> None:
    for p in WIKI_22:
        patch_file(p.num, p.file)


if __name__ == "__main__":
    main()