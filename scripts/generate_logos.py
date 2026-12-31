"""Render all three 1024x1024 Golden Tree logo marks matching the sunlit golden oak poster."""

import math
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "01-brand-assets")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from generate_print_assets import (
    CHAMPAGNE,
    GOLD,
    GOLD_BRIGHT,
    GOLD_DARK,
    PARCHMENT,
    fit_font,
    font,
)

FOREST_BG = (10, 36, 22)      # #0A2416
FOREST_MID = (15, 45, 29)     # #0F2D1D
FOREST_LIGHT = (21, 59, 39)   # #153B27


def _load_hero() -> Image.Image:
    return Image.open(os.path.join(OUT_DIR, "golden-tree-hero.png")).convert("RGBA")


def _fit_hero_masked(size: tuple[int, int], hero: Image.Image, pad_x: int = 0) -> Image.Image:
    """Scale golden-tree-hero cleanly inside target width without cropping tree or wordmark."""
    tw, th = size
    usable_w = tw - pad_x * 2
    scale = usable_w / hero.width
    nw = usable_w
    nh = int(hero.height * scale)
    if nh > th:
        scale = th / hero.height
        nh = th
        nw = int(hero.width * scale)
    return hero.resize((nw, nh), Image.Resampling.LANCZOS)


def _draw_radial_bg(size: int) -> Image.Image:
    im = Image.new("RGB", (size, size), FOREST_BG)
    cx, cy = size // 2, int(size * 0.44)
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    max_r = int(size * 0.52)
    for r in range(max_r, 0, -8):
        t = 1.0 - (r / max_r)
        alpha = int(115 * (t ** 1.6))
        gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 84, 48, alpha))
    return Image.alpha_composite(im.convert("RGBA"), glow).convert("RGB")


def render_circular_seal(hero: Image.Image) -> str:
    S = 1024
    im = _draw_radial_bg(S).convert("RGBA")
    draw = ImageDraw.Draw(im)

    # Outer & inner circular forest-emerald medallion
    cx, cy = S // 2, S // 2
    r_outer = 472
    r_inner = 428
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=FOREST_MID, outline=GOLD, width=8)
    draw.ellipse([cx - (r_outer - 14), cy - (r_outer - 14), cx + (r_outer - 14), cy + (r_outer - 14)], outline=GOLD_DARK, width=3)

    # Beaded ring between outer and inner circles
    r_bead = 448
    for deg in range(0, 360, 6):
        rad = math.radians(deg)
        bx = cx + int(r_bead * math.cos(rad))
        by = cy + int(r_bead * math.sin(rad))
        br = 5 if deg % 30 == 0 else 3
        col = GOLD_BRIGHT if deg % 30 == 0 else GOLD
        draw.ellipse([bx - br, by - br, bx + br, by + br], fill=col)

    # Inner clipped medallion with full sunlit golden tree + exact wordmark
    medallion = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    md_bg = Image.new("RGBA", (S, S), FOREST_BG + (255,))
    resized = _fit_hero_masked((780, 520), hero)
    hx = cx - resized.width // 2
    hy = cy - resized.height // 2 - 42
    md_bg.paste(resized, (hx, hy), resized)

    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=255)
    im.paste(md_bg, (0, 0), mask)

    draw = ImageDraw.Draw(im)
    draw.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], outline=GOLD_BRIGHT, width=5)

    # Tagline & Gladwin address cleanly inside lower medallion
    tag = "Discover something worth keeping."
    f_tag = fit_font(draw, tag, "italic", 560, 34)
    draw.text((cx, cy + 252), tag, fill=PARCHMENT, font=f_tag, anchor="mm")

    draw.line([(cx - 190, cy + 286), (cx + 190, cy + 286)], fill=GOLD_DARK, width=2)
    loc = "127 E. MAPLE ST.  •  GLADWIN, MI"
    f_loc = fit_font(draw, loc, "sans_b", 520, 22)
    draw.text((cx, cy + 318), loc, fill=GOLD_BRIGHT, font=f_loc, anchor="mm")

    phone = "989-256-3040"
    f_ph = fit_font(draw, phone, "sans_b", 320, 20)
    draw.text((cx, cy + 350), phone, fill=CHAMPAGNE, font=f_ph, anchor="mm")

    out = os.path.join(OUT_DIR, "logo-circular-seal.png")
    im.convert("RGB").save(out, "PNG", optimize=True)
    return out


def render_heritage_crest(hero: Image.Image) -> str:
    S = 1024
    im = _draw_radial_bg(S).convert("RGBA")
    cx = S // 2

    # Ornate arched heritage crest shield polygon
    crest_pts = [
        (cx, 54),
        (890, 128),
        (916, 175),
        (916, 620),
        (865, 765),
        (cx, 964),
        (159, 765),
        (108, 620),
        (108, 175),
        (134, 128),
    ]
    inner_pts = [
        (cx, 78),
        (870, 146),
        (892, 186),
        (892, 612),
        (845, 748),
        (cx, 936),
        (179, 748),
        (132, 612),
        (132, 186),
        (154, 146),
    ]

    # Mask inner crest for full golden tree + wordmark
    crest_fill = Image.new("RGBA", (S, S), FOREST_BG + (255,))
    resized = _fit_hero_masked((730, 500), hero)
    hx = cx - resized.width // 2
    hy = 188
    crest_fill.paste(resized, (hx, hy), resized)

    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).polygon(inner_pts, fill=255)
    im.paste(crest_fill, (0, 0), mask)

    draw = ImageDraw.Draw(im)
    draw.polygon(crest_pts, outline=GOLD, width=8)
    draw.polygon(inner_pts, outline=GOLD_BRIGHT, width=3)

    # Top & bottom diamond ornaments
    for px, py in [(cx, 54), (cx, 964), (108, 395), (916, 395)]:
        d = 12
        draw.polygon([(px, py - d), (px + d, py), (px, py + d), (px - d, py)], fill=GOLD_BRIGHT, outline=GOLD_DARK)

    # Text below the tree+wordmark inside crest
    y_after = hy + resized.height + 34
    tag = "Discover something worth keeping."
    draw.text((cx, y_after), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", 620, 34), anchor="mm")
    draw.line([(cx - 210, y_after + 34), (cx + 210, y_after + 34)], fill=GOLD_DARK, width=2)
    loc = "GLADWIN, MICHIGAN  •  EST. 2026"
    draw.text((cx, y_after + 66), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", 520, 22), anchor="mm")
    addr = "127 E. Maple St.  •  989-256-3040"
    draw.text((cx, y_after + 102), addr, fill=CHAMPAGNE, font=fit_font(draw, addr, "serif", 480, 22), anchor="mm")

    out = os.path.join(OUT_DIR, "logo-crest-badge.png")
    im.convert("RGB").save(out, "PNG", optimize=True)
    return out


def render_gallery_plaque(hero: Image.Image) -> str:
    """Square/octagonal sunlit gallery plaque edition (replaces dark midnight-blue crest)."""
    S = 1024
    im = _draw_radial_bg(S).convert("RGBA")
    draw = ImageDraw.Draw(im)

    pad = 58
    chamfer = 56
    outer_pts = [
        (pad + chamfer, pad), (S - pad - chamfer, pad),
        (S - pad, pad + chamfer), (S - pad, S - pad - chamfer),
        (S - pad - chamfer, S - pad), (pad + chamfer, S - pad),
        (pad, S - pad - chamfer), (pad, pad + chamfer),
    ]
    p2 = pad + 18
    c2 = chamfer - 6
    inner_pts = [
        (p2 + c2, p2), (S - p2 - c2, p2),
        (S - p2, p2 + c2), (S - p2, S - p2 - c2),
        (S - p2 - c2, S - p2), (p2 + c2, S - p2),
        (p2, S - p2 - c2), (p2, p2 + c2),
    ]

    plaque_fill = Image.new("RGBA", (S, S), FOREST_MID + (255,))
    resized = _fit_hero_masked((S - 180, 560), hero)
    hx = (S - resized.width) // 2
    hy = 126
    plaque_fill.paste(resized, (hx, hy), resized)

    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).polygon(inner_pts, fill=255)
    im.paste(plaque_fill, (0, 0), mask)

    draw = ImageDraw.Draw(im)
    draw.polygon(outer_pts, outline=GOLD, width=7)
    draw.polygon(inner_pts, outline=GOLD_BRIGHT, width=3)

    for px, py in outer_pts:
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=GOLD_BRIGHT, outline=GOLD_DARK)

    y_after = hy + resized.height + 44
    pillars = "STYLE & SPARKLE   •   HOME & HERITAGE   •   RARE FINDS"
    draw.text((S // 2, y_after), pillars, fill=GOLD_BRIGHT, font=fit_font(draw, pillars, "sans_b", S - 200, 22), anchor="mm")
    draw.line([(180, y_after + 34), (S - 180, y_after + 34)], fill=GOLD_DARK, width=2)
    tag = "Timeless treasures. Beautiful finds. New stories."
    draw.text((S // 2, y_after + 72), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", S - 200, 34), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040"
    draw.text((S // 2, S - 122), loc, fill=CHAMPAGNE, font=fit_font(draw, loc, "sans_b", S - 200, 22), anchor="mm")

    out = os.path.join(OUT_DIR, "logo-crest-midnight-edition.png")
    im.convert("RGB").save(out, "PNG", optimize=True)
    return out


def main() -> None:
    hero = _load_hero()
    for fn in (render_circular_seal, render_heritage_crest, render_gallery_plaque):
        print("Rendered:", fn(hero))


if __name__ == "__main__":
    main()
