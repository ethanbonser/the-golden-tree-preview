"""Render 8 high-craft print PNGs for The Golden Tree Store Addons Pack."""

import math
import os
import sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "05_Store_Addons_and_Pitch")
os.makedirs(OUT_DIR, exist_ok=True)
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
    cover_crop,
    draw_metallic_gold_text,
    draw_wordmark_lockup,
    draw_double_frame,
    paste_gradient_fade,
    paste_arched_photo,
    load_assets,
)


def render_business_cards(assets: dict) -> list[str]:
    W, H = 1050, 600
    # Front
    front = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(front, assets["hero"], (0, 0, W, 380), fade_bottom=True)
    df = ImageDraw.Draw(front)
    draw_double_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 315, scale=0.62, show_subtitle=True)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 470), "Discover something worth keeping.", fill=PARCHMENT, font=font(28, "italic"), anchor="mm")
    df.text((W // 2, 530), "127 E. Maple St., Gladwin, MI  •  989-256-3040", fill=GOLD_BRIGHT, font=font(20, "sans_b"), anchor="mm")
    p_front = os.path.join(OUT_DIR, "business-card-front.png")
    front.save(p_front, "PNG", dpi=(300, 300))

    # Back
    back = Image.new("RGB", (W, H), CHARCOAL)
    db = ImageDraw.Draw(back)
    draw_double_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (370, 95), "THE GOLDEN TREE", font(38, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((370, 140), "ANTIQUES & RESALE GALLERY", fill=CHAMPAGNE, font=font(17, "sans_b"), anchor="mm")
    db.line([(75, 175), (665, 175)], fill=GOLD_DARK, width=2)
    db.text((370, 235), "Style & Sparkle  •  Home & Heritage  •  Rare Finds", fill=GOLD_BRIGHT, font=font(19, "sans_b"), anchor="mm")
    db.text((370, 295), "Consignment Opportunities  •  Vendor Booths", fill=PARCHMENT, font=font(20, "serif"), anchor="mm")
    db.text((370, 360), "Monday – Saturday: 11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=font(20, "sans"), anchor="mm")
    db.text((370, 400), "Closed Sundays  •  Private Showings by Appt.", fill=CHAMPAGNE, font=font(18, "italic"), anchor="mm")
    draw_metallic_gold_text(back, (370, 475), "989-256-3040", font(38, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((370, 530), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=font(20, "serif_b"), anchor="mm")

    back.paste(cover_crop(assets["qr_web"], 230, 285), (745, 155))
    p_back = os.path.join(OUT_DIR, "business-card-back.png")
    back.save(p_back, "PNG", dpi=(300, 300))
    return [p_front, p_back]


def render_loyalty_cards(assets: dict) -> list[str]:
    W, H = 1050, 600
    # Front
    front = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(front, assets["hero"], (0, 0, W, 350), fade_bottom=True)
    df = ImageDraw.Draw(front)
    draw_double_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 270, scale=0.58, show_subtitle=True)
    draw_metallic_gold_text(front, (W // 2, 425), "COLLECTOR'S LOYALTY CARD", font(34, "roman"), anchor="mm", shadow_offset=2, glow_radius=5)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 495), "Collect 9 stamps — enjoy 15% OFF your 10th treasure!", fill=PARCHMENT, font=font(24, "italic"), anchor="mm")
    p_front = os.path.join(OUT_DIR, "loyalty-card-front.png")
    front.save(p_front, "PNG", dpi=(300, 300))

    # Back (10 punch circles)
    back = Image.new("RGB", (W, H), CHARCOAL)
    db = ImageDraw.Draw(back)
    draw_double_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (W // 2, 82), "TREASURE STAMP CARD", font(36, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((W // 2, 128), "One stamp per $25+ in-store purchase at 127 E. Maple St., Gladwin, MI", fill=CHAMPAGNE, font=font(19, "sans"), anchor="mm")

    r = 56
    cols, rows = 5, 2
    sx, sy = 175, 245
    gx, gy = 175, 145
    for idx in range(10):
        col, row = idx % cols, idx // cols
        cx, cy = sx + col * gx, sy + row * gy
        if idx == 9:
            db.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=GOLD_BRIGHT, width=3)
            db.text((cx, cy - 10), "15%", fill=ESPRESSO, font=font(30, "sans_b"), anchor="mm")
            db.text((cx, cy + 18), "OFF!", fill=ESPRESSO, font=font(20, "sans_b"), anchor="mm")
        else:
            db.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ESPRESSO, outline=GOLD, width=3)
            db.text((cx, cy), str(idx + 1), fill=GOLD_BRIGHT, font=font(28, "roman"), anchor="mm")

    db.text((W // 2, 535), "Valid in-store only  •  989-256-3040  •  Mon–Sat 11 AM–5 PM", fill=GOLD_BRIGHT, font=font(18, "sans_b"), anchor="mm")
    p_back = os.path.join(OUT_DIR, "loyalty-card-back.png")
    back.save(p_back, "PNG", dpi=(300, 300))
    return [p_front, p_back]


def draw_star(draw: ImageDraw.ImageDraw, cx: int, cy: int, outer_r: int = 30, inner_r: int = 12) -> None:
    pts = []
    for i in range(10):
        angle = math.radians(-90 + i * 36)
        r = outer_r if i % 2 == 0 else inner_r
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=GOLD_BRIGHT, outline=GOLD)


def render_thank_you_review_card(assets: dict) -> str:
    W, H = 1200, 1800
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 560), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=28, gap=12)

    draw_wordmark_lockup(im, W // 2, 410, scale=0.82, show_subtitle=True)
    draw_metallic_gold_text(im, (W // 2, 600), "THANK YOU", font(84, "roman"), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 680), "for supporting local antiques & small business!", fill=PARCHMENT, font=font(36, "italic"), anchor="mm")
    draw.line([(200, 735), (W - 200, 735)], fill=GOLD_DARK, width=2)

    # 5 crisp vector gold stars
    for i in range(-2, 3):
        draw_star(draw, W // 2 + i * 86, 815, outer_r=30, inner_r=13)
    draw.text((W // 2, 895), "Love your new find?", fill=GOLD, font=font(38, "serif_b"), anchor="mm")
    draw.multiline_text(
        (W // 2, 995),
        "Leave us a quick review on Google or Facebook\nand share a photo of your treasure!",
        fill=CHAMPAGNE,
        font=font(28, "sans"),
        anchor="mm",
        align="center",
    )

    # QR codes side by side
    im.paste(cover_crop(assets["qr_web"], 290, 360), (260, 1100))
    im.paste(cover_crop(assets["qr_app"], 290, 360), (650, 1100))

    draw.text((W // 2, 1560), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=font(32, "serif_b"), anchor="mm")
    draw.text((W // 2, 1615), "Mon–Sat: 11:00 AM – 5:00 PM  •  989-256-3040", fill=GOLD_BRIGHT, font=font(26, "sans_b"), anchor="mm")
    draw.text((W // 2, 1675), "Discover something worth keeping.", fill=CHAMPAGNE, font=font(30, "italic"), anchor="mm")

    out = os.path.join(OUT_DIR, "thank-you-review-card.png")
    im.save(out, "PNG", dpi=(300, 300))
    return out


def render_category_sign(assets: dict, photo_key: str, title: str, items_line: str, filename: str) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=34, gap=14)

    draw_wordmark_lockup(im, W // 2, 225, scale=0.88, show_subtitle=True)
    draw = ImageDraw.Draw(im)
    draw.line([(260, 345), (W - 260, 345)], fill=GOLD_DARK, width=2)

    paste_arched_photo(im, assets[photo_key], (280, 415, W - 280, 1380))

    draw_metallic_gold_text(im, (W // 2, 1525), title.upper(), font(96, "roman"), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    draw.multiline_text((W // 2, 1680), items_line, fill=PARCHMENT, font=font(42, "italic"), anchor="mm", align="center")
    draw.line([(260, 1810), (W - 260, 1810)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1910), "Discover something worth keeping.", fill=GOLD_BRIGHT, font=font(44, "italic"), anchor="mm")
    draw.text((W // 2, 2005), "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040", fill=CHAMPAGNE, font=font(30, "sans_b"), anchor="mm")

    out = os.path.join(OUT_DIR, filename)
    im.save(out, "PNG", dpi=(200, 200))
    return out


def main() -> None:
    assets = load_assets()
    outputs = [
        *render_business_cards(assets),
        *render_loyalty_cards(assets),
        render_thank_you_review_card(assets),
        render_category_sign(assets, "s1", "Style & Sparkle", "Fine & Vintage Jewelry  •  Watches\nHandbags  •  Silver  •  Brooches", "sign-style-sparkle.png"),
        render_category_sign(assets, "s2", "Home & Heritage", "Furniture  •  Lamps  •  Decor\nCollectibles  •  Vintage Kitchenware", "sign-home-heritage.png"),
        render_category_sign(assets, "s3", "Rare Finds", "Antiques  •  Curiosities  •  Porcelain\nFine China  •  One-of-a-Kind Pieces", "sign-rare-finds.png"),
    ]
    for p in outputs:
        print("Rendered:", p)


if __name__ == "__main__":
    main()
