"""Render high-resolution print and digital design PNGs for The Golden Tree
with 3D metallic gold foil reflection, Roman serif wordmark lockup, and arched gallery layout."""

import os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ESPRESSO = (20, 16, 12)
CHARCOAL = (30, 24, 19)
GOLD = (212, 175, 55)
GOLD_BRIGHT = (244, 210, 114)
GOLD_DARK = (140, 109, 63)
CHAMPAGNE = (243, 226, 179)
PARCHMENT = (248, 242, 228)

# Multi-stop metallic gold foil reflection gradient
GOLD_STOPS = [
    (0.00, (255, 247, 214)),  # #FFF7D6 bright specular top rim
    (0.22, (244, 210, 114)),  # #F4D272 warm champagne gold
    (0.48, (212, 164, 56)),   # #D4A438 rich antique gold
    (0.68, (122, 78, 13)),    # #7A4E0D deep burnished bronze reflection band
    (0.86, (201, 150, 44)),   # #C9962C lower reflected gold
    (1.00, (247, 223, 148)),  # #F7DF94 bottom rim highlight
]


def font(size: int, style: str = "roman") -> ImageFont.FreeTypeFont:
    paths = {
        "roman": ["C:/Windows/Fonts/palab.ttf", "C:/Windows/Fonts/georgiab.ttf"],
        "roman_reg": ["C:/Windows/Fonts/pala.ttf", "C:/Windows/Fonts/georgia.ttf"],
        "italic": ["C:/Windows/Fonts/GARAIT.TTF", "C:/Windows/Fonts/georgiai.ttf"],
        "serif": ["C:/Windows/Fonts/pala.ttf", "C:/Windows/Fonts/georgia.ttf"],
        "serif_b": ["C:/Windows/Fonts/palab.ttf", "C:/Windows/Fonts/georgiab.ttf"],
        "serif_i": ["C:/Windows/Fonts/GARAIT.TTF", "C:/Windows/Fonts/georgiai.ttf"],
        "sans": ["C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/calibri.ttf"],
        "sans_b": ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/calibrib.ttf"],
    }
    for p in paths.get(style, paths["sans"]):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _interp_gold(t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    for i in range(len(GOLD_STOPS) - 1):
        t0, c0 = GOLD_STOPS[i]
        t1, c1 = GOLD_STOPS[i + 1]
        if t0 <= t <= t1:
            f = (t - t0) / max(1e-6, t1 - t0)
            return tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
    return GOLD_STOPS[-1][1]


def _make_metallic_gradient(w: int, h: int) -> Image.Image:
    grad = Image.new("RGB", (w, h))
    px = grad.load()
    for y in range(h):
        vy = y / max(1, h - 1)
        for x in range(w):
            # Subtle diagonal sheen combined with vertical reflection band
            vx = x / max(1, w - 1)
            t = max(0.0, min(1.0, vy * 0.86 + vx * 0.14))
            px[x, y] = _interp_gold(t)
    return grad


def draw_metallic_gold_text(
    base: Image.Image,
    pos: tuple[int, int],
    text: str,
    fnt: ImageFont.FreeTypeFont,
    anchor: str = "mm",
    shadow_offset: int = 4,
    glow_radius: int = 8,
) -> None:
    """Render embossed 3D metallic gold text with reflection gradient, bevel, shadow & glow."""
    tmp = Image.new("L", (10, 10), 0)
    td = ImageDraw.Draw(tmp)
    bbox = td.textbbox((0, 0), text, font=fnt)
    tw = max(1, bbox[2] - bbox[0])
    th = max(1, bbox[3] - bbox[1])
    pad = max(18, glow_radius * 2 + shadow_offset + 6)
    cw, ch = tw + pad * 2, th + pad * 2

    mask = Image.new("L", (cw, ch), 0)
    md = ImageDraw.Draw(mask)
    tx = pad - bbox[0]
    ty = pad - bbox[1]
    md.text((tx, ty), text, fill=255, font=fnt)

    # Position on base canvas according to anchor
    ax, ay = pos
    if anchor == "mm":
        paste_x = ax - cw // 2
        paste_y = ay - ch // 2
    elif anchor == "lm":
        paste_x = ax - pad
        paste_y = ay - ch // 2
    else:
        paste_x = ax - pad
        paste_y = ay - pad

    # 1. Soft golden outer glow
    if glow_radius > 0:
        glow_mask = mask.filter(ImageFilter.GaussianBlur(glow_radius))
        glow_layer = Image.new("RGBA", (cw, ch), (212, 175, 55, 0))
        glow_alpha = glow_mask.point(lambda p: int(p * 0.32))
        glow_layer.putalpha(glow_alpha)
        base.paste(glow_layer, (paste_x, paste_y), glow_layer)

    # 2. Deep dark drop shadow (#0A0704)
    if shadow_offset > 0:
        shad_mask = mask.filter(ImageFilter.GaussianBlur(max(2, shadow_offset // 2)))
        shad_layer = Image.new("RGBA", (cw, ch), (10, 7, 4, 220))
        shad_layer.putalpha(shad_mask.point(lambda p: int(p * 0.85)))
        base.paste(shad_layer, (paste_x + shadow_offset, paste_y + shadow_offset), shad_layer)

    # 3. Crisp 1-2px light-gold top-left inner bevel highlight
    bevel_layer = Image.new("RGBA", (cw, ch), (255, 248, 220, 220))
    bevel_layer.putalpha(mask)
    base.paste(bevel_layer, (paste_x - 1, paste_y - 1), bevel_layer)

    # 4. Multi-stop metallic gold reflection fill
    grad = _make_metallic_gradient(cw, ch).convert("RGBA")
    grad.putalpha(mask)
    base.paste(grad, (paste_x, paste_y), grad)


def draw_wordmark_lockup(
    base: Image.Image,
    cx: int,
    cy: int,
    scale: float = 1.0,
    show_subtitle: bool = True,
) -> None:
    """Draw the exact '— THE —' / enlarged-G&T 'GOLDEN TREE' / 'ANTIQUES & RESALE GALLERY' lockup."""
    f_the = font(max(14, int(36 * scale)), "roman")
    f_cap = font(max(24, int(118 * scale)), "roman")
    f_small = font(max(20, int(98 * scale)), "roman")
    f_sub = font(max(12, int(28 * scale)), "sans_b")

    # 1. '— THE —'
    the_y = cy - int(84 * scale)
    draw_metallic_gold_text(base, (cx, the_y), "THE", f_the, anchor="mm", shadow_offset=2, glow_radius=5)
    draw = ImageDraw.Draw(base)
    line_gap = int(68 * scale)
    line_len = int(175 * scale)
    draw.line([(cx - line_gap - line_len, the_y), (cx - line_gap, the_y)], fill=GOLD_BRIGHT, width=max(1, int(2 * scale)))
    draw.line([(cx + line_gap, the_y), (cx + line_gap + line_len, the_y)], fill=GOLD_BRIGHT, width=max(1, int(2 * scale)))

    # 2. 'GOLDEN TREE' with enlarged G and T
    segments = [
        ("G", f_cap),
        ("OLDEN ", f_small),
        ("T", f_cap),
        ("REE", f_small),
    ]
    widths = [draw.textbbox((0, 0), txt, font=f)[2] - draw.textbbox((0, 0), txt, font=f)[0] for txt, f in segments]
    space_fix = int(10 * scale)
    total_w = sum(widths) + space_fix * (len(segments) - 1)
    cur_x = cx - total_w // 2
    base_y = cy

    for (txt, f), w in zip(segments, widths):
        seg_cx = cur_x + w // 2
        # Align baseline slightly lower for smaller letters
        y_off = int(6 * scale) if f == f_small else 0
        draw_metallic_gold_text(
            base,
            (seg_cx, base_y + y_off),
            txt,
            f,
            anchor="mm",
            shadow_offset=max(2, int(5 * scale)),
            glow_radius=max(4, int(10 * scale)),
        )
        cur_x += w + space_fix

    # 3. 'ANTIQUES & RESALE GALLERY'
    if show_subtitle:
        sub_y = cy + int(74 * scale)
        draw_metallic_gold_text(
            base,
            (cx, sub_y),
            "A N T I Q U E S   &   R E S A L E   G A L L E R Y",
            f_sub,
            anchor="mm",
            shadow_offset=2,
            glow_radius=4,
        )


def cover_crop(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    return ImageOps.fit(img.convert("RGB"), (target_w, target_h), method=Image.Resampling.LANCZOS)


def draw_double_frame(draw: ImageDraw.ImageDraw, w: int, h: int, pad: int = 28, gap: int = 12) -> None:
    draw.rectangle([pad, pad, w - pad, h - pad], outline=GOLD, width=4)
    draw.rectangle([pad + gap, pad + gap, w - pad - gap, h - pad - gap], outline=GOLD_DARK, width=2)
    for cx, cy in [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]:
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)


def paste_gradient_fade(base: Image.Image, overlay: Image.Image, box: tuple[int, int, int, int], fade_bottom: bool = True) -> None:
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cropped = cover_crop(overlay, w, h).convert("RGBA")
    if fade_bottom:
        alpha = Image.new("L", (w, h), 255)
        adraw = ImageDraw.Draw(alpha)
        fade_start = int(h * 0.48)
        for y in range(fade_start, h):
            val = int(255 * (1.0 - (y - fade_start) / max(1, h - fade_start)))
            adraw.line([(0, y), (w, y)], fill=max(0, val))
        cropped.putalpha(alpha)
    base.paste(cropped, (x0, y0), cropped)


def paste_arched_photo(base: Image.Image, photo: Image.Image, box: tuple[int, int, int, int]) -> None:
    """Paste a photo cropped into an arched-top window with a metallic gold arch border."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cropped = cover_crop(photo, w, h).convert("RGBA")
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    r = w // 2
    md.pieslice([0, 0, w, w], start=180, end=360, fill=255)
    md.rectangle([0, r, w, h], fill=255)
    base.paste(cropped, (x0, y0), mask)

    draw = ImageDraw.Draw(base)
    draw.arc([x0, y0, x1, y0 + w], start=180, end=360, fill=GOLD_BRIGHT, width=3)
    draw.line([(x0, y0 + r), (x0, y1), (x1, y1), (x1, y0 + r)], fill=GOLD_BRIGHT, width=3)


def load_assets():
    return {
        "hero": Image.open(os.path.join(ROOT, "01-brand-assets", "golden-tree-hero.png")),
        "s1": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (1).png")),
        "s2": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (2).png")),
        "s3": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (3).png")),
        "qr_web": Image.open(os.path.join(ROOT, "10-qr-codes", "qr-website.png")),
        "qr_app": Image.open(os.path.join(ROOT, "10-qr-codes", "qr-mobile-app.png")),
    }


def render_digital_flyer(assets: dict) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 860), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=26, gap=12)

    # Exact lockup overlapping base of the golden tree trunk
    draw_wordmark_lockup(im, W // 2, 700, scale=1.08, show_subtitle=True)

    draw = ImageDraw.Draw(im)
    draw.line([(240, 825), (W - 240, 825)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 885), "Discover something worth keeping.", fill=PARCHMENT, font=font(60, "italic"), anchor="mm")
    draw.text((W // 2, 948), "Timeless treasures. Beautiful finds. New stories.", fill=CHAMPAGNE, font=font(30, "serif"), anchor="mm")

    # 3 Arched-Top Photo Cards matching the uploaded flyer
    pillars = [
        ("STYLE & SPARKLE", "Fine & Vintage Jewelry • Watches\nHandbags • Silver • Brooches", assets["s1"]),
        ("HOME & HERITAGE", "Furniture • Lamps • Decor\nCollectibles • Vintage Kitchenware", assets["s2"]),
        ("RARE FINDS", "Antiques • Curiosities • Porcelain\nFine China • One-of-a-Kind Pieces", assets["s3"]),
    ]
    card_w = 450
    arch_h = 340
    gap = 60
    start_x = (W - (card_w * 3 + gap * 2)) // 2
    y_top = 1025
    for idx, (title, desc, photo) in enumerate(pillars):
        cx = start_x + idx * (card_w + gap)
        paste_arched_photo(im, photo, (cx, y_top, cx + card_w, y_top + arch_h))
        draw_metallic_gold_text(im, (cx + card_w // 2, y_top + arch_h + 44), title, font(30, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
        draw = ImageDraw.Draw(im)
        draw.multiline_text((cx + card_w // 2, y_top + arch_h + 108), desc, fill=CHAMPAGNE, font=font(21, "sans"), anchor="mm", align="center")

    # Consignment & CTA with thin flanking gold lines
    draw = ImageDraw.Draw(im)
    draw.line([(160, 1605), (430, 1605)], fill=GOLD_DARK, width=2)
    draw.line([(W - 430, 1605), (W - 160, 1605)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1605), "Consignment Opportunities  •  Vendor Booths", fill=GOLD_BRIGHT, font=font(29, "serif_b"), anchor="mm")
    draw.text((W // 2, 1685), "Come explore your next great find.", fill=PARCHMENT, font=font(52, "italic"), anchor="mm")
    draw.line([(200, 1755), (W - 200, 1755)], fill=GOLD_DARK, width=2)

    # Centered bottom contact block + QR in lower right
    draw.text((W // 2, 1825), "127 E Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=font(36, "serif_b"), anchor="mm")
    draw.text((W // 2, 1885), "Monday – Saturday  |  11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=font(30, "sans"), anchor="mm")
    draw.text((W // 2, 1938), "Closed on Sundays", fill=CHAMPAGNE, font=font(28, "sans"), anchor="mm")
    draw_metallic_gold_text(im, (W // 2, 2015), "989-256-3040", font(62, "roman"), anchor="mm", shadow_offset=3, glow_radius=6)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 2085), "Private Showings by Appointment", fill=CHAMPAGNE, font=font(27, "italic"), anchor="mm")

    qr_small = cover_crop(assets["qr_web"], 210, 260)
    im.paste(qr_small, (1375, 1840))

    out = os.path.join(ROOT, "05-print-and-digital-flyers", "flyer-digital.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_service_hours_flyer(assets: dict) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 600), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=28, gap=14)

    draw_wordmark_lockup(im, W // 2, 330, scale=0.92, show_subtitle=True)

    draw = ImageDraw.Draw(im)
    draw.rectangle([160, 500, W - 160, 1610], fill=CHARCOAL, outline=GOLD, width=3)
    draw_metallic_gold_text(im, (W // 2, 595), "GALLERY SERVICE HOURS", font(54, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.line([(360, 655), (W - 360, 655)], fill=GOLD_DARK, width=2)

    days = [
        ("MONDAY – SATURDAY", "11:00 AM – 5:00 PM", PARCHMENT),
        ("SUNDAY", "CLOSED", GOLD_BRIGHT),
        ("PRIVATE SHOWINGS", "By Appointment Only", CHAMPAGNE),
    ]
    y = 770
    for day, hrs, col in days:
        draw.text((W // 2, y), day, fill=GOLD, font=font(36, "serif_b"), anchor="mm")
        draw.text((W // 2, y + 58), hrs, fill=col, font=font(46, "sans_b"), anchor="mm")
        y += 185

    draw.line([(280, 1330), (W - 280, 1330)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1400), "SERVICES AVAILABLE", fill=GOLD, font=font(32, "serif_b"), anchor="mm")
    draw.text((W // 2, 1465), "Consignment Intake  •  Vendor Booths  •  Estate Photography", fill=CHAMPAGNE, font=font(28, "sans"), anchor="mm")
    draw.text((W // 2, 1535), "Call Ahead for Appraisals & Private Appointments", fill=PARCHMENT, font=font(30, "italic"), anchor="mm")

    draw.text((580, 1755), "127 E Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=font(38, "serif_b"), anchor="mm")
    draw_metallic_gold_text(im, (580, 1840), "989-256-3040", font(66, "roman"), anchor="mm", shadow_offset=3, glow_radius=6)
    draw = ImageDraw.Draw(im)
    draw.text((580, 1920), "Discover something worth keeping.", fill=CHAMPAGNE, font=font(36, "italic"), anchor="mm")

    im.paste(cover_crop(assets["qr_web"], 230, 285), (1120, 1695))
    im.paste(cover_crop(assets["qr_app"], 230, 285), (1380, 1695))

    out = os.path.join(ROOT, "05-print-and-digital-flyers", "service-hours-flyer.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_lawn_sign(assets: dict) -> str:
    W, H = 2400, 1800
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (56, 56, W - 56, 540), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=36, gap=16)

    draw_wordmark_lockup(im, W // 2, 370, scale=1.35, show_subtitle=True)

    draw = ImageDraw.Draw(im)
    arrow_y = 940
    shaft = [(220, arrow_y - 75), (1680, arrow_y - 75), (1680, arrow_y - 185), (2160, arrow_y), (1680, arrow_y + 185), (1680, arrow_y + 75), (220, arrow_y + 75)]
    draw.polygon(shaft, fill=GOLD, outline=GOLD_BRIGHT)
    draw.text((980, arrow_y), "NEXT  ENTRANCE  •  OPEN  MON–SAT", fill=ESPRESSO, font=font(54, "sans_b"), anchor="mm")

    draw.text((W // 2, 1340), "127 E MAPLE ST.  •  GLADWIN, MI", fill=CHAMPAGNE, font=font(64, "serif_b"), anchor="mm")
    draw_metallic_gold_text(im, (W // 2, 1455), "11:00 AM – 5:00 PM   |   989-256-3040", font(54, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 1580), "Jewelry • Furniture • Rare Finds • Consignment", fill=PARCHMENT, font=font(44, "italic"), anchor="mm")

    out = os.path.join(ROOT, "06-signage-and-banners", "lawn-sign-arrow.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_store_desk_banner(assets: dict) -> str:
    W, H = 3000, 1000
    im = Image.new("RGB", (W, H), ESPRESSO)
    hero_crop = cover_crop(assets["hero"], 1100, H)
    im.paste(hero_crop, (0, 0))
    draw = ImageDraw.Draw(im)
    for x in range(650, 1100):
        alpha = (x - 650) / 450.0
        col = tuple(int(ESPRESSO[i] * alpha + 20 * (1 - alpha)) for i in range(3))
        draw.line([(x, 0), (x, H)], fill=col)

    draw.rectangle([1080, 0, W, H], fill=ESPRESSO)
    draw_double_frame(draw, W, H, pad=24, gap=10)

    cx = 1980
    draw_wordmark_lockup(im, cx, 260, scale=1.18, show_subtitle=True)
    draw = ImageDraw.Draw(im)
    draw.line([(1280, 415), (2680, 415)], fill=GOLD_DARK, width=2)
    draw.text((cx, 500), "Discover something worth keeping.", fill=PARCHMENT, font=font(68, "italic"), anchor="mm")
    draw.text((cx, 625), "STYLE & SPARKLE   •   HOME & HERITAGE   •   RARE FINDS", fill=GOLD_BRIGHT, font=font(34, "sans_b"), anchor="mm")
    draw.text((cx, 745), "Consignment Opportunities  |  Vendor Booths  |  Estate Photography", fill=CHAMPAGNE, font=font(30, "serif"), anchor="mm")
    draw.text((cx, 855), "127 E Maple St., Gladwin, MI 48624   •   989-256-3040", fill=GOLD, font=font(32, "sans_b"), anchor="mm")

    out = os.path.join(ROOT, "06-signage-and-banners", "store-desk-banner.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_flag_design(assets: dict) -> str:
    W, H = 1000, 2800
    im = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(im, assets["hero"], (0, 0, W, 900), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_double_frame(draw, W, H, pad=26, gap=12)

    draw_metallic_gold_text(im, (W // 2, 760), "—  THE  —", font(54, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)
    draw_metallic_gold_text(im, (W // 2, 910), "GOLDEN", font(155, "roman"), anchor="mm", shadow_offset=5, glow_radius=10)
    draw_metallic_gold_text(im, (W // 2, 1070), "TREE", font(175, "roman"), anchor="mm", shadow_offset=5, glow_radius=10)

    draw = ImageDraw.Draw(im)
    draw.line([(180, 1190), (W - 180, 1190)], fill=GOLD_DARK, width=3)
    draw.text((W // 2, 1300), "ANTIQUES", fill=PARCHMENT, font=font(76, "serif_b"), anchor="mm")
    draw.text((W // 2, 1410), "& RESALE", fill=PARCHMENT, font=font(76, "serif_b"), anchor="mm")
    draw.text((W // 2, 1520), "GALLERY", fill=CHAMPAGNE, font=font(64, "sans_b"), anchor="mm")

    draw.rectangle([160, 1700, W - 160, 1940], fill=GOLD, outline=GOLD_BRIGHT, width=4)
    draw.text((W // 2, 1820), "OPEN", fill=ESPRESSO, font=font(140, "sans_b"), anchor="mm")

    draw.text((W // 2, 2100), "JEWELRY • FURNITURE", fill=CHAMPAGNE, font=font(44, "sans_b"), anchor="mm")
    draw.text((W // 2, 2180), "RARE FINDS • BOOTHS", fill=CHAMPAGNE, font=font(44, "sans_b"), anchor="mm")
    draw.text((W // 2, 2340), "MON–SAT  11AM–5PM", fill=GOLD_BRIGHT, font=font(46, "sans_b"), anchor="mm")
    draw.text((W // 2, 2460), "127 E MAPLE ST.", fill=PARCHMENT, font=font(44, "serif_b"), anchor="mm")
    draw_metallic_gold_text(im, (W // 2, 2545), "989-256-3040", font(56, "roman"), anchor="mm", shadow_offset=3, glow_radius=5)

    out = os.path.join(ROOT, "06-signage-and-banners", "flag-design.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_gift_certificate(assets: dict) -> str:
    W, H = 2200, 1100
    im = Image.new("RGB", (W, H), PARCHMENT)
    draw = ImageDraw.Draw(im)
    draw.rectangle([20, 20, W - 20, H - 20], outline=ESPRESSO, width=10)
    draw.rectangle([42, 42, W - 42, H - 42], outline=GOLD, width=5)
    draw.rectangle([58, 58, W - 58, H - 58], outline=GOLD_DARK, width=2)

    med = cover_crop(assets["hero"], 420, 420)
    mask = Image.new("L", (420, 420), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 420, 420], fill=255)
    im.paste(med, (120, 340), mask)
    draw.ellipse([116, 336, 544, 764], outline=GOLD, width=6)

    draw.text((1320, 150), "THE GOLDEN TREE", fill=ESPRESSO, font=font(84, "roman"), anchor="mm")
    draw.text((1320, 225), "A N T I Q U E S   &   R E S A L E   G A L L E R Y", fill=GOLD_DARK, font=font(26, "sans_b"), anchor="mm")
    draw.text((1320, 315), "GIFT CERTIFICATE", fill=GOLD_DARK, font=font(56, "roman"), anchor="mm")
    draw.line([(720, 365), (1920, 365)], fill=GOLD, width=3)

    fields = [
        ("TO:", 470, 700, 1520),
        ("FROM:", 580, 740, 1520),
        ("AMOUNT:", 690, 780, 1300),
        ("AUTHORIZED BY:", 810, 880, 1650),
    ]
    for label, y, lx0, lx1 in fields:
        draw.text((640, y), label, fill=ESPRESSO, font=font(30, "serif_b"), anchor="lm")
        draw.line([(lx0, y + 14), (lx1, y + 14)], fill=GOLD_DARK, width=2)

    draw.text((1580, 690), "DATE: ____________", fill=ESPRESSO, font=font(28, "serif_b"), anchor="lm")
    draw.text((1700, 810), "NO. GT-0001", fill=GOLD_DARK, font=font(28, "sans_b"), anchor="lm")

    draw.text((1320, 945), "Discover something worth keeping.", fill=ESPRESSO, font=font(36, "italic"), anchor="mm")
    draw.text((1320, 1005), "127 E Maple St., Gladwin, MI 48624  •  989-256-3040  •  Mon–Sat 11 AM–5 PM", fill=GOLD_DARK, font=font(24, "sans_b"), anchor="mm")

    out = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-certificate.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_gift_cards(assets: dict) -> tuple[str, str]:
    W, H = 1050, 600
    front = Image.new("RGB", (W, H), ESPRESSO)
    paste_gradient_fade(front, assets["hero"], (0, 0, W, 380), fade_bottom=True)
    df = ImageDraw.Draw(front)
    draw_double_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 315, scale=0.62, show_subtitle=True)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 465), "G I F T   C A R D", fill=PARCHMENT, font=font(34, "roman"), anchor="mm")
    df.text((W // 2, 525), "Discover something worth keeping.", fill=GOLD_BRIGHT, font=font(26, "italic"), anchor="mm")
    out_front = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-card-front.png")
    front.save(out_front, "PNG", dpi=(300, 300))

    back = Image.new("RGB", (W, H), CHARCOAL)
    db = ImageDraw.Draw(back)
    draw_double_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (380, 95), "THE GOLDEN TREE", font(36, "roman"), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    db.text((380, 150), "Redeemable in-store toward any antique,\nvintage, jewelry, or gallery treasure.", fill=PARCHMENT, font=font(22, "sans"), anchor="mm", align="center")
    db.line([(80, 220), (680, 220)], fill=GOLD_DARK, width=2)
    db.text((380, 290), "127 E Maple St., Gladwin, MI 48624", fill=CHAMPAGNE, font=font(24, "serif_b"), anchor="mm")
    db.text((380, 340), "Monday – Saturday: 11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=font(20, "sans"), anchor="mm")
    db.text((380, 390), "989-256-3040", fill=GOLD, font=font(32, "serif_b"), anchor="mm")
    db.text((380, 465), "CARD NO: ____ - ____ - ____", fill=PARCHMENT, font=font(22, "sans_b"), anchor="mm")
    db.text((380, 520), "No expiration. Treat as cash.", fill=GOLD_BRIGHT, font=font(20, "italic"), anchor="mm")

    back.paste(cover_crop(assets["qr_web"], 230, 285), (745, 155))
    out_back = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-card-back.png")
    back.save(out_back, "PNG", dpi=(300, 300))
    return out_front, out_back


def render_social_media(assets: dict) -> tuple[str, str]:
    BW, BH = 1640, 624
    banner = Image.new("RGB", (BW, BH), ESPRESSO)
    paste_gradient_fade(banner, assets["hero"], (0, 0, BW, BH), fade_bottom=True)
    db = ImageDraw.Draw(banner)
    db.rectangle([0, 0, BW, BH], outline=GOLD, width=4)
    draw_wordmark_lockup(banner, BW // 2, 235, scale=0.92, show_subtitle=True)
    db = ImageDraw.Draw(banner)
    db.text((BW // 2, 395), "Discover something worth keeping.", fill=CHAMPAGNE, font=font(48, "italic"), anchor="mm")
    db.text((BW // 2, 505), "127 E Maple St., Gladwin, MI 48624  •  Mon–Sat 11 AM–5 PM  •  989-256-3040", fill=GOLD_BRIGHT, font=font(26, "sans_b"), anchor="mm")
    out_banner = os.path.join(ROOT, "08-social-media", "facebook-banner.png")
    banner.save(out_banner, "PNG")

    PW = 1080
    prof = Image.new("RGB", (PW, PW), ESPRESSO)
    paste_gradient_fade(prof, assets["hero"], (0, 0, PW, 740), fade_bottom=True)
    dp = ImageDraw.Draw(prof)
    dp.ellipse([36, 36, PW - 36, PW - 36], outline=GOLD, width=8)
    draw_wordmark_lockup(prof, PW // 2, 745, scale=0.92, show_subtitle=True)
    dp = ImageDraw.Draw(prof)
    dp.text((PW // 2, 925), "GLADWIN, MI", fill=GOLD_BRIGHT, font=font(26, "serif_b"), anchor="mm")
    out_prof = os.path.join(ROOT, "08-social-media", "facebook-profile.png")
    prof.save(out_prof, "PNG")
    return out_banner, out_prof


def main() -> None:
    assets = load_assets()
    outputs = [
        render_digital_flyer(assets),
        render_service_hours_flyer(assets),
        render_lawn_sign(assets),
        render_store_desk_banner(assets),
        render_flag_design(assets),
        render_gift_certificate(assets),
        *render_gift_cards(assets),
        *render_social_media(assets),
    ]
    for p in outputs:
        print("Rendered:", p)


if __name__ == "__main__":
    main()
