"""Render PNGs for the 3 visual checklist extras:
1. 3'x5' Normal Horizontal Flag (1800x1080)
2. Complimentary Free Printing Service Voucher (1700x1100)
3. 5"x7" Greeting Card Front Cover (1400x1960)
"""

import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THUMBS_DIR = os.path.join(ROOT, "web-thumbs")
os.makedirs(THUMBS_DIR, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from generate_print_assets import (
    ESPRESSO,
    CHARCOAL,
    GOLD,
    GOLD_BRIGHT,
    GOLD_DARK,
    CHAMPAGNE,
    PARCHMENT,
    fit_font,
    fit_multiline,
    full_bleed_background,
    draw_ornate_frame,
    draw_metallic_gold_text,
    draw_wordmark_lockup,
    paste_logo,
    load_assets,
)


def make_thumb(png_path: str, thumb_name: str, max_dim: int = 480) -> None:
    im = Image.open(png_path).convert("RGB")
    im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    im.save(os.path.join(THUMBS_DIR, thumb_name), "WEBP", quality=82, method=6)


def render_normal_flag(assets: dict) -> str:
    W, H = 1800, 1080
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.48)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=12)

    paste_logo(im, assets["seal_path"], 350, H // 2, 430, circle=True)

    cx = 1170
    col_w = 1040
    draw_wordmark_lockup(im, cx, 290, scale=0.86, show_subtitle=True, max_w=col_w)
    draw = ImageDraw.Draw(im)
    draw.line([(cx - 420, 430), (cx + 420, 430)], fill=GOLD_DARK, width=2)

    tag = "Discover something worth keeping."
    draw.text((cx, 515), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", col_w, 54), anchor="mm")

    pillars = "STYLE & SPARKLE  •  HOME & HERITAGE  •  RARE FINDS"
    draw.text((cx, 635), pillars, fill=GOLD_BRIGHT, font=fit_font(draw, pillars, "sans_b", col_w, 28), anchor="mm")

    info = "127 E. Maple St., Gladwin, MI 48624  •  Mon–Sat 11 AM–5 PM  •  989-256-3040"
    draw_metallic_gold_text(im, (cx, 775), info, fit_font(draw, info, "sans_b", col_w, 26), anchor="mm", shadow_offset=2, glow_radius=4)

    out = os.path.join(ROOT, "06-signage-and-banners", "flag-normal-horizontal.png")
    im.save(out, "PNG", dpi=(150, 150))
    make_thumb(out, "flag-normal-horizontal.webp")
    return out


def render_free_printing_voucher(assets: dict) -> str:
    W, H = 1700, 1100
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.58)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=12)

    draw_metallic_gold_text(im, (W // 2, 130), "CHILLVIBEZ STUDIOS  •  CLIENT PERK", fit_font(draw, "CHILLVIBEZ STUDIOS  •  CLIENT PERK", "sans_b", W - 200, 26), anchor="mm", shadow_offset=2, glow_radius=4)
    draw = ImageDraw.Draw(im)
    draw_metallic_gold_text(im, (W // 2, 235), "PRINTING SERVICE — FREE", fit_font(draw, "PRINTING SERVICE — FREE", "roman", W - 180, 74), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    sub = "Complimentary Starter Print Package for The Golden Tree — Antiques & Resale Gallery"
    draw.text((W // 2, 325), sub, fill=PARCHMENT, font=fit_font(draw, sub, "italic", W - 180, 36), anchor="mm")

    draw.rectangle([160, 395, W - 160, 825], fill=(24, 19, 15), outline=GOLD, width=3)
    body = (
        "INCLUDES INITIAL PRINT RUN AT NO COST ($0.00):\n\n"
        "•  Digital & Service Hours Flyers (8.5\" × 11\")\n"
        "•  Business Cards & Collector's Loyalty Punch Cards\n"
        "•  Checkout Review Bag Stuffers & Printable Inventory Tags\n"
        "•  Consignment Intake Packets & Vendor Booth Rules Sheets"
    )
    draw.multiline_text((W // 2, 610), body, fill=CHAMPAGNE, font=fit_multiline(draw, body, "sans", W - 400, 28), anchor="mm", align="center")

    draw.text((W // 2, 915), "Prepared by ChillVibez Studios (Ethan Bonser)  •  Gladwin, MI 48624", fill=GOLD_BRIGHT, font=fit_font(draw, "Prepared by ChillVibez Studios (Ethan Bonser)  •  Gladwin, MI 48624", "sans_b", W - 200, 26), anchor="mm")
    draw.text((W // 2, 975), "Value: Included Free with Brand & Digital Suite", fill=PARCHMENT, font=fit_font(draw, "Value: Included Free with Brand & Digital Suite", "italic", W - 200, 30), anchor="mm")

    out = os.path.join(ROOT, "05_Store_Addons_and_Pitch", "free-printing-service-voucher.png")
    im.save(out, "PNG", dpi=(200, 200))
    make_thumb(out, "free-printing-service-voucher.webp")
    return out


def render_greeting_card_front(assets: dict) -> str:
    W, H = 1400, 1960
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.45)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=14)

    paste_logo(im, assets["seal_path"], W // 2, 420, 380, circle=True)
    draw_wordmark_lockup(im, W // 2, 960, scale=0.92, show_subtitle=True, max_w=W - 180)
    draw = ImageDraw.Draw(im)
    draw.line([(240, 1140), (W - 240, 1140)], fill=GOLD_DARK, width=2)
    tag = "Discover something worth keeping."
    draw.text((W // 2, 1245), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", W - 180, 58), anchor="mm")
    sub = "With Warmest Wishes from Gladwin's Antiques & Resale Gallery"
    draw.text((W // 2, 1345), sub, fill=CHAMPAGNE, font=fit_font(draw, sub, "serif", W - 180, 30), anchor="mm")
    loc = "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040"
    draw.text((W // 2, 1785), loc, fill=GOLD_BRIGHT, font=fit_font(draw, loc, "sans_b", W - 180, 28), anchor="mm")

    out = os.path.join(ROOT, "05_Store_Addons_and_Pitch", "greeting-card-front.png")
    im.save(out, "PNG", dpi=(280, 280))
    make_thumb(out, "greeting-card-front.webp")
    return out


def main() -> None:
    assets = load_assets()
    for fn in [render_normal_flag, render_free_printing_voucher, render_greeting_card_front]:
        print("Rendered:", fn(assets))


if __name__ == "__main__":
    main()
