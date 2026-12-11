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
    draw_metallic_gold_text,
    draw_wordmark_lockup,
    draw_double_frame,
    paste_gradient_fade,
    paste_arched_photo,
    load_assets,
)


def render_window_cling(assets: dict) -> str:
    W, H = 1800, 2400
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 760), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=36, gap=16)

    draw_wordmark_lockup(im, W // 2, 540, scale=1.1, show_subtitle=True)
    draw = ImageDraw.Draw(im)
    draw.line([(260, 680), (W - 260, 680)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 745), "Discover something worth keeping.", fill=PARCHMENT, font=font(54, "italic"), anchor="mm")

    # High-contrast hours box for door legibility
    draw.rectangle([160, 845, W - 160, 1525], fill=CHARCOAL, outline=GOLD, width=4)
    draw_metallic_gold_text(im, (W // 2, 940), "STORE HOURS", font(58, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.line([(360, 1005), (W - 360, 1005)], fill=GOLD_DARK, width=2)

    draw.text((W // 2, 1110), "Monday – Saturday", fill=GOLD_BRIGHT, font=font(56, "serif_b"), anchor="mm")
    draw.text((W // 2, 1195), "11:00 AM – 5:00 PM", fill=PARCHMENT, font=font(76, "sans_b"), anchor="mm")
    draw.text((W // 2, 1320), "Closed on Sundays", fill=CHAMPAGNE, font=font(46, "sans_b"), anchor="mm")
    draw.text((W // 2, 1425), "Private Showings by Appointment", fill=GOLD_BRIGHT, font=font(38, "italic"), anchor="mm")

    # Consignment & Vendor Booths Welcome badge
    draw.rectangle([200, 1615, W - 200, 1775], fill=GOLD, outline=GOLD_BRIGHT, width=3)
    draw.text((W // 2, 1695), "CONSIGNMENT & VENDOR BOOTHS WELCOME", fill=ESPRESSO, font=font(44, "sans_b"), anchor="mm")

    draw_metallic_gold_text(im, (W // 2, 1935), "989-256-3040", font(88, "roman"), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 2065), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=font(46, "serif_b"), anchor="mm")
    draw.text((W // 2, 2145), "Style & Sparkle  •  Home & Heritage  •  Rare Finds", fill=CHAMPAGNE, font=font(34, "sans"), anchor="mm")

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
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=24, gap=10)

    # Top brand header
    draw_metallic_gold_text(im, (W // 2, 85), "THE GOLDEN TREE", font(52, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 130), "ANTIQUES  &  RESALE  GALLERY", fill=CHAMPAGNE, font=font(20, "sans_b"), anchor="mm")

    # Category / Spotlight pill
    draw.rectangle([240, 165, W - 240, 222], fill=CHARCOAL, outline=GOLD, width=2)
    draw.text((W // 2, 193), badge_text.upper(), fill=GOLD_BRIGHT, font=font(24, "sans_b"), anchor="mm")

    # Arched showcase photo frame
    paste_arched_photo(im, assets[photo_key], (140, 255, W - 140, 885))

    # Highlight text block
    draw_metallic_gold_text(im, (W // 2, 955), headline, font(46, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.multiline_text((W // 2, 1055), caption, fill=PARCHMENT, font=font(28, "italic"), anchor="mm", align="center")

    draw.line([(160, 1145), (W - 160, 1145)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1195), "127 E. Maple St., Gladwin, MI 48624", fill=CHAMPAGNE, font=font(26, "serif_b"), anchor="mm")
    draw.text((W // 2, 1240), "Mon–Sat: 11:00 AM – 5:00 PM  •  Closed Sundays  •  989-256-3040", fill=GOLD_BRIGHT, font=font(21, "sans_b"), anchor="mm")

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
