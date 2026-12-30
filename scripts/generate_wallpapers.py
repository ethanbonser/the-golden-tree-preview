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
    hero = assets["hero"].convert("RGB")
    # Fit full hero (full golden tree + exact wordmark) cleanly in the upper 78% without cropping the tree or logo
    target_w = min(W - 360, int((H * 0.74) * hero.width / hero.height))
    target_h = int(target_w * hero.height / hero.width)
    resized = hero.resize((target_w, target_h), Image.Resampling.LANCZOS)
    hx = (W - target_w) // 2
    hy = 95
    im.paste(resized, (hx, hy))
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=54, gap=20)

    tag = "Discover something worth keeping."
    draw.text((W // 2, hy + target_h + 115), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 600, 86), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040"
    draw.text((W // 2, H - 140), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 600, 38), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-pc-golden-tree-4k.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-pc-golden-tree.webp")
    return out


def render_pc_seal(assets: dict) -> str:
    W, H = 3840, 2160
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.22)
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
    hero = assets["hero"].convert("RGB")
    target_w = W - 130
    target_h = int(target_w * hero.height / hero.width)
    resized = hero.resize((target_w, target_h), Image.Resampling.LANCZOS)
    hx = (W - target_w) // 2
    hy = int(H * 0.34)
    im.paste(resized, (hx, hy))
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=14)

    draw.line([(220, hy + target_h + 75), (W - 220, hy + target_h + 75)], fill=GOLD_DARK, width=2)
    tag = "Discover something worth keeping."
    draw.text((W // 2, hy + target_h + 150), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 180, 56), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624"
    draw.text((W // 2, H - 220), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 180, 32), anchor="mm")

    out = os.path.join(OUT_DIR, "wallpaper-mobile-golden-tree.png")
    im.save(out, "PNG", optimize=True)
    make_thumb(out, "wallpaper-mobile-golden-tree.webp")
    return out


def render_mobile_crest(assets: dict) -> str:
    W, H = 1290, 2796
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.25)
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
