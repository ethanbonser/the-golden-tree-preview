"""Render high-resolution full-bleed print and digital design PNGs for The Golden Tree
with 3D metallic gold foil reflection, ornate frames, width-safe typography, and Roman serif lockup."""

import os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ESPRESSO = (10, 36, 22)
CHARCOAL = (15, 45, 29)
GOLD = (212, 175, 55)
GOLD_BRIGHT = (244, 210, 114)
GOLD_DARK = (140, 109, 63)
CHAMPAGNE = (243, 226, 179)
PARCHMENT = (248, 242, 228)

GOLD_STOPS = [
    (0.00, (255, 247, 214)),  # #FFF7D6
    (0.22, (244, 210, 114)),  # #F4D272
    (0.48, (212, 164, 56)),   # #D4A438
    (0.68, (122, 78, 13)),    # #7A4E0D
    (0.86, (201, 150, 44)),   # #C9962C
    (1.00, (247, 223, 148)),  # #F7DF94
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


def fit_font(
    draw: ImageDraw.ImageDraw,
    text: str,
    style: str,
    max_w: int,
    start_size: int,
    min_size: int = 12,
) -> ImageFont.FreeTypeFont:
    """Return the largest font <= start_size whose rendered width fits within max_w."""
    size = start_size
    while size > min_size:
        f = font(size, style)
        bbox = draw.textbbox((0, 0), text, font=f)
        if (bbox[2] - bbox[0]) <= max_w:
            return f
        size -= 2
    return font(min_size, style)


def fit_multiline(
    draw: ImageDraw.ImageDraw,
    text: str,
    style: str,
    max_w: int,
    start_size: int,
    min_size: int = 12,
) -> ImageFont.FreeTypeFont:
    """Return the largest font <= start_size where the widest line fits within max_w."""
    lines = text.splitlines() or [text]
    size = start_size
    while size > min_size:
        f = font(size, style)
        widest = max((draw.textbbox((0, 0), ln, font=f)[2] - draw.textbbox((0, 0), ln, font=f)[0]) for ln in lines)
        if widest <= max_w:
            return f
        size -= 2
    return font(min_size, style)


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

    if glow_radius > 0:
        glow_mask = mask.filter(ImageFilter.GaussianBlur(glow_radius))
        glow_layer = Image.new("RGBA", (cw, ch), (212, 175, 55, 0))
        glow_layer.putalpha(glow_mask.point(lambda p: int(p * 0.34)))
        base.paste(glow_layer, (paste_x, paste_y), glow_layer)

    if shadow_offset > 0:
        shad_mask = mask.filter(ImageFilter.GaussianBlur(max(2, shadow_offset // 2)))
        shad_layer = Image.new("RGBA", (cw, ch), (10, 7, 4, 225))
        shad_layer.putalpha(shad_mask.point(lambda p: int(p * 0.88)))
        base.paste(shad_layer, (paste_x + shadow_offset, paste_y + shadow_offset), shad_layer)

    bevel_layer = Image.new("RGBA", (cw, ch), (255, 248, 220, 220))
    bevel_layer.putalpha(mask)
    base.paste(bevel_layer, (paste_x - 1, paste_y - 1), bevel_layer)

    grad = _make_metallic_gradient(cw, ch).convert("RGBA")
    grad.putalpha(mask)
    base.paste(grad, (paste_x, paste_y), grad)


def draw_wordmark_lockup(
    base: Image.Image,
    cx: int,
    cy: int,
    scale: float = 1.0,
    show_subtitle: bool = True,
    max_w: int | None = None,
) -> None:
    """Draw the '— THE —' / enlarged-G&T 'GOLDEN TREE' / 'ANTIQUES & RESALE GALLERY' lockup, width-safe."""
    if max_w is None:
        max_w = base.width - 120

    tmp_draw = ImageDraw.Draw(base)
    # Measure width at requested scale and shrink if needed so it never clips
    for _ in range(12):
        f_cap = font(max(20, int(118 * scale)), "roman")
        f_small = font(max(16, int(98 * scale)), "roman")
        f_sub = font(max(11, int(28 * scale)), "sans_b")
        segments = [("G", f_cap), ("OLDEN ", f_small), ("T", f_cap), ("REE", f_small)]
        widths = [tmp_draw.textbbox((0, 0), txt, font=f)[2] - tmp_draw.textbbox((0, 0), txt, font=f)[0] for txt, f in segments]
        space_fix = int(10 * scale)
        total_w = sum(widths) + space_fix * (len(segments) - 1)
        sub_txt = "A N T I Q U E S   &   R E S A L E   G A L L E R Y"
        sub_w = tmp_draw.textbbox((0, 0), sub_txt, font=f_sub)[2] - tmp_draw.textbbox((0, 0), sub_txt, font=f_sub)[0]
        if max(total_w, sub_w if show_subtitle else 0) <= max_w:
            break
        scale *= 0.90

    f_the = font(max(14, int(36 * scale)), "roman")
    f_cap = font(max(20, int(118 * scale)), "roman")
    f_small = font(max(16, int(98 * scale)), "roman")
    f_sub = font(max(11, int(28 * scale)), "sans_b")

    the_y = cy - int(84 * scale)
    draw_metallic_gold_text(base, (cx, the_y), "THE", f_the, anchor="mm", shadow_offset=2, glow_radius=5)
    draw = ImageDraw.Draw(base)
    line_gap = int(68 * scale)
    line_len = min(int(175 * scale), max(24, (max_w // 2) - line_gap - 12))
    draw.line([(cx - line_gap - line_len, the_y), (cx - line_gap, the_y)], fill=GOLD_BRIGHT, width=max(1, int(2 * scale)))
    draw.line([(cx + line_gap, the_y), (cx + line_gap + line_len, the_y)], fill=GOLD_BRIGHT, width=max(1, int(2 * scale)))

    segments = [("G", f_cap), ("OLDEN ", f_small), ("T", f_cap), ("REE", f_small)]
    widths = [draw.textbbox((0, 0), txt, font=f)[2] - draw.textbbox((0, 0), txt, font=f)[0] for txt, f in segments]
    space_fix = int(10 * scale)
    total_w = sum(widths) + space_fix * (len(segments) - 1)
    cur_x = cx - total_w // 2
    base_y = cy

    for (txt, f), w in zip(segments, widths):
        seg_cx = cur_x + w // 2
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


def full_bleed_background(im: Image.Image, hero: Image.Image, darkness: float = 0.35) -> None:
    """Fill the entire canvas with cropped hero artwork + light forest-emerald tint (bright golden tree)."""
    W, H = im.size
    bg = cover_crop(hero, W, H).convert("RGBA")
    # Forest-emerald gradient overlay (#0A2416): keep upper tree bright, deepen bottom for legibility
    overlay = Image.new("RGBA", (W, H), (10, 36, 22, 0))
    od = ImageDraw.Draw(overlay)
    base_mid = int(55 * darkness)
    edge_alpha = min(205, int(130 + 60 * darkness))
    for y in range(H):
        norm_y = y / max(1, H - 1)
        if norm_y < 0.45:
            a = int(base_mid * (norm_y / 0.45))
        else:
            t = (norm_y - 0.45) / 0.55
            a = int(base_mid + (edge_alpha - base_mid) * (t ** 1.15))
        od.line([(0, y), (W, y)], fill=(10, 36, 22, a))
    merged = Image.alpha_composite(bg, overlay).convert("RGB")
    im.paste(merged, (0, 0))


def draw_ornate_frame(draw: ImageDraw.ImageDraw, w: int, h: int, pad: int = 28, gap: int = 12) -> None:
    """Draw double metallic gold border with corner flourishes and mid-edge diamond ornaments."""
    draw.rectangle([pad, pad, w - pad, h - pad], outline=GOLD, width=4)
    draw.rectangle([pad + gap, pad + gap, w - pad - gap, h - pad - gap], outline=GOLD_DARK, width=2)

    # Corner diamond flourishes
    d = max(10, int(min(w, h) * 0.013))
    for cx, cy in [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]:
        draw.polygon([(cx, cy - d), (cx + d, cy), (cx, cy + d), (cx - d, cy)], fill=GOLD_BRIGHT, outline=GOLD_DARK)

    # Mid-edge diamond ornaments
    md = max(7, int(d * 0.72))
    for cx, cy in [(w // 2, pad), (w // 2, h - pad), (pad, h // 2), (w - pad, h // 2)]:
        draw.polygon([(cx, cy - md), (cx + md, cy), (cx, cy + md), (cx - md, cy)], fill=GOLD, outline=GOLD_BRIGHT)


def draw_double_frame(draw: ImageDraw.ImageDraw, w: int, h: int, pad: int = 28, gap: int = 12) -> None:
    draw_ornate_frame(draw, w, h, pad=pad, gap=gap)


def paste_logo(base: Image.Image, path: str, cx: int, cy: int, size: int, circle: bool = True) -> None:
    """Paste official logo asset centered at (cx, cy) with a crisp gold ring."""
    logo = cover_crop(Image.open(path), size, size).convert("RGBA")
    x0, y0 = cx - size // 2, cy - size // 2
    if circle:
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
        base.paste(logo, (x0, y0), mask)
        draw = ImageDraw.Draw(base)
        draw.ellipse([x0 - 3, y0 - 3, x0 + size + 3, y0 + size + 3], outline=GOLD_BRIGHT, width=4)
        draw.ellipse([x0 - 8, y0 - 8, x0 + size + 8, y0 + size + 8], outline=GOLD_DARK, width=2)
    else:
        base.paste(logo, (x0, y0), logo)
        draw = ImageDraw.Draw(base)
        draw.rectangle([x0 - 3, y0 - 3, x0 + size + 3, y0 + size + 3], outline=GOLD_BRIGHT, width=4)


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
        "canopy": Image.open(os.path.join(ROOT, "01-brand-assets", "golden-tree-canopy.png")),
        "seal_path": os.path.join(ROOT, "01-brand-assets", "logo-circular-seal.png"),
        "crest_path": os.path.join(ROOT, "01-brand-assets", "logo-crest-badge.png"),
        "s1": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (1).png")),
        "s2": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (2).png")),
        "s3": Image.open(os.path.join(ROOT, "09-photography-samples", "Sample (3).png")),
        "qr_web": Image.open(os.path.join(ROOT, "10-qr-codes", "qr-website.png")),
        "qr_app": Image.open(os.path.join(ROOT, "10-qr-codes", "qr-mobile-app.png")),
    }


def render_digital_flyer(assets: dict) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.35)
    paste_gradient_fade(im, assets["canopy"], (0, 0, W, 860), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=12)

    draw_wordmark_lockup(im, W // 2, 695, scale=1.06, show_subtitle=True, max_w=W - 180)
    draw = ImageDraw.Draw(im)
    draw.line([(220, 822), (W - 220, 822)], fill=GOLD_DARK, width=2)
    f_tag = fit_font(draw, "Discover something worth keeping.", "italic", W - 180, 60)
    draw.text((W // 2, 882), "Discover something worth keeping.", fill=PARCHMENT, font=f_tag, anchor="mm")
    f_lead = fit_font(draw, "Timeless treasures. Beautiful finds. New stories.", "serif", W - 180, 30)
    draw.text((W // 2, 945), "Timeless treasures. Beautiful finds. New stories.", fill=CHAMPAGNE, font=f_lead, anchor="mm")

    pillars = [
        ("STYLE & SPARKLE", "Fine & Vintage Jewelry • Watches\nHandbags • Silver • Brooches", assets["s1"]),
        ("HOME & HERITAGE", "Furniture • Lamps • Decor\nCollectibles • Vintage Kitchenware", assets["s2"]),
        ("RARE FINDS", "Antiques • Curiosities • Porcelain\nFine China • One-of-a-Kind Pieces", assets["s3"]),
    ]
    card_w = 450
    arch_h = 340
    gap = 60
    start_x = (W - (card_w * 3 + gap * 2)) // 2
    y_top = 1020
    for idx, (title, desc, photo) in enumerate(pillars):
        cx = start_x + idx * (card_w + gap)
        paste_arched_photo(im, photo, (cx, y_top, cx + card_w, y_top + arch_h))
        draw = ImageDraw.Draw(im)
        f_pt = fit_font(draw, title, "roman", card_w - 16, 30)
        draw_metallic_gold_text(im, (cx + card_w // 2, y_top + arch_h + 44), title, f_pt, anchor="mm", shadow_offset=2, glow_radius=4)
        draw = ImageDraw.Draw(im)
        f_pd = fit_multiline(draw, desc, "sans", card_w - 12, 21)
        draw.multiline_text((cx + card_w // 2, y_top + arch_h + 108), desc, fill=CHAMPAGNE, font=f_pd, anchor="mm", align="center")

    draw = ImageDraw.Draw(im)
    draw.line([(140, 1605), (410, 1605)], fill=GOLD_DARK, width=2)
    draw.line([(W - 410, 1605), (W - 140, 1605)], fill=GOLD_DARK, width=2)
    f_cons = fit_font(draw, "Consignment Opportunities  •  Vendor Booths", "serif_b", 800, 29)
    draw.text((W // 2, 1605), "Consignment Opportunities  •  Vendor Booths", fill=GOLD_BRIGHT, font=f_cons, anchor="mm")
    f_cta = fit_font(draw, "Come explore your next great find.", "italic", W - 180, 52)
    draw.text((W // 2, 1685), "Come explore your next great find.", fill=PARCHMENT, font=f_cta, anchor="mm")
    draw.line([(200, 1755), (W - 200, 1755)], fill=GOLD_DARK, width=2)

    f_addr = fit_font(draw, "127 E. Maple St., Gladwin, MI 48624", "serif_b", 820, 36)
    draw.text((W // 2, 1825), "127 E. Maple St., Gladwin, MI 48624", fill=PARCHMENT, font=f_addr, anchor="mm")
    f_hrs = fit_font(draw, "Monday – Saturday  |  11:00 AM – 5:00 PM", "sans", 820, 30)
    draw.text((W // 2, 1885), "Monday – Saturday  |  11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=f_hrs, anchor="mm")
    draw.text((W // 2, 1938), "Closed on Sundays", fill=CHAMPAGNE, font=font(28, "sans"), anchor="mm")
    draw_metallic_gold_text(im, (W // 2, 2015), "989-256-3040", font(62, "roman"), anchor="mm", shadow_offset=3, glow_radius=6)
    draw = ImageDraw.Draw(im)
    draw.text((W // 2, 2085), "Private Showings by Appointment", fill=CHAMPAGNE, font=font(27, "italic"), anchor="mm")

    im.paste(cover_crop(assets["qr_web"], 210, 260), (1375, 1840))

    out = os.path.join(ROOT, "05-print-and-digital-flyers", "flyer-digital.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_service_hours_flyer(assets: dict) -> str:
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.38)
    paste_gradient_fade(im, assets["canopy"], (0, 0, W, 600), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=14)

    draw_wordmark_lockup(im, W // 2, 330, scale=0.90, show_subtitle=True, max_w=W - 180)

    draw = ImageDraw.Draw(im)
    draw.rectangle([160, 500, W - 160, 1610], fill=(24, 19, 15), outline=GOLD, width=3)
    f_hdr = fit_font(draw, "GALLERY SERVICE HOURS", "roman", W - 400, 54)
    draw_metallic_gold_text(im, (W // 2, 595), "GALLERY SERVICE HOURS", f_hdr, anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    draw.line([(360, 655), (W - 360, 655)], fill=GOLD_DARK, width=2)

    days = [
        ("MONDAY – SATURDAY", "11:00 AM – 5:00 PM", PARCHMENT),
        ("SUNDAY", "CLOSED", GOLD_BRIGHT),
        ("PRIVATE SHOWINGS", "By Appointment Only", CHAMPAGNE),
    ]
    y = 770
    for day, hrs, col in days:
        draw.text((W // 2, y), day, fill=GOLD, font=fit_font(draw, day, "serif_b", W - 400, 36), anchor="mm")
        draw.text((W // 2, y + 58), hrs, fill=col, font=fit_font(draw, hrs, "sans_b", W - 400, 46), anchor="mm")
        y += 185

    draw.line([(280, 1330), (W - 280, 1330)], fill=GOLD_DARK, width=2)
    draw.text((W // 2, 1400), "SERVICES AVAILABLE", fill=GOLD, font=font(32, "serif_b"), anchor="mm")
    svc = "Consignment Intake  •  Vendor Booths  •  Gift Certificates"
    draw.text((W // 2, 1465), svc, fill=CHAMPAGNE, font=fit_font(draw, svc, "sans", W - 400, 28), anchor="mm")
    appt = "Call Ahead for Appraisals & Private Appointments"
    draw.text((W // 2, 1535), appt, fill=PARCHMENT, font=fit_font(draw, appt, "italic", W - 400, 30), anchor="mm")

    addr = "127 E. Maple St., Gladwin, MI 48624"
    draw.text((580, 1755), addr, fill=PARCHMENT, font=fit_font(draw, addr, "serif_b", 820, 38), anchor="mm")
    draw_metallic_gold_text(im, (580, 1840), "989-256-3040", font(66, "roman"), anchor="mm", shadow_offset=3, glow_radius=6)
    draw = ImageDraw.Draw(im)
    draw.text((580, 1920), "Discover something worth keeping.", fill=CHAMPAGNE, font=fit_font(draw, "Discover something worth keeping.", "italic", 820, 36), anchor="mm")

    im.paste(cover_crop(assets["qr_web"], 230, 285), (1120, 1695))
    im.paste(cover_crop(assets["qr_app"], 230, 285), (1380, 1695))

    out = os.path.join(ROOT, "05-print-and-digital-flyers", "service-hours-flyer.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_lawn_sign(assets: dict) -> str:
    W, H = 2400, 1800
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.30)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=36, gap=16)

    draw_wordmark_lockup(im, W // 2, 355, scale=1.30, show_subtitle=True, max_w=W - 220)

    # Large beveled gold directional arrow pointing right
    draw = ImageDraw.Draw(im)
    arrow_y = 925
    shaft = [
        (190, arrow_y - 82), (1680, arrow_y - 82), (1680, arrow_y - 195),
        (2210, arrow_y), (1680, arrow_y + 195), (1680, arrow_y + 82), (190, arrow_y + 82),
    ]
    # Drop shadow behind arrow
    shad_shaft = [(x + 8, y + 10) for x, y in shaft]
    draw.polygon(shad_shaft, fill=(10, 7, 4))
    draw.polygon(shaft, fill=GOLD, outline=GOLD_DARK, width=6)
    inner_shaft = [
        (206, arrow_y - 66), (1696, arrow_y - 66), (1696, arrow_y - 166),
        (2180, arrow_y), (1696, arrow_y + 166), (1696, arrow_y + 66), (206, arrow_y + 66),
    ]
    draw.line(inner_shaft + [inner_shaft[0]], fill=GOLD_BRIGHT, width=4)

    arrow_txt = "NEXT  ENTRANCE  •  OPEN  MON–SAT"
    f_arr = fit_font(draw, arrow_txt, "sans_b", 1380, 56)
    draw.text((955, arrow_y), arrow_txt, fill=ESPRESSO, font=f_arr, anchor="mm")

    addr = "127 E. MAPLE ST.  •  GLADWIN, MI 48624"
    draw.text((W // 2, 1320), addr, fill=CHAMPAGNE, font=fit_font(draw, addr, "serif_b", W - 240, 62), anchor="mm")
    hrs_ph = "11:00 AM – 5:00 PM   |   989-256-3040"
    f_hp = fit_font(draw, hrs_ph, "roman", W - 240, 56)
    draw_metallic_gold_text(im, (W // 2, 1440), hrs_ph, f_hp, anchor="mm", shadow_offset=3, glow_radius=5)
    draw = ImageDraw.Draw(im)
    cats = "Jewelry  •  Furniture  •  Rare Finds  •  Consignment"
    draw.text((W // 2, 1565), cats, fill=PARCHMENT, font=fit_font(draw, cats, "italic", W - 240, 46), anchor="mm")

    paste_logo(im, assets["seal_path"], 240, 1525, 220, circle=True)

    out = os.path.join(ROOT, "06-signage-and-banners", "lawn-sign-arrow.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_store_desk_banner(assets: dict) -> str:
    W, H = 3000, 1000
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.30)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=26, gap=12)

    # Left third: Circular Seal logo inside a glowing gold ring
    paste_logo(im, assets["seal_path"], 520, H // 2, 540, circle=True)

    # Right two-thirds: Centered wordmark, tagline, pillars, services, contact
    cx = 1920
    col_max_w = 1760
    draw_wordmark_lockup(im, cx, 240, scale=1.12, show_subtitle=True, max_w=col_max_w)

    draw = ImageDraw.Draw(im)
    draw.line([(cx - 720, 390), (cx + 720, 390)], fill=GOLD_DARK, width=2)

    tag = "Discover something worth keeping."
    draw.text((cx, 470), tag, fill=PARCHMENT, font=fit_font(draw, tag, "italic", col_max_w, 66), anchor="mm")

    pillars = "STYLE & SPARKLE   •   HOME & HERITAGE   •   RARE FINDS"
    draw.text((cx, 595), pillars, fill=GOLD_BRIGHT, font=fit_font(draw, pillars, "sans_b", col_max_w, 34), anchor="mm")

    svcs = "Consignment Opportunities   |   Vendor Booths   |   Gift Certificates"
    draw.text((cx, 710), svcs, fill=CHAMPAGNE, font=fit_font(draw, svcs, "serif", col_max_w, 32), anchor="mm")

    contact = "127 E. Maple St., Gladwin, MI 48624   •   Mon–Sat 11 AM–5 PM   •   989-256-3040"
    f_ct = fit_font(draw, contact, "sans_b", col_max_w, 32)
    draw_metallic_gold_text(im, (cx, 830), contact, f_ct, anchor="mm", shadow_offset=2, glow_radius=4)

    out = os.path.join(ROOT, "06-signage-and-banners", "store-desk-banner.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_flag_design(assets: dict) -> str:
    W, H = 1000, 2800
    im = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(im, assets["canopy"], darkness=0.35)
    paste_gradient_fade(im, assets["canopy"], (0, 0, W, 860), fade_bottom=True)
    draw = ImageDraw.Draw(im)
    draw_ornate_frame(draw, W, H, pad=28, gap=12)

    max_w = W - 140
    draw_metallic_gold_text(im, (W // 2, 720), "—  THE  —", fit_font(draw, "—  THE  —", "roman", max_w, 54), anchor="mm", shadow_offset=3, glow_radius=5)
    draw_metallic_gold_text(im, (W // 2, 870), "GOLDEN", fit_font(draw, "GOLDEN", "roman", max_w, 150), anchor="mm", shadow_offset=5, glow_radius=10)
    draw_metallic_gold_text(im, (W // 2, 1030), "TREE", fit_font(draw, "TREE", "roman", max_w, 170), anchor="mm", shadow_offset=5, glow_radius=10)

    draw = ImageDraw.Draw(im)
    draw.line([(160, 1160), (W - 160, 1160)], fill=GOLD_DARK, width=3)
    draw.text((W // 2, 1275), "ANTIQUES", fill=PARCHMENT, font=fit_font(draw, "ANTIQUES", "serif_b", max_w, 76), anchor="mm")
    draw.text((W // 2, 1385), "& RESALE", fill=PARCHMENT, font=fit_font(draw, "& RESALE", "serif_b", max_w, 76), anchor="mm")
    draw.text((W // 2, 1495), "GALLERY", fill=CHAMPAGNE, font=fit_font(draw, "GALLERY", "sans_b", max_w, 64), anchor="mm")

    draw.rectangle([150, 1665, W - 150, 1905], fill=GOLD, outline=GOLD_BRIGHT, width=5)
    draw.text((W // 2, 1785), "OPEN", fill=ESPRESSO, font=fit_font(draw, "OPEN", "sans_b", 600, 140), anchor="mm")

    draw.text((W // 2, 2065), "JEWELRY • FURNITURE", fill=CHAMPAGNE, font=fit_font(draw, "JEWELRY • FURNITURE", "sans_b", max_w, 44), anchor="mm")
    draw.text((W // 2, 2145), "RARE FINDS • BOOTHS", fill=CHAMPAGNE, font=fit_font(draw, "RARE FINDS • BOOTHS", "sans_b", max_w, 44), anchor="mm")
    draw.text((W // 2, 2305), "MON–SAT  11AM–5PM", fill=GOLD_BRIGHT, font=fit_font(draw, "MON–SAT  11AM–5PM", "sans_b", max_w, 46), anchor="mm")
    draw.text((W // 2, 2425), "127 E. MAPLE ST.", fill=PARCHMENT, font=fit_font(draw, "127 E. MAPLE ST.", "serif_b", max_w, 44), anchor="mm")
    draw_metallic_gold_text(im, (W // 2, 2515), "989-256-3040", fit_font(draw, "989-256-3040", "roman", max_w, 56), anchor="mm", shadow_offset=3, glow_radius=5)

    out = os.path.join(ROOT, "06-signage-and-banners", "flag-design.png")
    im.save(out, "PNG", dpi=(100, 100))
    return out


def render_gift_certificate(assets: dict) -> str:
    W, H = 2200, 1100
    im = Image.new("RGB", (W, H), PARCHMENT)
    # Subtle warm parchment vignette gradient
    px = im.load()
    for y in range(H):
        t = abs((y / max(1, H - 1)) - 0.5) * 2.0
        shade = int(12 * (t ** 1.5))
        if shade > 0:
            col = (PARCHMENT[0] - shade, PARCHMENT[1] - shade, PARCHMENT[2] - int(shade * 1.3))
            for x in range(W):
                px[x, y] = col

    draw = ImageDraw.Draw(im)
    draw.rectangle([20, 20, W - 20, H - 20], outline=ESPRESSO, width=10)
    draw_ornate_frame(draw, W, H, pad=42, gap=16)

    # Left circular seal medallion
    paste_logo(im, assets["seal_path"], 340, 550, 430, circle=True)

    # Right column (x 630..2090, center 1360)
    cx = 1360
    col_w = 1380
    draw = ImageDraw.Draw(im)
    draw.text((cx, 150), "THE GOLDEN TREE", fill=ESPRESSO, font=fit_font(draw, "THE GOLDEN TREE", "roman", col_w, 84), anchor="mm")
    sub = "A N T I Q U E S   &   R E S A L E   G A L L E R Y"
    draw.text((cx, 225), sub, fill=GOLD_DARK, font=fit_font(draw, sub, "sans_b", col_w, 26), anchor="mm")
    draw.text((cx, 315), "GIFT CERTIFICATE", fill=GOLD_DARK, font=fit_font(draw, "GIFT CERTIFICATE", "roman", col_w, 56), anchor="mm")
    draw.line([(680, 365), (2040, 365)], fill=GOLD, width=3)

    fields = [
        ("TO:", 470, 725, 1980),
        ("FROM:", 580, 765, 1980),
        ("AMOUNT:", 690, 810, 1340),
        ("AUTHORIZED BY:", 810, 930, 1660),
    ]
    for label, y, lx0, lx1 in fields:
        draw.text((660, y), label, fill=ESPRESSO, font=font(30, "serif_b"), anchor="lm")
        draw.line([(lx0, y + 14), (lx1, y + 14)], fill=GOLD_DARK, width=2)

    draw.text((1400, 690), "DATE: ______________", fill=ESPRESSO, font=font(28, "serif_b"), anchor="lm")
    draw.text((1700, 810), "NO. GT-0001", fill=GOLD_DARK, font=font(28, "sans_b"), anchor="lm")

    draw.text((cx, 945), "Discover something worth keeping.", fill=ESPRESSO, font=fit_font(draw, "Discover something worth keeping.", "italic", col_w, 36), anchor="mm")
    foot = "127 E. Maple St., Gladwin, MI 48624  •  989-256-3040  •  Mon–Sat 11 AM–5 PM"
    draw.text((cx, 1005), foot, fill=GOLD_DARK, font=fit_font(draw, foot, "sans_b", col_w, 24), anchor="mm")

    out = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-certificate.png")
    im.save(out, "PNG", dpi=(200, 200))
    return out


def render_gift_cards(assets: dict) -> tuple[str, str]:
    W, H = 1050, 600
    front = Image.new("RGB", (W, H), ESPRESSO)
    full_bleed_background(front, assets["canopy"], darkness=0.30)
    df = ImageDraw.Draw(front)
    draw_ornate_frame(df, W, H, pad=18, gap=8)
    draw_wordmark_lockup(front, W // 2, 290, scale=0.60, show_subtitle=True, max_w=W - 100)
    df = ImageDraw.Draw(front)
    df.text((W // 2, 455), "G I F T   C A R D", fill=PARCHMENT, font=fit_font(df, "G I F T   C A R D", "roman", W - 120, 34), anchor="mm")
    df.text((W // 2, 515), "Discover something worth keeping.", fill=GOLD_BRIGHT, font=fit_font(df, "Discover something worth keeping.", "italic", W - 120, 26), anchor="mm")
    out_front = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-card-front.png")
    front.save(out_front, "PNG", dpi=(300, 300))

    back = Image.new("RGB", (W, H), CHARCOAL)
    full_bleed_background(back, assets["canopy"], darkness=0.52)
    db = ImageDraw.Draw(back)
    draw_ornate_frame(db, W, H, pad=18, gap=8)
    draw_metallic_gold_text(back, (375, 95), "THE GOLDEN TREE", fit_font(db, "THE GOLDEN TREE", "roman", 600, 36), anchor="mm", shadow_offset=2, glow_radius=4)
    db = ImageDraw.Draw(back)
    desc = "Redeemable in-store toward any antique,\nvintage, jewelry, or gallery treasure."
    db.text((375, 152), desc, fill=PARCHMENT, font=fit_multiline(db, desc, "sans", 600, 22), anchor="mm", align="center")
    db.line([(80, 220), (670, 220)], fill=GOLD_DARK, width=2)
    db.text((375, 290), "127 E. Maple St., Gladwin, MI 48624", fill=CHAMPAGNE, font=fit_font(db, "127 E. Maple St., Gladwin, MI 48624", "serif_b", 600, 24), anchor="mm")
    db.text((375, 340), "Monday – Saturday: 11:00 AM – 5:00 PM", fill=CHAMPAGNE, font=fit_font(db, "Monday – Saturday: 11:00 AM – 5:00 PM", "sans", 600, 20), anchor="mm")
    db.text((375, 390), "989-256-3040", fill=GOLD, font=font(32, "serif_b"), anchor="mm")
    db.text((375, 465), "CARD NO: ____ - ____ - ____", fill=PARCHMENT, font=font(22, "sans_b"), anchor="mm")
    db.text((375, 520), "No expiration. Treat as cash.", fill=GOLD_BRIGHT, font=font(20, "italic"), anchor="mm")

    back.paste(cover_crop(assets["qr_web"], 230, 285), (745, 155))
    out_back = os.path.join(ROOT, "07-gift-certificates-and-cards", "gift-card-back.png")
    back.save(out_back, "PNG", dpi=(300, 300))
    return out_front, out_back


def render_social_media(assets: dict) -> tuple[str, str]:
    BW, BH = 1640, 624
    banner = Image.new("RGB", (BW, BH), ESPRESSO)
    full_bleed_background(banner, assets["canopy"], darkness=0.30)
    db = ImageDraw.Draw(banner)
    draw_ornate_frame(db, BW, BH, pad=16, gap=8)
    draw_wordmark_lockup(banner, BW // 2, 235, scale=0.90, show_subtitle=True, max_w=BW - 160)
    db = ImageDraw.Draw(banner)
    db.text((BW // 2, 395), "Discover something worth keeping.", fill=CHAMPAGNE, font=fit_font(db, "Discover something worth keeping.", "italic", BW - 180, 48), anchor="mm")
    info = "127 E. Maple St., Gladwin, MI 48624  •  Mon–Sat 11 AM–5 PM  •  989-256-3040"
    db.text((BW // 2, 505), info, fill=GOLD_BRIGHT, font=fit_font(db, info, "sans_b", BW - 160, 26), anchor="mm")
    out_banner = os.path.join(ROOT, "08-social-media", "facebook-banner.png")
    banner.save(out_banner, "PNG")

    PW = 1080
    prof = Image.new("RGB", (PW, PW), ESPRESSO)
    full_bleed_background(prof, assets["canopy"], darkness=0.32)
    dp = ImageDraw.Draw(prof)
    dp.ellipse([36, 36, PW - 36, PW - 36], outline=GOLD, width=8)
    draw_wordmark_lockup(prof, PW // 2, 715, scale=0.88, show_subtitle=True, max_w=PW - 180)
    dp = ImageDraw.Draw(prof)
    dp.text((PW // 2, 895), "GLADWIN, MI", fill=GOLD_BRIGHT, font=font(26, "serif_b"), anchor="mm")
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
