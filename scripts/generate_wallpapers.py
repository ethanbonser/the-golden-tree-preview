"""Render 4K PC (3840x2160) and Mobile (1290x2796) wallpapers for The Golden Tree."""

import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "06_Wallpapers")
THUMBS_DIR = os.path.join(ROOT, "web-thumbs")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(THUMBS_DIR, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from generate_print_assets import (
    ESPRESSO,
    GOLD_BRIGHT,
    GOLD_DARK,
    CHAMPAGNE,
    PARCHMENT,
    fit_font,
    full_bleed_background,
    draw_ornate_frame,
    draw_wordmark_lockup,
    paste_logo,
    load_assets,
)


def make_thumb(png_path: str, thumb_name: str, max_dim: int = 640) -> None:
    im = Image.open(png_path).convert("RGB")
    im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    im.save(os.path.join(THUMBS_DIR, thumb_name), "WEBP", quality=82, method=6)


def render_pc_wordmark(assets: dict) -> str:
    W, H = 3840, 2160
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.42)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=54, gap=20)

    draw_wordmark_lockup(im, W // 2, H // 2 + 120, scale=1.75, show_subtitle=True, max_w=W - 500)
    draw = ImageDraw.Draw(im)
    tag = "Discover something worth keeping."
    draw.text((W // 2, H // 2 + 370), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 600, 86), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040"
    draw.text((W // 2, H - 170), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 600, 38), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-pc-golden-tree-4k.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-pc-golden-tree.webp")
    return out


def render_pc_seal(assets: dict) -> str:
    W, H = 3840, 2160
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.64)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=54, gap=20)

    paste_logo(im, assets["seal_path"], W // 2, H // 2 - 70, 920, circle=True)
    draw = ImageDraw.Draw(im)
    tag = "Discover something worth keeping."
    draw.text((W // 2, H // 2 + 520), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 600, 78), anchor="mm")
    loc = "THE GOLDEN TREE  •  ANTIQUES & RESALE GALLERY  •  GLADWIN, MI"
    draw.text((W // 2, H - 170), loc, fill=CHAMPAGNE, font=fit_font(draw, loc, "sans_b", W - 600, 34), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-pc-circular-seal-4k.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-pc-circular-seal.webp")
    return out


def render_mobile_wordmark(assets: dict) -> str:
    W, H = 1290, 2796
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.45)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=14)

    # Positioned below the phone lock-screen clock area
    draw_wordmark_lockup(im, W // 2, int(H * 0.54), scale=0.98, show_subtitle=True, max_w=W - 160)
    draw = ImageDraw.Draw(im)
    draw.line([(220, int(H * 0.62)), (W - 220, int(H * 0.62))], fill=GOLD_DARK, width=2)
    tag = "Discover something worth keeping."
    draw.text((W // 2, int(H * 0.66)), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 180, 56), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624"
    draw.text((W // 2, H - 220), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 180, 32), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-mobile-golden-tree.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-mobile-golden-tree.webp")
    return out


def render_mobile_crest(assets: dict) -> str:
    W, H = 1290, 2796
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.62)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=14)

    paste_logo(im, assets["crest_path"], W // 2, int(H * 0.52), 760, circle=False)
    draw = ImageDraw.Draw(im)
    tag = "Timeless treasures. Beautiful finds. New stories."
    draw.text((W // 2, int(H * 0.72)), tag, fill=CHAMPAGNE, font=fit_font(draw, tag, "italic", W - 180, 44), anchor="mm")
    loc = "THE GOLDEN TREE  •  GLADWIN, MI"
    draw.text((W // 2, H - 220), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 180, 30), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-mobile-crest.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-mobile-crest.webp")
    return out


def main() -> None:
    assets = load_assets()
    for fn in [render_pc_wordmark, render_pc_seal, render_mobile_wordmark, render_mobile_crest]:
        p = fn(assets)
        print("Rendered:", p)


if __name__ == "__main__":
    main()
