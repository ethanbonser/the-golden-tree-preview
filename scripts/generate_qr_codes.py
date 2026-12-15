"""Generate branded QR codes (PNG and SVG) for The Golden Tree website and mobile app."""

import os
import qrcode
import qrcode.image.svg
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "10-qr-codes")
os.makedirs(OUT_DIR, exist_ok=True)

ESPRESSO = "#14100C"
CHARCOAL = "#1E1813"
GOLD = "#D4AF37"
CHAMPAGNE = "#F3E2B3"
PARCHMENT = "#F8F2E4"

VCARD_DATA = (
    "BEGIN:VCARD\n"
    "VERSION:3.0\n"
    "N:;The Golden Tree;;;\n"
    "FN:The Golden Tree\n"
    "ORG:The Golden Tree - Antiques & Resale Gallery\n"
    "TEL;TYPE=WORK,VOICE:+1-989-256-3040\n"
    "ADR;TYPE=WORK:;;127 E. Maple St.;Gladwin;MI;48624;USA\n"
    "URL:https://ethanbonser.github.io/the-golden-tree-preview/02-website/\n"
    "NOTE:Mon-Sat 11AM-5PM | Closed Sun | Discover something worth keeping.\n"
    "END:VCARD"
)

ITEMS = [
    {
        "slug": "qr-website",
        "url": "https://ethanbonser.github.io/the-golden-tree-preview/02-website/",
        "title": "OFFICIAL WEBSITE",
        "action": "SCAN TO EXPLORE",
        "subtitle": "ethanbonser.github.io/the-golden-tree-preview",
    },
    {
        "slug": "qr-mobile-app",
        "url": "https://ethanbonser.github.io/the-golden-tree-preview/03-mobile-app/",
        "title": "MOBILE APP",
        "action": "SCAN TO EXPLORE",
        "subtitle": "Scan to Open Mobile App",
    },
    {
        "slug": "qr-vcard",
        "url": VCARD_DATA,
        "title": "DIGITAL vCARD",
        "action": "SCAN TO SAVE CONTACT",
        "subtitle": "989-256-3040  •  127 E. Maple St.",
    },
]


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/georgiab.ttf" if bold else "C:/Windows/Fonts/georgia.ttf",
        "C:/Windows/Fonts/timesbd.ttf" if bold else "C:/Windows/Fonts/times.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_qr_svg(url: str, path: str) -> None:
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=2,
        image_factory=qrcode.image.svg.SvgPathImage,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=GOLD, back_color=ESPRESSO)
    img.save(path)


def make_qr_png(url: str, title: str, subtitle: str, out_path: str, dark_mode: bool = True, action: str = "SCAN TO EXPLORE") -> None:
    fg = GOLD if dark_mode else ESPRESSO
    bg = ESPRESSO if dark_mode else PARCHMENT
    border_col = GOLD if dark_mode else "#B8860B"
    text_col = CHAMPAGNE if dark_mode else ESPRESSO

    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=16,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color=fg, back_color=bg).convert("RGB")

    qr_size = 560
    qr_img = qr_img.resize((qr_size, qr_size), Image.Resampling.NEAREST)

    card_w, card_h = 720, 900
    card = Image.new("RGB", (card_w, card_h), bg)
    draw = ImageDraw.Draw(card)

    # Outer & inner decorative borders
    draw.rectangle([18, 18, card_w - 18, card_h - 18], outline=border_col, width=4)
    draw.rectangle([30, 30, card_w - 30, card_h - 30], outline=border_col, width=1)

    font_brand = load_font(28, bold=True)
    font_title = load_font(34, bold=True)
    font_sub = load_font(22, bold=False)

    # Top header
    draw.text((card_w // 2, 74), "THE GOLDEN TREE", fill=border_col, font=font_brand, anchor="mm")
    draw.text((card_w // 2, 118), title, fill=text_col, font=font_title, anchor="mm")

    # QR code centered
    qr_x = (card_w - qr_size) // 2
    qr_y = 165
    card.paste(qr_img, (qr_x, qr_y))

    # Center tree emblem badge inside QR
    cx, cy = qr_x + qr_size // 2, qr_y + qr_size // 2
    r = 42
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg, outline=border_col, width=3)
    draw.text((cx, cy), "GT", fill=border_col, font=load_font(30, bold=True), anchor="mm")

    # Bottom caption
    draw.text((card_w // 2, 780), action, fill=border_col, font=load_font(24, bold=True), anchor="mm")
    draw.text((card_w // 2, 822), subtitle, fill=text_col, font=font_sub, anchor="mm")

    card.save(out_path, "PNG", dpi=(300, 300))


def main() -> None:
    for item in ITEMS:
        png_path = os.path.join(OUT_DIR, f"{item['slug']}.png")
        print_png_path = os.path.join(OUT_DIR, f"{item['slug']}-print.png")
        svg_path = os.path.join(OUT_DIR, f"{item['slug']}.svg")

        make_qr_png(item["url"], item["title"], item["subtitle"], png_path, dark_mode=True, action=item.get("action", "SCAN TO EXPLORE"))
        make_qr_png(item["url"], item["title"], item["subtitle"], print_png_path, dark_mode=False, action=item.get("action", "SCAN TO EXPLORE"))
        make_qr_svg(item["url"], svg_path)
        print(f"Generated {png_path}, {print_png_path}, {svg_path}")


if __name__ == "__main__":
    main()
