"""Render 3 broadcast-ready 16:9 MP4 TV commercials (1280x720 @ 24fps) for The Golden Tree."""

import os
import sys
import numpy as np
import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "04-tv-ads")
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from generate_print_assets import (
    ESPRESSO,
    GOLD_BRIGHT,
    CHAMPAGNE,
    PARCHMENT,
    font,
    draw_metallic_gold_text,
    draw_wordmark_lockup,
)

W, H, FPS = 1280, 720, 24


def ken_burns_frame(img: Image.Image, progress: float, zoom_start: float = 1.0, zoom_end: float = 1.06, tint_alpha: int = 24) -> Image.Image:
    z = zoom_start + (zoom_end - zoom_start) * progress
    iw, ih = img.size
    cw, ch = int(iw / z), int(ih / z)
    left = (iw - cw) // 2
    top = (ih - ch) // 2
    cropped = img.crop((left, top, left + cw, top + ch))
    frame = ImageOps.fit(cropped, (W, H), method=Image.Resampling.BILINEAR).convert("RGBA")
    # Light forest-emerald tint (#0A2416) + soft bottom gradient band for captions
    scrim = Image.new("RGBA", (W, H), (10, 36, 22, tint_alpha))
    out = Image.alpha_composite(frame, scrim)
    band = Image.new("RGBA", (W, H), (10, 36, 22, 0))
    bd = ImageDraw.Draw(band)
    for y in range(int(H * 0.70), H):
        t = (y - int(H * 0.70)) / max(1, H - int(H * 0.70))
        bd.line([(0, y), (W, y)], fill=(10, 36, 22, int(205 * t)))
    return Image.alpha_composite(out, band).convert("RGB")


def render_spot(filename: str, scenes: list[dict]) -> str:
    out_path = os.path.join(OUT_DIR, filename)
    writer = imageio.get_writer(out_path, fps=FPS, codec="libx264", quality=8, macro_block_size=16)

    for sc in scenes:
        total_frames = int(sc["sec"] * FPS)
        src = Image.open(os.path.join(ROOT, sc["img"])).convert("RGB")

        is_hero = "golden-tree-hero" in sc["img"]
        # Pre-render text overlay on transparent RGBA once per scene for fast encoding
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if sc.get("lockup") and not is_hero:
            draw_wordmark_lockup(overlay, W // 2, 310, scale=0.88, show_subtitle=True)
        if sc.get("kicker"):
            d = ImageDraw.Draw(overlay)
            d.text((W // 2, 175), sc["kicker"].upper(), fill=GOLD_BRIGHT, font=font(24, "sans_b"), anchor="mm")
        if sc.get("title") and not is_hero:
            draw_metallic_gold_text(overlay, (W // 2, 290), sc["title"], font(68, "roman"), anchor="mm", shadow_offset=4, glow_radius=8)
        if sc.get("subtitle"):
            d = ImageDraw.Draw(overlay)
            y_sub = 570 if is_hero else 435
            d.multiline_text((W // 2, y_sub), sc["subtitle"], fill=PARCHMENT, font=font(34 if is_hero else 36, "italic"), anchor="mm", align="center")
        if sc.get("footer"):
            d = ImageDraw.Draw(overlay)
            y_foot = 640 if is_hero else 575
            d.multiline_text((W // 2, y_foot), sc["footer"], fill=CHAMPAGNE, font=font(25 if is_hero else 26, "sans_b"), anchor="mm", align="center")

        for f_idx in range(total_frames):
            p = f_idx / max(1, total_frames - 1)
            bg = ken_burns_frame(src, p, zoom_end=1.05 if is_hero else 1.09, tint_alpha=0 if is_hero else 36).convert("RGBA")
            # Smooth fade-in/out on text overlay
            alpha_scale = min(1.0, f_idx / 10.0, (total_frames - 1 - f_idx) / 8.0)
            alpha_scale = max(0.0, alpha_scale)
            if alpha_scale < 0.99:
                ov = overlay.copy()
                r, g, b, a = ov.split()
                a = a.point(lambda v: int(v * alpha_scale))
                ov = Image.merge("RGBA", (r, g, b, a))
                comp = Image.alpha_composite(bg, ov).convert("RGB")
            else:
                comp = Image.alpha_composite(bg, overlay).convert("RGB")
            writer.append_data(np.array(comp))

    writer.close()
    print("Rendered MP4:", out_path)
    return out_path


def main() -> None:
    render_spot(
        "ad-1-grand-discovery.mp4",
        [
            {"sec": 5, "img": "01-brand-assets/golden-tree-hero.png", "subtitle": "Every heirloom has a story waiting to be told again..."},
            {"sec": 5, "img": "01-brand-assets/golden-tree-hero.png", "lockup": True, "subtitle": "Discover something worth keeping."},
            {"sec": 5, "img": "01-brand-assets/golden-tree-hero.png", "title": "THE GOLDEN TREE", "subtitle": "127 E. Maple St., Gladwin, MI 48624", "footer": "Monday – Saturday: 11:00 AM – 5:00 PM  •  989-256-3040"},
        ],
    )
    render_spot(
        "ad-2-three-pillars.mp4",
        [
            {"sec": 7.5, "img": "09-photography-samples/Sample (1).png", "kicker": "Pillar I", "title": "STYLE & SPARKLE", "subtitle": "Fine & Vintage Jewelry • Watches • Handbags • Silver & Brooches"},
            {"sec": 7.5, "img": "09-photography-samples/Sample (2).png", "kicker": "Pillar II", "title": "HOME & HERITAGE", "subtitle": "Furniture • Lamps • Decor • Collectibles & Vintage Kitchenware"},
            {"sec": 7.5, "img": "09-photography-samples/Sample (3).png", "kicker": "Pillar III", "title": "RARE FINDS", "subtitle": "Antiques • Curiosities • Porcelain • Fine China & One-of-a-Kind Pieces"},
            {"sec": 7.5, "img": "01-brand-assets/golden-tree-hero.png", "lockup": True, "footer": "127 E. Maple St., Gladwin, MI 48624  •  Mon–Sat 11 AM–5 PM  •  989-256-3040"},
        ],
    )
    render_spot(
        "ad-3-consignment-and-visit.mp4",
        [
            {"sec": 5, "img": "09-photography-samples/Sample (5).png", "title": "CONSIGNMENT & BOOTHS", "subtitle": "Turn cherished heirlooms into new stories in downtown Gladwin."},
            {"sec": 5, "img": "09-photography-samples/Sample (6).png", "title": "GIFT CARDS & CERTIFICATES", "subtitle": "Share timeless treasures with embossed gift certificates & gift cards."},
            {"sec": 5, "img": "01-brand-assets/golden-tree-hero.png", "lockup": True, "footer": "127 E. Maple St., Gladwin, MI  •  989-256-3040"},
        ],
    )


if __name__ == "__main__":
    main()
