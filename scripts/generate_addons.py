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
    fit_font,
    fit_multiline,
    cover_crop,
    full_bleed_background,
    draw_metallic_gold_text,
    draw_wordmark_lockup,
    draw_ornate_frame,
    paste_gradient_fade,
    paste_arched_photo,
    load_assets,
)


def render_business_cards(assets: dict) -> list[str]:
    W, H = 1050, 600
    front = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(front, assets["hero"], darkness=0.50)
    df = ImageDraw.Draw(front)
    draw_ornate_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 295, scale=0.60, show_subtitle=True, max_w=W - 100)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 460), "Discover something worth keeping.", fill=PARCHMENT, font=fit_font(df, "Discover something worth keeping.", "italic", W - 120, 28), anchor="mm")
    df.text((W // 2, 520), "127 E. Maple St., Gladwin, MI  •  989-256-3040", fill=GOLD_BRIGHT, font=fit_font(df, "127 E. Maple St., Gladwin, MI  •  989-256-3040", "sans_b", W - 120, 20), anchor="mm")
    p_front = os.path.join(OUT_DIR, "business-card-front.png")
    front.save(p_front, "PNG", dpi=(300, 300))

    back = Image.new("RGB", (W, H), CHARCOAL)
    full_bleed_background(back, assets["hero"], darkness=0.72)
    db = ImageDraw.Draw(back)
    draw_ornate_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (370, 95), "THE GOLDEN TREE", fit_font(db, "THE GOLDEN TREE", "roman", 600, 38), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((370, 140), "ANTIQUES & RESALE GALLERY", fill=CHAMPAGNE, font=fit_font(db, "ANTIQUES & RESALE GALLERY", "sans_b", 600, 17), anchor="mm")
    db.line([(75, 175), (665, 175)], fill=GOLD_DARK, width=2)
    db.text((370, 235), "Style & Sparkle  •  Home & Heritage  •  Rare Finds", fill=GOLD_BRIGHT, font=fit_font(db, "Style & Sparkle  •  Home & Heritage  •  Rare Finds", "sans_b", 600, 19), anchor="mm")
    db.text((370, 295), "Consignment Opportunities  •  Vendor Booths", fill=PARCHMENT, font=fit_font(db, "Consignment Opportunities  •  Vendor Booths", "serif", 600, 20), anchor="mm")
    db.text((370, 360), "Monday – Saturday: 11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=fit_font(db, "Monday – Saturday: 11:00 AM – 5:00 PM", "sans", 600, 20), anchor="mm")
    db.text((370, 400), "Closed Sundays  •  Private Showings by Appt.", fill=CHAMPAGNE, font=fit_font(db, "Closed Sundays  •  Private Showings by Appt.", "italic", 600, 18), anchor="mm")
    draw_metallic_gold_text(back, (370, 475), "989-256-3040", font(38, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((370, 530), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=fit_font(db, "127 E. Maple St., Gladwin, MI 48624", "serif_b", 600, 20), anchor="mm")

    back.paste(cover_crop(assets["qr_web"], 230, 285), (745, 155))
    p_back = os.path.join(OUT_DIR, "business-card-back.png")
    back.save(p_back, "PNG", dpi=(300, 300))
    return [p_front, p_back]


def render_loyalty_cards(assets: dict) -> list[str]:
    W, H = 1050, 600
    front = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(front, assets["hero"], darkness=0.52)
    df = ImageDraw.Draw(front)
    draw_ornate_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 255, scale=0.56, show_subtitle=True, max_w=W - 100)
    df = ImageDraw.Draw(front)
    draw_metallic_gold_text(front, (W // 2, 415), "COLLECTOR'S LOYALTY CARD", fit_font(df, "COLLECTOR'S LOYALTY CARD", "roman", W - 120, 34), anchor="mm", shadow_offset=2, glow_radius=5)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 488), "Collect 9 stamps — enjoy 15% OFF your 10th treasure!", fill=PARCHMENT, font=fit_font(df, "Collect 9 stamps — enjoy 15% OFF your 10th treasure!", "italic", W - 120, 24), anchor="mm")
    p_front = os.path.join(OUT_DIR, "loyalty-card-front.png")
    front.save(p_front, "PNG", dpi=(300, 300))

    back = Image.new("RGB", (W, H), CHARCOAL)
    full_bleed_background(back, assets["hero"], darkness=0.72)
    db = ImageDraw.Draw(back)
    draw_ornate_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (W // 2, 82), "TREASURE STAMP CARD", fit_font(db, "TREASURE STAMP CARD", "roman", W - 120, 36), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    sub = "One stamp per $25+ in-store purchase at 127 E. Maple St., Gladwin, MI"
    db.text((W // 2, 128), sub, fill=CHAMPAGNE, font=fit_font(db, sub, "sans", W - 120, 19), anchor="mm")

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

    foot = "Valid in-store only  •  989-256-3040  •  Mon–Sat 11 AM–5 PM"
    db.text((W // 2, 535), foot, fill=GOLD_BRIGHT, font=fit_font(db, foot, "sans_b", W - 120, 18), anchor="mm")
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
    full_bleed_background(im, assets["hero"], darkness=0.58)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 560), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=12)

    draw_wordmark_lockup(im, W // 2, 410, scale=0.80, show_subtitle=True, max_w=W - 140)
    draw = ImageDraw.Draw(im)
    draw_metallic_gold_text(im, (W // 2, 600), "THANK YOU", fit_font(draw, "THANK YOU", "roman", W - 160, 84), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 680), "for supporting local antiques & small business!", fill=PARCHMENT, font=fit_font(draw, "for supporting local antiques & small business!", "italic", W - 160, 36), anchor="mm")
    draw.line([(200, 735), (W - 200, 735)], fill=GOLD_DARK, width=2)

    for i in range(-2, 3):
        draw_star(draw, W // 2 + i * 86, 815, outer_r=30, inner_r=13)
    draw.text((W // 2, 895), "Love your new find?", fill=GOLD, font=font(38, "serif_b"), anchor="mm")
    msg = "Leave us a quick review on Google or Facebook\nand share a photo of your treasure!"
    draw.multiline_text((W // 2, 995), msg, fill=CHAMPAGNE, font=fit_multiline(draw, msg, "sans", W - 160, 28), anchor="mm", align="center")

    im.paste(cover_crop(assets["qr_web"], 290, 360), (260, 1100))
    im.paste(cover_crop(assets["qr_app"], 290, 360), (650, 1100))

    draw.text((W // 2, 1560), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=fit_font(draw, "127 E. Maple St., Gladwin, MI 48624", "serif_b", W - 160, 32), anchor="mm")
    draw.text((W // 2, 1615), "Mon–Sat: 11:00 AM – 5:00 PM  •  989-256-3040", fill=GOLD_BRIGHT, font=fit_font(draw, "Mon–Sat: 11:00 AM – 5:00 PM  •  989-256-3040", "sans_b", W - 160, 26), anchor="mm")
    draw.text((W // 2, 1675), "Discover something worth keeping.", fill=CHAMPAGNE, font=fit_font(draw, "Discover something worth keeping.", "italic", W - 160, 30), anchor="mm")

    out = os.path.join(OUT_DIR, "thank-you-review-card.png")
    im.save(out, "PNG", dpi=(300, 300))
    return out


def render_category_sign(assets: dict, photo_key: str, title: str, items_line: str, filename: str) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["hero"], darkness=0.64)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=34, gap=14)

    draw_wordmark_lockup(im, W // 2, 225, scale=0.86, show_subtitle=True, max_w=W - 180)
    draw = ImageDraw.Draw(im)
    draw.line([(260, 345), (W - 260, 345)], fill=GOLD_DARK, width=2)

    paste_arched_photo(im, assets[photo_key], (280, 415, W - 280, 1380))

    draw = ImageDraw.Draw(im)
    draw_metallic_gold_text(im, (W // 2, 1525), title.upper(), fit_font(draw, title.upper(), "roman", W - 200, 96), anchor="mm", shadow_offset=4, glow_radius=8)
    draw = ImageDraw.Draw(im)
    draw.multiline_text((W // 2, 1680), items_line, fill=PARCHMENT, font=fit_multiline(draw, items_line, "italic", W - 200, 42), anchor="mm", align="center")
    draw.line([(260, 1810), (W - 260, 1810)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1910), "Discover something worth keeping.", fill=GOLD_BRIGHT, font=fit_font(draw, "Discover something worth keeping.", "italic", W - 200, 44), anchor="mm")
    draw.text((W // 2, 2005), "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040", fill=CHAMPAGNE, font=fit_font(draw, "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040", "sans_b", W - 200, 30), anchor="mm")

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
