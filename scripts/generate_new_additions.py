"""Render ONLY the new In-Store Window Cling & Local Marketing Social Template PNGs."""

import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from generate_print_assets import (
    ESPRESSO,
    CHARCOAL,
    GOLD,
    GOLD_BRIGHT,
    GOLD_DARK,
    CHAMPAGNE,
    PARCHMENT,
    font,
    fit_font,
    fit_multiline,
    full_bleed_background,
    draw_metallic_gold_text,
    draw_wordmark_lockup,
    draw_ornate_frame,
    paste_gradient_fade,
    paste_arched_photo,
    load_assets,
)


def render_window_cling(assets: dict) -> str:
    W, H = 1800, 2400
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.56)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 760), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=16)

    draw_wordmark_lockup(im, W // 2, 540, scale=1.08, show_subtitle=True, max_w=W - 180)
    draw = ImageDraw.Draw(im)
    draw.line([(260, 680), (W - 260, 680)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 745), "Discover something worth keeping.", fill=PARCHMENT, font=fit_font(draw, "Discover something worth keeping.", "italic", W - 200, 54), anchor="mm")

    draw.rectangle([160, 845, W - 160, 1525], fill=(24, 19, 15), outline=GOLD, width=4)
    draw_metallic_gold_text(im, (W // 2, 940), "STORE HOURS", fit_font(draw, "STORE HOURS", "roman", W - 400, 58), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.line([(360, 1005), (W - 360, 1005)], fill=GOLD_DARK, width=2)

    draw.text((W // 2, 1110), "Monday – Saturday", fill=GOLD_BRIGHT, font=fit_font(draw, "Monday – Saturday", "serif_b", W - 400, 56), anchor="mm")
    draw.text((W // 2, 1195), "11:00 AM – 5:00 PM", fill=PARCHMENT, font=fit_font(draw, "11:00 AM – 5:00 PM", "sans_b", W - 400, 76), anchor="mm")
    draw.text((W // 2, 1320), "Closed on Sundays", fill=CHAMPAGNE, font=fit_font(draw, "Closed on Sundays", "sans_b", W - 400, 46), anchor="mm")
    draw.text((W // 2, 1425), "Private Showings by Appointment", fill=GOLD_BRIGHT, font=fit_font(draw, "Private Showings by Appointment", "italic", W - 400, 38), anchor="mm")

    draw.rectangle([190, 1615, W - 190, 1775], fill=GOLD, outline=GOLD_BRIGHT, width=3)
    banner_txt = "CONSIGNMENT & VENDOR BOOTHS WELCOME"
    draw.text((W // 2, 1695), banner_txt, fill=ESPRESSO, font=fit_font(draw, banner_txt, "sans_b", W - 440, 44), anchor="mm")

    draw_metallic_gold_text(im, (W // 2, 1935), "989-256-3040", font(88, "roman"), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    addr = "127 E. Maple St., Gladwin, MI 48624"
    draw.text((W // 2, 2065), addr, fill=PARCHMENT, font=fit_font(draw, addr, "serif_b", W - 200, 46), anchor="mm")
    cats = "Style & Sparkle  •  Home & Heritage  •  Rare Finds"
    draw.text((W // 2, 2145), cats, fill=CHAMPAGNE, font=fit_font(draw, cats, "sans", W - 200, 34), anchor="mm")

    out = os.path.join(ROOT, "02_InStore_Checkout", "window-cling-door-decal.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_social_template(
    assets: dict,
    photo_key: str,
    badge_text: str,
    headline: str,
    caption: str,
    filename: str,
) -> str:
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.68)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=24, gap=10)

    draw_metallic_gold_text(im, (W // 2, 85), "THE GOLDEN TREE", fit_font(draw, "THE GOLDEN TREE", "roman", W - 160, 52), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 130), "ANTIQUES  &  RESALE  GALLERY", fill=CHAMPAGNE, font=font(20, "sans_b"), anchor="mm")

    draw.rectangle([200, 165, W - 200, 222], fill=CHARCOAL, outline=GOLD, width=2)
    draw.text((W // 2, 193), badge_text.upper(), fill=GOLD_BRIGHT, font=fit_font(draw, badge_text.upper(), "sans_b", W - 440, 24), anchor="mm")

    paste_arched_photo(im, assets[photo_key], (140, 255, W - 140, 885))

    draw = ImageDraw.Draw(im)
    draw_metallic_gold_text(im, (W // 2, 955), headline, fit_font(draw, headline, "roman", W - 160, 46), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.multiline_text((W // 2, 1055), caption, fill=PARCHMENT, font=fit_multiline(draw, caption, "italic", W - 140, 28), anchor="mm", align="center")

    draw.line([(160, 1145), (W - 160, 1145)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1195), "127 E. Maple St., Gladwin, MI 48624", fill=CHAMPAGNE, font=fit_font(draw, "127 E. Maple St., Gladwin, MI 48624", "serif_b", W - 140, 26), anchor="mm")
    hrs = "Mon–Sat: 11:00 AM – 5:00 PM  •  Closed Sundays  •  989-256-3040"
    draw.text((W // 2, 1240), hrs, fill=GOLD_BRIGHT, font=fit_font(draw, hrs, "sans_b", W - 140, 21), anchor="mm")

    out = os.path.join(ROOT, "03_Local_Marketing", filename)
    im.save(out, "PNG", dpi=(150, 150))
    return out


def main() -> None:
    assets = load_assets()
    outputs = [
        render_window_cling(assets),
        render_social_template(
            assets,
            "s1",
            "New Arrivals • Style & Sparkle",
            "STYLE & SPARKLE",
            "Fine & vintage jewelry, heirloom watches, brooches & silver.\nDiscover something worth keeping in downtown Gladwin.",
            "social-template-style-sparkle.png",
        ),
        render_social_template(
            assets,
            "s2",
            "New Arrivals • Home & Heritage",
            "HOME & HERITAGE",
            "Hand-selected lamps, accent furniture, decor & vintage kitchenware.\nTimeless treasures. Beautiful finds. New stories.",
            "social-template-home-heritage.png",
        ),
        render_social_template(
            assets,
            "s3",
            "Vendor Booth Spotlight • Rare Finds",
            "RARE FINDS",
            "Curated porcelain, fine china & one-of-a-kind curiosities.\nAsk about our Consignment & Vendor Booth opportunities!",
            "social-template-rare-finds-booth.png",
        ),
    ]
    for p in outputs:
        print("Rendered:", p)


if __name__ == "__main__":
    main()
