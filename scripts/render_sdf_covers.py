#!/usr/bin/env python3
"""Render 22 SDF covers from wiki page content → images/staging/NN.jpg"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from cast_cards import CAST_CARDS, CastCard
from wiki_manifest import WIKI_22
from wiki_visuals import HOSTESS_HOME_TAGLINE, PageVisual, all_visuals

ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / "images" / "staging"
BRAND = ROOT / "images" / "cast" / "brand"
W, H = 1920, 1080

AMOURANTH_BRAND = {
    6: "amouranth_die.png",
    14: "amouranth_reign.png",
    15: "amouranth_die.png",
    16: "amouranth_friends.png",
    17: "amouranth_commercial.png",
    22: "amouranth_home.png",
}

PALETTE = {
    "skin": (255, 209, 173),
    "rose": (232, 180, 184),
    "gold": (212, 175, 95),
    "gold_bright": (255, 215, 140),
    "magenta": (183, 110, 121),
    "shirt": (235, 46, 71),
    "denim": (46, 71, 122),
    "grid": (40, 48, 72),
    "void": (12, 14, 28),
    "rim": (255, 240, 230),
    "fcc": (255, 182, 193),
    "military": (96, 118, 88),
    "medical": (120, 200, 210),
    "empress": (180, 140, 60),
}


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def field_grid(img: Image.Image, alpha: int = 80) -> Image.Image:
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    step = 48
    for x in range(0, W, step):
        c = (*PALETTE["grid"], alpha if x % (step * 4) else alpha + 40)
        draw.line([(x, 0), (x, H)], fill=c, width=1)
    for y in range(0, H, step):
        c = (*PALETTE["grid"], alpha if y % (step * 4) else alpha + 40)
        draw.line([(0, y), (W, y)], fill=c, width=1)
    return Image.alpha_composite(img.convert("RGBA"), layer)


def rtx_void() -> Image.Image:
    base = Image.new("RGB", (W, H), PALETTE["void"])
    cx, cy = W * 0.55, H * 0.45
    px = base.load()
    for y in range(H):
        for x in range(W):
            d = math.hypot(x - cx, y - cy) / (W * 0.85)
            t = max(0.0, 1.0 - d)
            px[x, y] = (
                int(PALETTE["void"][0] + t * 28),
                int(PALETTE["void"][1] + t * 22),
                int(PALETTE["void"][2] + t * 62),
            )
    return base


def empress_night_bg() -> Image.Image:
    base = Image.new("RGB", (W, H), (10, 12, 32))
    draw = ImageDraw.Draw(base)
    for y in range(H):
        t = y / H
        draw.line(
            [(0, y), (W, y)],
            fill=(int(12 + 30 * t), int(8 + 18 * t), int(40 + 50 * t)),
        )
    rng = __import__("random").Random(777)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for _ in range(22):
        fx, fy = rng.randint(100, W - 100), rng.randint(30, H // 2)
        for col, r in [((220, 50, 70), 35), ((255, 255, 255), 22), ((70, 110, 220), 28)]:
            od.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(*col, 28))
    return Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")


def tarot_gold_frame(rgba: Image.Image) -> Image.Image:
    draw = ImageDraw.Draw(rgba)
    margin = 28
    for w, a in [(6, 220), (3, 140), (1, 80)]:
        draw.rounded_rectangle(
            [margin, margin, W - margin, H - margin],
            radius=18,
            outline=(*PALETTE["gold"], a),
            width=w,
        )
    # corner flourishes
    fl = 80
    for x0, y0 in [(margin, margin), (W - margin - fl, margin), (margin, H - margin - fl), (W - margin - fl, H - margin - fl)]:
        draw.arc([x0, y0, x0 + fl, y0 + fl], 0, 90, fill=(*PALETTE["gold_bright"], 180), width=3)
    draw.text((W // 2 - 18, margin + 8), "III", fill=PALETTE["gold_bright"], font=_font(36, bold=True))
    tw = draw.textlength("THE EMPRESS", font=_font(28, bold=True))
    draw.text((W // 2 - tw // 2, H - margin - 42), "THE EMPRESS", fill=PALETTE["gold_bright"], font=_font(28, bold=True))
    return rgba


def outfit_accent(card: CastCard) -> tuple[int, int, int]:
    o = card.outfit.lower()
    if "empress" in o or "july" in o:
        return PALETTE["empress"]
    if "military" in o:
        return PALETTE["military"]
    if "medical" in o:
        return PALETTE["medical"]
    if "fcc" in o:
        return PALETTE["fcc"]
    return PALETTE["rose"]


def sdf_subject(src: Path, accent: tuple[int, int, int], *, empress: bool = False) -> Image.Image:
    tmp = STAGING / f"_tmp_{src.stem.replace(' ', '_')}.png"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    ops = [
        "convert", str(src),
        "-resize", "1000x1300>",
        "-unsharp", "0x1+0.7+0.02",
    ]
    if empress:
        ops += ["-modulate", "105,125,95", "-brightness-contrast", "5x8"]
    else:
        ops += ["-colors", "32", "-posterize", "8", "-edge", "1", "-modulate", "110,135"]
    ops += [str(tmp)]
    subprocess.run(ops, check=True, capture_output=True)

    fig = Image.open(tmp).convert("RGBA")
    tint = Image.new("RGBA", fig.size, (*accent, 0))
    ImageDraw.Draw(tint).rectangle(fig.getbbox() or (0, 0, *fig.size), fill=(*accent, 35 if empress else 45))
    fig = Image.alpha_composite(fig, tint)
    glow = fig.filter(ImageFilter.GaussianBlur(14 if empress else 10))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gx = W - glow.width - 120 if empress else (W - glow.width) // 2 - 80
    gy = (H - glow.height) // 2 - 20
    canvas.paste(glow, (gx, gy), glow)
    canvas.paste(fig, (gx, gy), fig)
    return canvas


def sdf_avatar(card: CastCard, accent: tuple[int, int, int]) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx, cy = W // 2 - 60, H // 2 + 20
    draw.ellipse([cx - 95, cy - 280, cx + 95, cy - 90], fill=(*PALETTE["skin"], 255))
    draw.ellipse([cx - 110, cy - 310, cx + 110, cy - 120], fill=(180, 50, 60, 230))
    draw.rounded_rectangle([cx - 130, cy - 80, cx + 130, cy + 200], radius=60, fill=(*accent, 255))
    draw.rounded_rectangle([cx - 100, cy + 180, cx - 20, cy + 420], radius=30, fill=(*PALETTE["denim"], 255))
    draw.rounded_rectangle([cx + 20, cy + 180, cx + 100, cy + 420], radius=30, fill=(*PALETTE["denim"], 255))
    draw.arc([cx - 100, cy - 300, cx + 100, cy - 100], 200, 340, fill=(*PALETTE["rim"], 180), width=6)
    glow = layer.filter(ImageFilter.GaussianBlur(8))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out = Image.alpha_composite(out, glow)
    return Image.alpha_composite(out, layer)


def draw_chips(draw: ImageDraw.ImageDraw, chips: tuple[str, ...], accent: tuple[int, int, int], y0: int) -> int:
    font = _font(26)
    x, y = 80, y0
    for lab in chips[:4]:
        tw = draw.textlength(lab, font=font)
        pad = 14
        draw.rounded_rectangle(
            [x, y, x + tw + pad * 2, y + 40],
            radius=10,
            fill=(*accent, 40),
            outline=(*PALETTE["gold"], 180),
            width=2,
        )
        draw.text((x + pad, y + 7), lab, fill=PALETTE["rim"], font=font)
        x += tw + pad * 2 + 18
        if x > W - 360:
            x = 80
            y += 48
    return y + 52


def wrap_tagline(draw: ImageDraw.ImageDraw, text: str, y: int, accent: tuple[int, int, int]) -> None:
    font = _font(24)
    max_w = W - 160
    words = text.split()
    lines: list[str] = []
    line = ""
    for w in words:
        trial = f"{line} {w}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            line = trial
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    for i, ln in enumerate(lines[:2]):
        draw.text((80, y + i * 30), ln, fill=accent, font=font)


def render_page(num: int, visual: PageVisual) -> Path:
    card = CAST_CARDS[num]
    accent = outfit_accent(card)

    if num == 1:
        base = empress_night_bg()
    else:
        base = rtx_void()
    rgba = field_grid(base.convert("RGBA"), alpha=70 if num == 1 else 55)

    hero = visual.hero_src
    if hero and hero.exists():
        subject = sdf_subject(hero, accent, empress=(num == 1))
    elif num in AMOURANTH_BRAND and (BRAND / AMOURANTH_BRAND[num]).exists():
        subject = sdf_subject(BRAND / AMOURANTH_BRAND[num], accent)
    else:
        subject = sdf_avatar(card, accent)
    rgba = Image.alpha_composite(rgba, subject)

    if num == 1:
        rgba = tarot_gold_frame(rgba)

    draw = ImageDraw.Draw(rgba)
    draw.text((80, 44), "AMOURANTHRTX", fill=PALETTE["gold_bright"], font=_font(68, bold=True))
    draw.text((80, 122), visual.title[:72], fill=PALETTE["rim"], font=_font(30))
    draw.text((80, 162), f"{card.lady} · {card.engine_role}", fill=accent, font=_font(28))

    chip_y = draw_chips(draw, visual.chips, accent, H - 240)
    wrap_tagline(draw, visual.tagline, chip_y, PALETTE["gold_bright"])

    cx, cy = W // 3, H // 2
    for r, a in [(380, 25), (480, 15), (580, 8)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*PALETTE["magenta"], a), width=2)

    out = STAGING / f"{num:02d}.jpg"
    rgba.convert("RGB").save(out, quality=95, optimize=True)
    return out


def main() -> None:
    STAGING.mkdir(parents=True, exist_ok=True)
    visuals = all_visuals()
    for page in WIKI_22:
        p = render_page(page.num, visuals[page.num])
        print(f"rendered {p} ← {page.file}")
    print(f"\n22 wiki-driven SDF covers in {STAGING}")


if __name__ == "__main__":
    main()