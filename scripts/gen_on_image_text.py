#!/usr/bin/env python3
"""Emit md/meta/ON_IMAGE_TEXT.md from panel definitions — DISABLED with PIL pipeline."""
from pathlib import Path
import sys

raise SystemExit(
    "gen_on_image_text.py is DISABLED — edit md/meta/ON_IMAGE_TEXT.md directly. "
    "It depended on gen_wiki_panels.py PIL definitions."
)

from gen_wiki_panels import _with_cast_energy, heroes, panels  # noqa: E402

out = Path(__file__).resolve().parents[1] / "md/meta/ON_IMAGE_TEXT.md"
lines = [
    "# ON_IMAGE_TEXT — Authoritative Panel Copy",
    "",
    "*OCR on paint lies. This file + [CAST_PRESENT_DAY.md](CAST_PRESENT_DAY.md) win.*",
    "",
    "---",
    "",
]
all_panels = _with_cast_energy(panels()) + heroes()
for p in all_panels:
    lines += [
        f"## Issue {p.issue} — {p.title}",
        f"**File:** `images/{p.rel_path}`",
        f"**FIG A:** {p.fig_a_label} ({p.fig_a_kind})",
        f"**FIG B:** {p.fig_b_label} ({p.fig_b_kind})",
        f"**Equation:** `{p.equation}`",
        f"**Callout:** {p.callout}",
    ]
    if p.cast_line:
        lines.append(f"**Cast:** {p.cast_line}")
    lines.append("")
    for para in p.body:
        lines.append(para)
        lines.append("")
    lines.append("---")
    lines.append("")

out.write_text("\n".join(lines))
print(f"wrote {out} ({len(all_panels)} panels)")