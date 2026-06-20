#!/usr/bin/env python3
"""Render 22 SDF-aesthetic wiki covers → images/staging/NN.jpg"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from cast_cards import CAST_CARDS, CastCard

ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / "images" / "staging"
BRAND = ROOT / "images" / "cast" / "brand"
W, H = 1920, 1080

# Amouranth pages → brand master for SDF posterize base
AMOURANTH_BRAND = {
    1: "amouranth_home.png",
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
    "gold": (245, 208, 197),
    "magenta": (183, 110, 121),
    "shirt": (235, 46, 71),
    "denim": (46, 71, 122),
    "grid": (40, 48, 72),
    "void": (12, 14, 28),
    "rim": (255, 240, 230),
    "fcc": (255, 182, 193),
    "military": (96, 118, 88),
    "medical": (120, 200, 210),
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


def field_grid(img: Image.Image) -> Image.Image:
    draw = ImageDraw.Draw(img)
    step = 48
    for x in range(0, W, step):
        c = PALETTE["grid"] if x % (step * 4) else (58, 68, 98)
        draw.line([(x, 0), (x, H)], fill=c, width=1)
    for y in range(0, H, step):
        c = PALETTE["grid"] if y % (step * 4) else (58, 68, 98)
        draw.line([(0, y), (W, y)], fill=c, width=1)
    return img


def radial_void() -> Image.Image:
    base = Image.new("RGB", (W, H), PALETTE["void"])
    cx, cy = W // 2, H // 2
    px = base.load()
    for y in range(H):
        for x in range(W):
            d = math.hypot(x - cx, y - cy) / (W * 0.72)
            t = max(0.0, 1.0 - d)
            r = int(PALETTE["void"][0] + t * 30)
            g = int(PALETTE["void"][1] + t * 18)
            b = int(PALETTE["void"][2] + t * 55)
            px[x, y] = (r, g, b)
    return base


def night_july4_bg(img: Image.Image) -> Image.Image:
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        col = (
            int(8 + 20 * t),
            int(10 + 15 * t),
            int(35 + 40 * t),
        )
        draw.line([(0, y), (W, y)], fill=col)
    rng = __import__("random").Random(1776)
    colors = [(220, 40, 60), (255, 255, 255), (60, 100, 220), PALETTE["gold"]]
    for _ in range(28):
        fx = rng.randint(80, W - 80)
        fy = rng.randint(40, H // 2)
        col = rng.choice(colors)
        r = rng.randint(8, 45)
        for ring in range(3, 0, -1):
            alpha = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ad = ImageDraw.Draw(alpha)
            rr = r * ring
            ad.ellipse([fx - rr, fy - rr, fx + rr, fy + rr], fill=(*col, 35 + ring * 20))
            img = Image.alpha_composite(img.convert("RGBA"), alpha).convert("RGB")
    return img


def outfit_accent(card: CastCard) -> tuple[int, int, int]:
    o = card.outfit.lower()
    if "military" in o:
        return PALETTE["military"]
    if "medical" in o:
        return PALETTE["medical"]
    if "fcc" in o or "july" in o:
        return PALETTE["fcc"]
    return PALETTE["rose"]


def posterize_sdf(src: Path, accent: tuple[int, int, int], night: bool = False) -> Image.Image:
    tmp = STAGING / f"_tmp_{src.stem}.png"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "convert", str(src),
            "-resize", "900x1200>",
            "-colors", "24",
            "-posterize", "6",
            "-edge", "1",
            "-negate",
            "-evaluate", "add", "15%",
            "-modulate", "115,140" if not night else "90,120,85",
            str(tmp),
        ],
        check=True,
        capture_output=True,
    )
    fig = Image.open(tmp).convert("RGBA")
    # tint rim
    tint = Image.new("RGBA", fig.size, (*accent, 0))
    draw = ImageDraw.Draw(tint)
    draw.rectangle(fig.getbbox() or (0, 0, *fig.size), fill=(*accent, 40))
    fig = Image.alpha_composite(fig, tint)
    glow = fig.filter(ImageFilter.GaussianBlur(12))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gx = (W - glow.width) // 2 - 80
    gy = H - glow.height - 40
    canvas.paste(glow, (gx, gy), glow)
    canvas.paste(fig, (gx, gy), fig)
    return canvas


def sdf_avatar(card: CastCard, accent: tuple[int, int, int]) -> Image.Image:
    """Geometric SDF-perfect homage silhouette (non-photo)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cx, cy = W // 2 - 60, H // 2 + 40
    # head sphere
    draw.ellipse([cx - 95, cy - 280, cx + 95, cy - 90], fill=(*PALETTE["skin"], 255))
    # hair cap
    draw.ellipse([cx - 110, cy - 310, cx + 110, cy - 120], fill=(180, 50, 60, 230))
    # torso
    draw.rounded_rectangle([cx - 130, cy - 80, cx + 130, cy + 200], radius=60, fill=(*accent, 255))
    # legs
    draw.rounded_rectangle([cx - 100, cy + 180, cx - 20, cy + 420], radius=30, fill=(*PALETTE["denim"], 255))
    draw.rounded_rectangle([cx + 20, cy + 180, cx + 100, cy + 420], radius=30, fill=(*PALETTE["denim"], 255))
    # rim highlight
    draw.arc([cx - 100, cy - 300, cx + 100, cy - 100], 200, 340, fill=(*PALETTE["rim"], 180), width=6)
    glow = layer.filter(ImageFilter.GaussianBlur(8))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out = Image.alpha_composite(out, glow)
    out = Image.alpha_composite(out, layer)
    return out


def holo_chips(draw: ImageDraw.ImageDraw, card: CastCard, accent: tuple[int, int, int]) -> None:
    font = _font(28)
    small = _font(22)
    labels = [s.strip() for s in card.whiteboard.replace("·", "|").split("|") if s.strip()]
    x, y = 80, H - 200
    for i, lab in enumerate(labels[:4]):
        tw = draw.textlength(lab, font=font)
        pad = 16
        box = [x, y, x + tw + pad * 2, y + 44]
        draw.rounded_rectangle(box, radius=12, fill=(*accent, 35), outline=(*PALETTE["gold"], 200), width=2)
        draw.text((x + pad, y + 8), lab, fill=PALETTE["rim"], font=font)
        x += tw + pad * 2 + 24
        if x > W - 400:
            x = 80
            y += 56
    draw.text((80, H - 70), card.pointer_line, fill=PALETTE["gold"], font=small)


def render_page(num: int) -> Path:
    card = CAST_CARDS[num]
    accent = outfit_accent(card)
    base = radial_void()
    if num == 1:
        base = night_july4_bg(base)
    base = field_grid(base)
    rgba = base.convert("RGBA")

    brand_file = AMOURANTH_BRAND.get(num)
    if brand_file and (BRAND / brand_file).exists():
        subject = posterize_sdf(BRAND / brand_file, accent, night=(num == 1))
    else:
        subject = sdf_avatar(card, accent)

    rgba = Image.alpha_composite(rgba, subject)

    draw = ImageDraw.Draw(rgba)
    title_font = _font(72, bold=True)
    sub_font = _font(32)
    draw.text((80, 48), "AMOURANTHRTX", fill=PALETTE["gold"], font=title_font)
    draw.text((80, 130), f"FIELD GUIDE · PAGE {num:02d}", fill=PALETTE["rim"], font=sub_font)
    draw.text((80, 175), f"{card.lady} · {card.engine_role}", fill=accent, font=sub_font)
    holo_chips(draw, card, accent)

    # SDF ring accents
    cx, cy = W // 2, H // 2
    for r, a in [(420, 30), (520, 20), (620, 12)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*PALETTE["magenta"], a), width=2)

    out = STAGING / f"{num:02d}.jpg"
    rgba.convert("RGB").save(out, quality=94, optimize=True)
    return out


def main() -> None:
    STAGING.mkdir(parents=True, exist_ok=True)
    for n in range(1, 23):
        p = render_page(n)
        print(f"rendered {p}")
    print(f"\n22 SDF covers in {STAGING}")


if __name__ == "__main__":
    main()