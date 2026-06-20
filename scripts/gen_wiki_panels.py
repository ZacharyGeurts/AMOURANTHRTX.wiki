#!/usr/bin/env python3
"""Regenerate BIG GRIN wiki panels — engine FIG A, cast energy FIG C, legend FIG B."""
from __future__ import annotations

import math
import random
import textwrap
from dataclasses import dataclass, replace
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
CAST_DIR = IMAGES / "cast"
HERO_DIR = IMAGES / "cast" / "heroes"
ARCHETYPE_DIR = IMAGES / "cast" / "archetypes"

# Non-cast panels get glossy cover art — one archetype each, no cast portrait pile-up
ARCHETYPE_BY_PATH: dict[str, str] = {
    "wiki/start/getting_started/02_newbie.png": "newbie.png",
    "wiki/start/glossary/01_professor.png": "professor.png",
    "wiki/start/build_and_run/01_temple.png": "temple.png",
    "wiki/start/build_and_run/03_professor.png": "professor.png",
    "wiki/stack/architecture/01_professors.png": "professor.png",
    "wiki/stack/architecture/03_nerd.png": "nerd.png",
    "wiki/stack/field_die/02_biggrin.png": "biggrin.png",
    "wiki/stack/field_die/03_professor.png": "professor.png",
    "wiki/stack/data_bus/02_techs.png": "techs.png",
    "wiki/stack/ammoos/03_dosfan.png": "dos.png",
    "wiki/stack/chips/01_gamers.png": "gamers.png",
    "wiki/stack/chips/02_professor.png": "professor.png",
    "wiki/stack/canvas_shaders/03_split.png": "nerd.png",
    "wiki/physics/field_fabric/01_physicists.png": "physicists.png",
    "wiki/physics/field_fabric/03_professor.png": "professor.png",
    "wiki/physics/thermo_accountant/01_professor.png": "professor.png",
    "wiki/physics/thermo_accountant/03_ops.png": "ci.png",
    "wiki/physics/observability/03_ci.png": "ci.png",
}

CAST_PORTRAITS: dict[str, str] = {
    "ammo": "ammo_cast_energy.png",
    "ellie": "ellie_cast_energy.png",
    "duo": "duo_cast_energy.png",
}

HERO_ART: dict[str, str] = {
    "heroes/main_hero_amouranthrtx.png": "hero_issue_28.png",
    "heroes/main_hero_field_die.png": "hero_issue_29_biggrin.png",
    "heroes/main_hero_friends.png": "hero_issue_30.png",
}

_cast_cache: dict[str, Image.Image] = {}
_archetype_cache: dict[str, Image.Image] = {}

# Present-day cast — md/meta/CAST_PRESENT_DAY.md · Amouranth leads
AMMO_CAST = (
    "✦ Amouranth — age 32, cowgirl emblem. Red-auburn hair, hat, denim, rose-gold "
    "energy. Horses on the range; every cover she owns."
)
ELLIE_CAST = (
    "✦ Captain Ellie (Ellie Fier) — night-owl musician, brunette, THERMO_PINK ops. "
    "Hawk-eye grep at 3 AM. Age not publicly listed."
)

NAVY = (10, 31, 61)
CREAM = (255, 250, 245)
BLUE = (30, 90, 180)
YELLOW = (255, 210, 0)
RED = (196, 30, 58)
GRAY = (80, 80, 80)
LIGHT_BLUE = (210, 230, 250)
ORANGE = (230, 140, 40)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
ROSE = (255, 107, 138)
THERMO_PINK = (255, 105, 180)
CYAN_SPARK = (72, 220, 255)
AUBURN = (180, 60, 50)
LAVENDER = (240, 220, 255)


@dataclass
class Panel:
    rel_path: str
    issue: int
    title: str
    subtitle: str
    fig_a_label: str
    fig_a_kind: str
    body: list[str]
    equation: str
    fig_b_label: str
    fig_b_kind: str
    callout: str
    cast_line: str = ""
    cast_energy: str = ""  # ammo | ellie | duo (hero 30 only) | ""


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def word_count(panel: Panel) -> int:
    text = " ".join(panel.body) + " " + panel.cast_line + " " + panel.equation
    return len(text.split())


def _lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def paint_energy_bg(img: Image.Image, cast: str) -> None:
    """Rose/pink gradient wash behind cast-forward panels."""
    w, h = img.size
    pix = img.load()
    rng = random.Random(hash(cast) & 0xFFFF)
    if cast == "ammo":
        top, mid, bot = (255, 228, 235), (255, 245, 240), CREAM
        accent = ROSE
    elif cast == "ellie":
        top, mid, bot = (255, 230, 245), LAVENDER, CREAM
        accent = THERMO_PINK
    elif cast == "duo":
        top, mid, bot = (255, 225, 240), (255, 238, 248), CREAM
        accent = ROSE
    elif cast == "soft":
        top, mid, bot = (255, 242, 248), (255, 248, 252), CREAM
        accent = (255, 180, 210)
    else:
        return
    for y in range(56, h - 36):
        t = (y - 56) / max(h - 92, 1)
        if t < 0.45:
            u = t / 0.45
            r = _lerp(top[0], mid[0], u)
            g = _lerp(top[1], mid[1], u)
            b = _lerp(top[2], mid[2], u)
        else:
            u = (t - 0.45) / 0.55
            r = _lerp(mid[0], bot[0], u)
            g = _lerp(mid[1], bot[1], u)
            b = _lerp(mid[2], bot[2], u)
        for x in range(w):
            old = pix[x, y]
            # soft blend ~35% tint
            pix[x, y] = (
                int(old[0] * 0.65 + r * 0.35),
                int(old[1] * 0.65 + g * 0.35),
                int(old[2] * 0.65 + b * 0.35),
            )
    draw = ImageDraw.Draw(img)
    for _ in range(18):
        sx = rng.randint(280, w - 40)
        sy = rng.randint(120, h - 180)
        draw.ellipse((sx, sy, sx + 4, sy + 4), fill=accent)
        draw.line((sx, sy, sx + rng.randint(-30, 30), sy + rng.randint(-40, -10)), fill=accent, width=1)


def _load_cast(key: str) -> Image.Image | None:
    fname = CAST_PORTRAITS.get(key)
    if not fname:
        return None
    if key not in _cast_cache:
        path = CAST_DIR / fname
        if not path.exists():
            return None
        _cast_cache[key] = Image.open(path).convert("RGB")
    return _cast_cache[key]


def _cover_fit(portrait: Image.Image, tw: int, th: int) -> Image.Image:
    pw, ph = portrait.size
    scale = max(tw / pw, th / ph)
    nw, nh = int(pw * scale), int(ph * scale)
    resized = portrait.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def paste_cast_energy(img: Image.Image, draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], cast: str) -> None:
    """FIG C — Grok Imagine cast portraits (stylized homage, not official likeness)."""
    x0, y0, x1, y1 = box
    border = ROSE if cast == "ammo" else THERMO_PINK if cast == "ellie" else (255, 180, 210)
    label = {"ammo": "ROSE ✦", "ellie": "PINK ✦", "duo": "FRIENDS ✦"}.get(cast, "✦")
    inner = (x0 + 4, y0 + 4, x1 - 4, y1 - 22)
    iw, ih = inner[2] - inner[0], inner[3] - inner[1]
    draw.rounded_rectangle(box, radius=12, outline=border, width=2, fill=WHITE)
    portrait = _load_cast(cast)
    if portrait and iw > 0 and ih > 0:
        crop = _cover_fit(portrait, iw, ih)
        img.paste(crop, (inner[0], inner[1]))
    else:
        _draw_cast_fallback(draw, box, cast)
        return
    draw.text((x0 + 6, y1 - 20), label, fill=border, font=_font(8, True))


def _radial_mask(w: int, h: int, falloff: float) -> Image.Image:
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    cx, cy = w / 2, h / 2
    rmax = min(cx, cy) * falloff
    for y in range(h):
        for x in range(w):
            d = math.hypot(x - cx, y - cy)
            if d < rmax:
                px[x, y] = int(28 * (1 - d / rmax))
    return mask


def _load_archetype(rel_path: str) -> Image.Image | None:
    fname = ARCHETYPE_BY_PATH.get(rel_path)
    if not fname:
        return None
    if fname not in _archetype_cache:
        path = ARCHETYPE_DIR / fname
        if not path.exists():
            return None
        _archetype_cache[fname] = Image.open(path).convert("RGB")
    return _archetype_cache[fname]


def paste_archetype_art(img: Image.Image, draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], rel_path: str) -> None:
    """FIG C · Cover — glossy Imagine art for non-cast panels (no ladies)."""
    x0, y0, x1, y1 = box
    inner = (x0 + 4, y0 + 4, x1 - 4, y1 - 22)
    iw, ih = inner[2] - inner[0], inner[3] - inner[1]
    draw.rounded_rectangle(box, radius=12, outline=BLUE, width=2, fill=WHITE)
    art = _load_archetype(rel_path)
    if art and iw > 0 and ih > 0:
        img.paste(_cover_fit(art, iw, ih), (inner[0], inner[1]))
    draw.text((x0 + 6, y1 - 20), "COVER ✦", fill=BLUE, font=_font(8, True))


def _draw_cast_fallback(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], cast: str) -> None:
    """Primitive fallback when Imagine portraits are missing."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    border = ROSE if cast == "ammo" else THERMO_PINK
    if cast == "ammo":
        draw.pieslice((cx - 28, y0 + 8, cx + 28, y0 + 44), 200, 340, fill=(255, 200, 210))
        draw.text((x0 + 6, y1 - 22), "ROSE ✦", fill=ROSE, font=_font(8, True))
    else:
        draw.ellipse((cx - 12, y0 + 18, cx + 12, y0 + 42), fill=(255, 230, 240))
        draw.text((x0 + 4, y1 - 22), "PINK ✦", fill=THERMO_PINK, font=_font(8, True))
    draw.rounded_rectangle(box, radius=12, outline=border, width=2)


def draw_fig_a(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], kind: str) -> None:
    x0, y0, x1, y1 = box
    draw.rectangle(box, outline=BLUE, width=2, fill=WHITE)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "pipeline":
        for i, w in enumerate((0.7, 0.55, 0.4, 0.25)):
            yy = y0 + 12 + i * 14
            draw.rectangle((x0 + 8, yy, x1 - 8, yy + 10), fill=(120, 180, 230))
    elif kind == "bus":
        for i in range(5):
            draw.line((x0 + 10 + i * 8, y0 + 8, x0 + 10 + i * 8, y1 - 8), fill=BLUE, width=3)
    elif kind == "fabric":
        draw.arc((x0 + 6, y0 + 10, x1 - 6, y1 - 6), 200, 340, fill=BLUE, width=2)
        draw.arc((x0 + 12, y0 + 16, x1 - 12, y1 - 12), 20, 160, fill=(200, 80, 120), width=2)
    elif kind == "clone":
        draw.text((x0 + 10, cy - 8), "C:\\>", fill=BLACK, font=_font(11, True))
    elif kind == "chips":
        draw.rectangle((x0 + 12, y0 + 14, x1 - 12, y1 - 14), outline=BLUE, width=2)
        draw.rectangle((x0 + 20, y0 + 22, x1 - 20, y1 - 22), outline=BLUE, width=1)
        for px in (x0 + 8, x1 - 8):
            for py in range(y0 + 18, y1 - 10, 6):
                draw.line((px, py, px + (4 if px == x0 + 8 else -4), py), fill=BLUE, width=1)
    elif kind == "chart":
        bars = (12, 22, 30, 20, 14)
        base = y1 - 10
        for i, h in enumerate(bars):
            bx = x0 + 10 + i * 11
            draw.rectangle((bx, base - h, bx + 8, base), fill=BLUE)
    elif kind == "vram":
        draw.rectangle((x0 + 14, y0 + 16, x1 - 14, y1 - 16), outline=BLUE, width=2)
        draw.rectangle((x0 + 22, y0 + 24, x1 - 22, y1 - 24), fill=LIGHT_BLUE)
    elif kind == "license":
        for i in range(3):
            draw.line((x0 + 10, y0 + 12 + i * 8, x1 - 10, y0 + 12 + i * 8), fill=BLUE, width=2)
        draw.ellipse((cx - 3, y1 - 14, cx + 3, y1 - 8), fill=BLUE)
    elif kind == "temple":
        draw.polygon([(cx, y0 + 10), (x0 + 10, y1 - 10), (x1 - 10, y1 - 10)], outline=BLUE)
    elif kind == "log":
        draw.text((x0 + 8, cy - 6), "C:>", fill=BLACK, font=_font(10, True))
    elif kind == "die":
        draw.rectangle((x0 + 10, y0 + 12, x1 - 10, y1 - 12), outline=BLUE, width=2)
        draw.text((x0 + 14, cy - 6), "SSBO", fill=BLUE, font=_font(9, True))
    else:
        draw.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=BLUE)


def draw_fig_b(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], kind: str, label: str) -> None:
    x0, y0, x1, y1 = box
    draw.rectangle(box, outline=BLUE, width=2, fill=WHITE)
    cx = (x0 + x1) // 2
    if kind == "scientists":
        draw.text((x0 + 6, y0 + 8), "Landauer", fill=GRAY, font=_font(8))
        draw.text((x0 + 6, y0 + 20), "Bennett", fill=GRAY, font=_font(8))
    elif kind == "gamers":
        draw.text((x0 + 6, y0 + 10), "NES·SNES", fill=GRAY, font=_font(8))
        draw.text((x0 + 6, y0 + 22), "Genesis", fill=GRAY, font=_font(8))
    elif kind == "khronos":
        draw.text((x0 + 6, y0 + 14), "Vulkan", fill=BLUE, font=_font(9, True))
    elif kind == "dos":
        draw.text((x0 + 8, y0 + 14), "MS-DOS", fill=GRAY, font=_font(9))
    elif kind == "rosa":
        draw.rectangle((x0 + 8, y0 + 18, x1 - 8, y1 - 12), outline=ORANGE, width=2)
    elif kind == "dave":
        draw.text((x0 + 6, y0 + 12), "NG '97", fill=RED, font=_font(9, True))
    elif kind == "inigo":
        draw.text((x0 + 4, y0 + 14), "SDF", fill=BLUE, font=_font(10, True))
    elif kind == "id":
        draw.text((x0 + 6, y0 + 14), "Doom", fill=GRAY, font=_font(9))
    elif kind == "grok":
        draw.text((x0 + 6, y0 + 14), "Grok", fill=BLUE, font=_font(9))
    else:
        draw.ellipse((cx - 5, (y0 + y1) // 2 - 5, cx + 5, (y0 + y1) // 2 + 5), fill=BLUE)


def render_hero(panel: Panel) -> Image.Image:
    """Full Imagine magazine cover when hero art exists; else composited panel."""
    w, h = 520, 720
    hero_file = HERO_ART.get(panel.rel_path)
    if hero_file:
        path = HERO_DIR / hero_file
        if path.exists():
            art = Image.open(path).convert("RGB")
            return _cover_fit(art, w, h)
    return render_panel(panel)


def render_panel(panel: Panel) -> Image.Image:
    w, h = 520, 720
    img = Image.new("RGB", (w, h), CREAM)
    cast_forward = panel.cast_energy in ("ammo", "ellie", "duo")
    art_forward = not cast_forward and panel.rel_path in ARCHETYPE_BY_PATH
    if cast_forward:
        paint_energy_bg(img, panel.cast_energy)
    draw = ImageDraw.Draw(img)

    border = (
        ROSE if panel.cast_energy == "ammo"
        else THERMO_PINK if panel.cast_energy == "ellie"
        else ROSE if panel.cast_energy == "duo"
        else BLUE
    )

    # Header — accent stripe on cast panels only
    draw.rectangle((0, 0, w, 56), fill=NAVY)
    if cast_forward:
        draw.rectangle((0, 54, w, 56), fill=border)
    draw.text((16, 10), "BIG GRIN", fill=YELLOW, font=_font(22, True))
    draw.text((16, 34), "AMOURANTHRTX FIELD GUIDE", fill=WHITE, font=_font(10))
    draw.rounded_rectangle((w - 100, 12, w - 12, 40), radius=8, fill=RED)
    draw.text((w - 92, 18), f"ISSUE {panel.issue}", fill=WHITE, font=_font(11, True))

    # FIG A — engine component (always first)
    fig_a = (24, 72, 110, 150)
    draw.text((24, 58), panel.fig_a_label, fill=BLUE, font=_font(8))
    draw_fig_a(draw, fig_a, panel.fig_a_kind)

    # FIG C — one lead per panel: cast portrait OR archetype cover (never both)
    visual_forward = cast_forward or art_forward
    if cast_forward:
        fig_c = (188, 58, 506, 352)
        labels = {"ammo": "FIG C · Ammo ✦", "ellie": "FIG C · Ellie ✦", "duo": "FIG C · Friends ✦"}
        draw.text((188, 44), labels[panel.cast_energy], fill=border, font=_font(9, True))
        paste_cast_energy(img, draw, fig_c, panel.cast_energy)
        draw = ImageDraw.Draw(img)
    elif art_forward:
        fig_c = (188, 58, 506, 352)
        draw.text((188, 44), "FIG C · Cover", fill=BLUE, font=_font(9, True))
        paste_archetype_art(img, draw, fig_c, panel.rel_path)
        draw = ImageDraw.Draw(img)

    # Title — left column when right side has cover art
    title_color = ROSE if panel.cast_energy == "ammo" else THERMO_PINK if panel.cast_energy == "ellie" else BLUE
    title_x = 24 if visual_forward else 120
    title_y = 158 if visual_forward else 78
    draw.text((title_x, title_y), panel.title, fill=title_color, font=_font(18 if visual_forward else 20, True))
    draw.text((title_x, title_y + 28), panel.subtitle, fill=GRAY, font=_font(10 if visual_forward else 11))

    wrap_w = 22 if visual_forward else 58
    y = title_y + 52 if visual_forward else 158
    body_font = _font(11)
    for para in panel.body:
        for line in textwrap.wrap(para, width=wrap_w):
            draw.text((24, y), line, fill=BLACK, font=body_font)
            y += 15
        y += 4
    if panel.cast_line:
        cast_color = ROSE if panel.cast_energy == "ammo" else THERMO_PINK if panel.cast_energy == "ellie" else (120, 40, 80)
        for line in textwrap.wrap(panel.cast_line, width=wrap_w):
            draw.text((24, y), line, fill=cast_color, font=_font(10, True))
            y += 14
        y += 6

    # Equation box
    eq_y = min(y + 8, 500)
    eq_fill = (
        (255, 235, 242) if panel.cast_energy == "ammo"
        else (255, 238, 248) if panel.cast_energy == "ellie"
        else LIGHT_BLUE
    )
    draw.rounded_rectangle((24, eq_y, w - 24, eq_y + 36), radius=6, fill=eq_fill, outline=border, width=1)
    draw.text((36, eq_y + 10), panel.equation, fill=BLACK, font=_font(11, True))

    # Callout — cast tint on energy panels
    callout_fill = (255, 240, 245) if cast_forward else (255, 248, 220)
    callout_border = border if cast_forward else ORANGE
    draw.rounded_rectangle((24, h - 120, 240, h - 78), radius=10, fill=callout_fill, outline=callout_border, width=2)
    for i, line in enumerate(textwrap.wrap(panel.callout, width=24)):
        draw.text((36, h - 112 + i * 14), line, fill=BLACK, font=_font(10, True))

    # FIG B — legend / scientist group
    fig_b = (w - 130, h - 150, w - 24, h - 78)
    draw.text((w - 128, h - 164), panel.fig_b_label, fill=BLUE, font=_font(8))
    draw_fig_b(draw, fig_b, panel.fig_b_kind, panel.fig_b_label)

    # Footer
    draw.rectangle((0, h - 36, w, h), fill=NAVY)
    wc = word_count(panel)
    tag = " · ENERGY" if cast_forward else " · COVER" if art_forward else ""
    footer = f"Zachary Geurts MCSE+I · AMOURANTH FOREVER · {wc} words{tag}"
    draw.text((16, h - 26), footer, fill=WHITE, font=_font(9))

    draw.rectangle((4, 4, w - 4, h - 4), outline=border, width=2 if cast_forward else 1)
    return img


def panels() -> list[Panel]:
    """All stack panels — FIG A engine, FIG B legend, cast lines where applicable."""
    P = Panel
    return [
        # getting_started
        P("wiki/start/getting_started/01_amouranth.png", 31, "FIRST BOOT", "Getting Started · ./linux.sh",
          "FIG A · Clone", "clone",
          ["Issue 31 recruits builders: clone AMOURANTHRTX, chmod +x linux.sh, run. Splash aos_load proves the pipeline; taskbar wallpaper confirms AmouranthOS chrome on guest RAM.",
           "Requirements: Linux, Vulkan 1.4+ GPU, C++23, SDL3 via linux.sh. Field Die default; ELLIE logs FPS and VRAM on first frame."],
          "git clone → ./linux.sh → ./linux.sh run", "FIG B · Golden Era", "dos",
          "SPLASH FIRST. PANIC NEVER.", AMMO_CAST),
        P("wiki/start/getting_started/02_newbie.png", 32, "SCARED NEWBIE", "Build Panic · Issue 32",
          "FIG A · Deps", "chart",
          ["Every MCSE+I stared at a black window once. Issue 32 honors first-build panic: missing SDL3, wrong Vulkan SDK, stale .spv.",
           "Fix: re-run linux.sh, check layers, read ELLIE stderr. Black HUD often means layout version or missing dos image."],
          "./linux.sh --help · clean rebuild", "FIG B · NG '97", "dave",
          "DEPS FIRST. BLAME LATER."),
        P("wiki/start/getting_started/03_ellie.png", 33, "HEADLESS CHEER", "Captain Ellie · Issue 33",
          "FIG A · CI Log", "chart",
          ["Captain Ellie runs HEADLESS=1 batches at 3 AM — same hard numbers as the professors. ELLIE categories: FPS, GPU ms, VRAM, thermo, bus diffs.",
           "AMOURANTHRTX_MAX_FRAMES=N gives bounded CI exit. Exit codes beat wallpaper when FieldLayout bumps."],
          "HEADLESS=1 · MAX_FRAMES=N · exit_code ≠ 0", "FIG B · Grok Bus", "grok",
          "HARD GREP. CLEAN EXIT.", ELLIE_CAST),
        # glossary
        P("wiki/start/glossary/01_professor.png", 34, "PROFESSOR DICT", "Core Terms · Issue 34",
          "FIG A · Terms", "license",
          ["Issue 34 is the sober dictionary: Field Die, data_bus, FCC, fabric trio, thermo accountant. Landauer framing — entropy in the log.",
           "Beginner runs it. Intermediate maps it. Expert cites Pipeline.hpp and FieldLayer.hpp."],
          "Field Die = GPU x86 + guest RAM", "FIG B · Scientists", "scientists",
          "SOBER WORDS. HONEST UNITS."),
        P("wiki/start/glossary/02_ellie.png", 35, "ELLIE READS TERMS", "Glossary · Issue 35",
          "FIG A · Log", "log",
          ["Ellie reads glossary aloud in ELLIE logs: aos_load, x86.comp default, CANVAS.comp swipe, rtx() singleton.",
           "When OCR on a cover disagrees with ON_IMAGE_TEXT.md, markdown wins. Regenerate art to match field truth."],
          "Classic ∪ X86Fields = one rtx()", "FIG B · CHIPS", "chips",
          "GREP THE GLOSSARY. SHIP SMARTER.", ELLIE_CAST),
        P("wiki/start/glossary/03_amouranth.png", 36, "BIG GRIN POINTER", "Ammo Points · Issue 36",
          "FIG A · License", "license",
          ["Ammo points at recruitment terms: one canvas, Field Die default, GPL free, 3% commercial, AMOURANTH FOREVER loud with physics units.",
           "Memoriam entries live in Legends.md and Memoriums.md. Covers pack issues; paragraphs live in wiki tiers."],
          "Free = GPL v3+ · Commercial = 3%", "FIG B · NG '97", "dave",
          "AMOURANTH POINTS. SOBER DEFINITIONS.", AMMO_CAST),
        # build_and_run
        P("wiki/start/build_and_run/01_temple.png", 64, "WATER TEMPLE", "Tide Temple Build · Issue 64",
          "FIG A · CMake", "temple",
          ["Issue 64 is the Tide Temple ritual: CMake, C++23, SDL3, Vulkan 1.4+. Every linux.sh banner is a compile hymn.",
           "Binary lands in build/bin/Linux/AMOURANTHRTX. Demos/ folder holds prebuilts if you skip compile."],
          "./linux.sh · ./linux.sh run", "FIG B · Builders", "temple",
          "BUILD CLEAN. SHIP HONEST."),
        P("wiki/start/build_and_run/02_amouranth.png", 65, "LINUX.SH RITUAL", "Ammo Runs Script · Issue 65",
          "FIG A · linux.sh", "clone",
          ["Issue 65: Ammo points at ./linux.sh like a magazine exclusive. Cowgirl emblem meets field operations console.",
           "Water Temple edition banners in ocean colors. Windows: windows.ps1 mirrors targets."],
          "build/bin/Linux/AMOURANTHRTX", "FIG B · Golden Era", "dos",
          "SCRIPT FIRST. BINARY SECOND.", AMMO_CAST),
        P("wiki/start/build_and_run/03_professor.png", 66, "CMAKE SOBER", "Ship Binaries · Issue 66",
          "FIG A · Cache", "chips",
          ["Issue 66: professor with CMake sobriety — pipeline cache, dos image embed, CI grep gates.",
           "Parallel build races on dos_slice_embed are fixed upstream. Grep STATUS before you celebrate."],
          "CMake · C++23 · vulkan_compute.cache", "FIG B · Scientists", "scientists",
          "BINARIES SHIP. EXCUSES DON'T."),
        # architecture
        P("wiki/stack/architecture/01_professors.png", 37, "BLUEPRINT", "Host Stack · Issue 37",
          "FIG A · Host", "pipeline",
          ["Issue 37: sober blueprint — main.cpp → Navigator → RayCanvas + Pipeline + FieldLayer. Professors read headers for fun.",
           "Almost everything interesting is Pipeline::dispatch_canvas and the active .comp."],
          "host → Navigator → Pipeline", "FIG B · Khronos", "khronos",
          "SMALL HOST. FAT GPU."),
        P("wiki/stack/architecture/02_amouranth.png", 38, "LAYER COUCH", "Pipeline Stack · Issue 38",
          "FIG A · Pipeline", "pipeline",
          ["Layers stack: aos_load on x86.comp, classic shaders swipe beside. FieldLayer packs data_bus before GPU work.",
           "Glamour sells the issue; headers settle arguments. Architecture is why you grep thermo while DOS runs."],
          "dispatch_canvas = fabric → accountant → draw", "FIG B · Khronos", "khronos",
          "LAYERS STACK. BUS PACKS FIRST.", AMMO_CAST),
        P("wiki/stack/architecture/03_nerd.png", 39, "RTX() SCARED", "Hybrid Budget · Issue 39",
          "FIG A · rtx()", "die",
          ["Issue 39: pipeline nerd learns classic TLAS hybrid RT shares heartbeat with x86 compute console.",
           "F2/F3 classic only. x86 is compute field console with fabric images 8–10."],
          "rtx() singleton · tamper abort", "FIG B · Scientists", "scientists",
          "HYBRID RT. ONE THRONE."),
        # field_die
        P("wiki/stack/field_die/01_amouranth.png", 40, "DIE CONSOLE", "FieldSocket Queen · Issue 40",
          "FIG A · SSBO", "die",
          ["Field Die: 64 MiB guest RAM, VGA 0xB8000, C mirror 0x01000000. FieldSocket every dispatch.",
           "Ammo at the console proves chrome path works. F10 resets the die like you mean it."],
          "GUEST_RAM_BYTES = 64 MiB", "FIG B · Big Grin", "dos",
          "C:\\> OR BUST.", AMMO_CAST),
        P("wiki/stack/field_die/02_biggrin.png", 41, "BIG GRIN CREW", "x86 Terror · Issue 41",
          "FIG A · Registers", "die",
          ["Issue 41: Big Grin made operational — SSBO registers + RAM, FieldX86Core lineage, tamper abort xenomorph frame.",
           "Guest RAM moves without asking; you make the Big Grin face."],
          "DIE_HEADER_UINTS = 39", "FIG B · Big Grin", "dos",
          "GRIN WHEN IT ANSWERS."),
        P("wiki/stack/field_die/03_professor.png", 42, "SSBO MAP", "Sober Layout · Issue 42",
          "FIG A · Map", "die",
          ["Professor maps GDT/IDT/TLB in die header. No sitcom mad science — layout version gates compatibility.",
           "FieldPlatform.hpp is the map you cite in Expert tier."],
          "FIELD_LAYOUT_VERSION = 5", "FIG B · Scientists", "scientists",
          "MAP FIRST. PANIC NEVER."),
        # data_bus
        P("wiki/stack/data_bus/01_ellie.png", 43, "BUS OPERATOR", "Rosa's Nervous System · Issue 43",
          "FIG A · Bus", "bus",
          ["data_bus[64] is telemetry spine — not full RAM DMA cosplay. Slot 42 tells x86.comp desktop vs console shell.",
           "Captain Ellie operates the wheel: competent, never -1."],
          "data_bus[42] · AmmoOS flags", "FIG B · Rosa", "rosa",
          "BUS PACKS. HUMANS STEER.", ELLIE_CAST),
        P("wiki/stack/data_bus/02_techs.png", 44, "TECH PAIR 64", "Registry Map · Issue 44",
          "FIG A · Slots", "bus",
          ["Two techs map 64 slots: registry, VGA, FAT, input ranges. Gil Kane hardware clarity on the panel.",
           "packToDataBus mirrors host state every frame."],
          "slots 0–63 · version gate", "FIG B · Scientists", "scientists",
          "64 SLOTS. ONE SPINE."),
        P("wiki/stack/data_bus/03_amouranth.png", 45, "TELEMETRY QUEEN", "Glamour Spine · Issue 45",
          "FIG A · Pack", "bus",
          ["Amouranth on the telemetry spine — magazine-grade observability. packToDataBus + address_bus truth.",
           "Rose-gold presentation sells the issue; numbers stay professor-sober."],
          "packToDataBus(ram)", "FIG B · NG '97", "dave",
          "AMOURANTH ON SPINE. NUMBERS HONEST.", AMMO_CAST),
        # ammoos
        P("wiki/stack/ammoos/01_amouranth.png", 46, "START MENU", "AmouranthOS Boot · Issue 46",
          "FIG A · Start", "pipeline",
          ["AmouranthOS chrome: taskbar, wallpaper, Start menu over guest VGA. FieldAmouranthOs::boot seeds chrome RAM.",
           "Bindings 11–14: portrait, wallpaper, icons, RTX font SDF."],
          "FieldAmouranthOs::boot()", "FIG B · MS-DOS", "dos",
          "START TRUE. CHROME LIVE.", AMMO_CAST),
        P("wiki/stack/ammoos/02_ellie.png", 47, "DESKTOP ADMIN", "Texture Sync · Issue 47",
          "FIG A · Desktop", "fabric",
          ["Ellie administers sync_aos_textures and emu gating — desktop is not a tick storm.",
           "Captain Ellie administers sync; grep texture sync before you blame the emblem."],
          "sync_aos_textures() · emu gating", "FIG B · Golden Era", "dos",
          "SYNC FIRST. TICK SMART.", ELLIE_CAST),
        P("wiki/stack/ammoos/03_dosfan.png", 48, "COMMAND.COM", "RTX-DOS 7.0 · Issue 48",
          "FIG A · DOS", "clone",
          ["DOS fan meets RTX-DOS 7.0 with Issue 10 scared face. COMMAND.COM culture on the die.",
           "Shutdown overlay via FieldAmouranthExitConfirm."],
          "RTX-DOS 7.0 · COMMAND.COM", "FIG B · MS-DOS", "dos",
          "C:\\> CULTURE. RTX CHROME."),
        # chips
        P("wiki/stack/chips/01_gamers.png", 49, "CART GAMERS", "Emulator Crew · Issue 49",
          "FIG A · Carts", "chips",
          ["NES, SNES, Genesis, SMS, Atari 2600 — tick when ProgramsCanvasReady and emuAdvancesFrames allow.",
           "Guest RAM framebuffer truth from Start to die."],
          "CHIPS/ · 75 headers", "FIG B · Gamers", "gamers",
          "INSERT. TICK. PLAY."),
        P("wiki/stack/chips/02_professor.png", 50, "6502 SOBER", "Silicon Religion · Issue 50",
          "FIG A · 6502", "chips",
          ["75 header-only files under Navigator/engine/CHIPS/. Zero DLL cosplay.",
           "6502, Z80, 2C02, YM2612 — professor sobriety wins the map."],
          "75 headers · no DLL", "FIG B · Scientists", "scientists",
          "HEADERS ONLY. SILICON HONEST."),
        P("wiki/stack/chips/03_amouranth.png", 51, "CARTRIDGE INSERT", "FieldAmmo Path · Issue 51",
          "FIG A · Insert", "chips",
          ["Ammo proves cartridge insert path: FieldAmmo* AppId dispatch from Start menu to guest RAM.",
           "Amouranth on the cover; sober on the framebuffer bytes."],
          "FieldAmmoNes · AppId", "FIG B · Gamers", "gamers",
          "INSERT PROOF. PIXELS TRUE.", AMMO_CAST),
        # canvas_shaders
        P("wiki/stack/canvas_shaders/01_amouranth.png", 52, "SHADER ARTIST", "CANVAS.comp · Issue 52",
          "FIG A · Canvas", "fabric",
          ["One file rules: CANVAS.comp / Amouranth.comp with push constants for visuals, input, audio back-channel.",
           "Inigo SDF canon on classic path; Field Die default on index 0."],
          "CANVAS.comp → .spv hot-swap", "FIG B · Inigo", "inigo",
          "ONE FILE. WHOLE WORLD.", AMMO_CAST),
        P("wiki/stack/canvas_shaders/02_ellie.png", 53, "HOTSWAP ELLIE", "aos_load → x86 · Issue 53",
          "FIG A · Hotswap", "pipeline",
          ["Ellie watches hotswap like launch director: aos_load splash → background x86 compile → ProgramsCanvasReady.",
           "Pipeline cache at assets/cache/vulkan_compute.cache."],
          "aos_load → x86 background", "FIG B · Scientists", "scientists",
          "SPLASH THEN SWAP.", ELLIE_CAST),
        P("wiki/stack/canvas_shaders/03_split.png", 54, "SPLIT NERD", "Two Canvas Kinds · Issue 54",
          "FIG A · Split", "pipeline",
          ["X86Fields vs Classic share fabric + accountant. field_descriptor_layout vs classic — Steve Ditko anxiety.",
           "Same rtx() throne; different push blocks."],
          "X86Fields · Classic", "FIG B · Scientists", "scientists",
          "TWO KINDS. ONE FABRIC."),
        # field_fabric
        P("wiki/physics/field_fabric/01_physicists.png", 55, "PHI THERMO FLOW", "Fabric Trio · Issue 55",
          "FIG A · Fabric", "fabric",
          ["Three GPU images evolve each frame: Phi potential, Thermo heat/entropy, Flow velocity. Poop repo vision operational.",
           "FCC knobs: TimeScale, ThermoAlpha, WaveSpeed, GateFidelity, EntropyFloor."],
          "Phi · Thermo · Flow", "FIG B · Scientists", "scientists",
          "THREE IMAGES. ONE WEAVE."),
        P("wiki/physics/field_fabric/02_amouranth.png", 56, "SPIRAL AMMO", "Propalactic Fields · Issue 56",
          "FIG A · Spiral", "fabric",
          ["Ammo on the spirals — propalactic fields deserve magazine composition. Mouse probe injects heat/vortex/phase.",
           "CFL guard prevents NaN on resolution changes."],
          "PropalacticScale · InjectStrength", "FIG B · Scientists", "scientists",
          "ROSE FIELD. SOBER CFL.", AMMO_CAST),
        P("wiki/physics/field_fabric/03_professor.png", 57, "LANDAUER BRIDGE", "hardwareFabric · Issue 57",
          "FIG A · Bridge", "fabric",
          ["updateHardwareFromAnalogFields() → rtx().hardwareFabric clocks from fabric aggregates.",
           "Irreversibility is a line item, not a vibe."],
          "hardwareFabric bridge", "FIG B · Scientists", "scientists",
          "ENTROPY RECEIPT. NO VIBES."),
        # thermo_accountant
        P("wiki/physics/thermo_accountant/01_professor.png", 58, "ENTROPY SOBER", "Receipt Printer · Issue 58",
          "FIG A · Accountant", "chart",
          ["Phase 1 thermodynamic accountant on binding 2 every dispatch. entropyThisFrame, maint cost, free energy.",
           "Professor sober — Landauer would ask for the log file."],
          "binding 2 · entropy SSBO", "FIG B · Scientists", "scientists",
          "RECEIPT EVERY FRAME."),
        P("wiki/physics/thermo_accountant/02_ellie.png", 59, "CAPTAIN TELEMETRY", "THERMO_PINK · Issue 59",
          "FIG A · Thermo", "chart",
          ["Captain Ellie reads bus mirror slots 24–28 at 3 AM. THERMO_PINK categories in ELLIE logs.",
           "THERMO_PINK logs; same numbers professors cite in Landauer tier."],
          "data_bus[24..28] mirror", "FIG B · Scientists", "scientists",
          "PINK LOGS. HARD NUMBERS.", ELLIE_CAST),
        P("wiki/physics/thermo_accountant/03_ops.png", 60, "MAINT COST", "F4 Honesty · Issue 60",
          "FIG A · Maint", "chart",
          ["F4 turns maintenance cost honest. hostHeat Landauer metaphor hurts when accumulation is heavy.",
           "Ops scared face is feature, not bug."],
          "prevMaintCost · F4", "FIG B · Scientists", "scientists",
          "HONEST F4. NO MYSTERY."),
        # observability
        P("wiki/physics/observability/01_ellie.png", 61, "HAWK-EYE GREP", "Observability · Issue 61",
          "FIG A · Log", "chart",
          ["Birds watch from above — observability is hawk-eye discipline: ELLIE categories, file:line, Captain status block every ~5 s.",
           "grep STATUS|entropy|Boundary — teach a friend the ritual."],
          "grep STATUS|THERMO|VRAM", "FIG B · Scientists", "scientists",
          "HAWK-EYE GREP. SHIP CLEAN.", ELLIE_CAST),
        P("wiki/physics/observability/02_amouranth.png", 62, "STATUS BLOCK", "Ammo Telemetry · Issue 62",
          "FIG A · FPS", "chart",
          ["Status block glamour: FPS, GPU ms, VRAM, thermo in chrome-adjacent presentation.",
           "FieldRuntimeInfo + ELLIE stderr mirror for CI."],
          "status = f(bus, accountant, runtime)", "FIG B · NG '97", "dave",
          "AMOURANTH TELEMETRY. SAME NUMBERS.", AMMO_CAST),
        P("wiki/physics/observability/03_ci.png", 63, "HEADLESS CI", "Batch at Dawn · Issue 63",
          "FIG A · CI", "vram",
          ["HEADLESS=1 + MAX_FRAMES=N + RTX_PROBES=1 for batch dawn runs. Nerd sober on exit codes.",
           "Pipeline cache skipped if hotswap still running at exit."],
          "HEADLESS=1 · MAX_FRAMES=N", "FIG B · Scientists", "scientists",
          "DAWN BATCH. CLEAN EXIT."),
    ]


def _with_cast_energy(plist: list[Panel]) -> list[Panel]:
    out: list[Panel] = []
    for p in plist:
        if p.cast_line == AMMO_CAST:
            ce = "ammo"
        elif p.cast_line == ELLIE_CAST:
            ce = "ellie"
        elif p.cast_energy:
            ce = p.cast_energy
        else:
            ce = ""  # cast portraits only on ammo/ellie panels — not all at once
        out.append(replace(p, cast_energy=ce))
    return out


def heroes() -> list[Panel]:
    P = Panel
    return [
        P("heroes/main_hero_amouranthrtx.png", 28, "AMOURANTHRTX", "Tide Temple · Issue 28",
          "FIG A · rtx()", "die",
          ["AMOURANTHRTX is the Vulkan field computer: one canvas, Field Die default, thermo accountant every dispatch.",
           "Amouranth age 32 leads rose-gold recruitment — horses on the range, birds above the bus. Clone, ./linux.sh run, watch aos_load prove the pipeline."],
          "FieldComputer = Host + SSBO + dispatch", "FIG B · Jim Lee", "dave",
          "AMOURANTH LEADS. ONE CANVAS.", AMMO_CAST, "ammo"),
        P("heroes/main_hero_field_die.png", 29, "THE FIELD DIE", "Big Grin · Issue 29",
          "FIG A · SSBO", "die",
          ["Guest RAM on GPU. C:\\> inside Vulkan. Big Grin when the console answers — terror and triumph in one issue.",
           "FieldSocket every dispatch. Tamper abort keeps the xenomorph honest."],
          "x86.comp + 64 MiB die", "FIG B · Kirby", "dos",
          "GRIN WHEN IT BOOTS."),
        P("heroes/main_hero_friends.png", 30, "AMOURANTH FOREVER", "Friends · Fabric · Issue 30",
          "FIG A · Bus", "bus",
          ["Issue 30 — Amouranth rose-gold on the emblem, Captain Ellie THERMO_PINK on grep. Horses, birds, Big Grin, Friends.",
           "Phi · Thermo · Flow fabrics cross-couple. Numbers stay honest. Never -1."],
          "God = 1D · BusSlots = 64", "FIG B · Rosa", "rosa",
          "AMOURANTH FOREVER. FRIENDS SHIP.", "", "duo"),
    ]


def main() -> None:
    raise SystemExit(
        "gen_wiki_panels.py is DISABLED — it overwrote source art with PIL grid composites. "
        "Edit images/wiki/** and images/heroes/** directly. Use gen_wiki_markdown.py to sync pages."
    )
    count = 0
    all_panels = _with_cast_energy(panels()) + _with_cast_energy(heroes())
    for panel in all_panels:
        out = IMAGES / panel.rel_path
        out.parent.mkdir(parents=True, exist_ok=True)
        is_hero = panel.rel_path.startswith("heroes/")
        img_out = render_hero(panel) if is_hero else render_panel(panel)
        img_out.save(out, "PNG", optimize=True)
        count += 1
        print(f"wrote {panel.rel_path} (issue {panel.issue}, {word_count(panel)} words)")
    print(f"\nRegenerated {count} panels under {IMAGES}")


if __name__ == "__main__":
    main()