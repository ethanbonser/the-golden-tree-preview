"""Compile the complete 9-page Brand Book PDF for The Golden Tree."""

import io
import os
from PIL import Image as PILImage
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PDF = os.path.join(ROOT, "11-brand-book", "The-Golden-Tree-Brand-Book.pdf")

PAGE_W, PAGE_H = landscape(letter)  # 792 x 612 pt

ESPRESSO = colors.HexColor("#14100C")
CHARCOAL = colors.HexColor("#1E1813")
GOLD = colors.HexColor("#D4AF37")
GOLD_DARK = colors.HexColor("#B8860B")
CHAMPAGNE = colors.HexColor("#F3E2B3")
PARCHMENT = colors.HexColor("#F8F2E4")
BRONZE = colors.HexColor("#8C6D3F")


def bg_dark(c: canvas.Canvas, page_num: int, title: str) -> None:
    c.setFillColor(ESPRESSO)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.rect(20, 20, PAGE_W - 40, PAGE_H - 40, stroke=1, fill=0)
    c.setStrokeColor(BRONZE)
    c.setLineWidth(0.6)
    c.rect(26, 26, PAGE_W - 52, PAGE_H - 52, stroke=1, fill=0)

    # Header & footer
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 10)
    c.drawString(42, PAGE_H - 44, "THE GOLDEN TREE  |  BRAND BOOK (v1.0.0)")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9)
    c.drawRightString(PAGE_W - 42, PAGE_H - 44, title.upper())
    c.setStrokeColor(BRONZE)
    c.line(42, PAGE_H - 52, PAGE_W - 42, PAGE_H - 52)

    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 8)
    c.drawString(42, 34, "127 E Maple St., Gladwin, MI 48624  •  989-256-3040  •  Mon–Sat 11:00 AM – 5:00 PM")
    c.drawRightString(PAGE_W - 42, 34, f"Page {page_num} of 12")


def draw_fit_image(c: canvas.Canvas, rel_path: str, x: float, y: float, w: float, h: float, border: bool = True) -> None:
    full = os.path.join(ROOT, rel_path)
    pil_im = PILImage.open(full).convert("RGB")
    pil_im.thumbnail((1600, 1600), PILImage.Resampling.LANCZOS)
    buf = io.BytesIO()
    pil_im.save(buf, format="JPEG", quality=88, optimize=True)
    buf.seek(0)
    img = ImageReader(buf)
    iw, ih = img.getSize()
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    dx = x + (w - dw) / 2
    dy = y + (h - dh) / 2
    c.drawImage(img, dx, dy, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
    if border:
        c.setStrokeColor(GOLD_DARK)
        c.setLineWidth(0.8)
        c.rect(dx, dy, dw, dh, stroke=1, fill=0)


def page_1_cover(c: canvas.Canvas) -> None:
    c.setFillColor(ESPRESSO)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    draw_fit_image(c, "01-brand-assets/golden-tree-hero.png", 40, 210, PAGE_W - 80, 360, border=True)
    draw_fit_image(c, "01-brand-assets/logo-circular-seal.png", 60, 230, 140, 140, border=True)
    draw_fit_image(c, "01-brand-assets/logo-crest-badge.png", PAGE_W - 200, 230, 140, 140, border=True)

    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(18, 18, PAGE_W - 36, PAGE_H - 36, stroke=1, fill=0)

    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 38)
    c.drawCentredString(PAGE_W / 2, 155, "THE GOLDEN TREE")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(PAGE_W / 2, 132, "A N T I Q U E S   &   R E S A L E   G A L L E R Y")
    c.setFillColor(PARCHMENT)
    c.setFont("Times-Italic", 16)
    c.drawCentredString(PAGE_W / 2, 102, "Complete Brand Identity & Marketing Suite  (v1.0.0)")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString(PAGE_W / 2, 82, "Prepared for The Golden Tree by ChillVibez Studios")
    c.setFillColor(GOLD)
    c.setFont("Helvetica", 10)
    c.drawCentredString(PAGE_W / 2, 58, "127 E Maple St., Gladwin, MI 48624   •   989-256-3040   •   Monday–Saturday 11 AM–5 PM")
    c.showPage()


def page_2_story(c: canvas.Canvas) -> None:
    bg_dark(c, 2, "Brand Story & Core Pillars")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 24)
    c.drawString(48, PAGE_H - 96, "Brand Foundation & Gallery Pillars")

    c.setFillColor(PARCHMENT)
    c.setFont("Times-Italic", 15)
    c.drawString(48, PAGE_H - 125, '"Discover something worth keeping. Timeless treasures. Beautiful finds. New stories."')

    # Left column info box
    c.setFillColor(CHARCOAL)
    c.setStrokeColor(GOLD_DARK)
    c.rect(48, 90, 290, 370, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 14)
    c.drawString(66, 430, "GALLERY DETAILS")
    details = [
        ("Address", "127 E Maple St., Gladwin, MI 48624"),
        ("Hours", "Monday – Saturday: 11:00 AM – 5:00 PM"),
        ("Closed", "Sundays (Private Showings by Appt.)"),
        ("Phone", "989-256-3040"),
        ("Services", "Consignment, Vendor Booths, Estate Photography"),
    ]
    y = 395
    for k, v in details:
        c.setFillColor(GOLD)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(66, y, k.upper())
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 10)
        c.drawString(66, y - 14, v)
        y -= 54

    # Right column 3 pillars
    pillars = [
        ("I. Style & Sparkle", "Fine & Vintage Jewelry, Watches, Handbags, Silver & Brooches", "09-photography-samples/Sample (1).png"),
        ("II. Home & Heritage", "Furniture, Lamps, Decor, Collectibles & Vintage Kitchenware", "09-photography-samples/Sample (2).png"),
        ("III. Rare Finds", "Antiques, Curiosities, Porcelain, Fine China & One-of-a-Kind Pieces", "09-photography-samples/Sample (3).png"),
    ]
    py = 355
    for title, desc, img in pillars:
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(GOLD_DARK)
        c.rect(360, py, 384, 105, stroke=1, fill=1)
        draw_fit_image(c, img, 370, py + 10, 120, 85, border=True)
        c.setFillColor(GOLD)
        c.setFont("Times-Bold", 13)
        c.drawString(504, py + 72, title)
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 9.5)
        c.drawString(504, py + 52, desc[:46])
        if len(desc) > 46:
            c.drawString(504, py + 38, desc[46:].strip())
        py -= 132

    c.showPage()


def page_3_palette_type(c: canvas.Canvas) -> None:
    bg_dark(c, 3, "Color Palette & Typography")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 24)
    c.drawString(48, PAGE_H - 96, "Color System & Typography")

    swatches = [
        ("Deep Espresso", "#14100C", "Primary Background"),
        ("Gallery Charcoal", "#1E1813", "Card & Surface"),
        ("Antique Gold", "#D4AF37", "Primary Brand Accent"),
        ("Burnished Gold", "#B8860B", "Borders & Foil"),
        ("Champagne", "#F3E2B3", "Body Text on Dark"),
        ("Warm Parchment", "#F8F2E4", "Print & Certificates"),
    ]
    sx, sy = 48, 375
    for i, (name, hex_c, role) in enumerate(swatches):
        x = sx + (i % 3) * 240
        y = sy - (i // 3) * 115
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(GOLD_DARK)
        c.rect(x, y, 222, 95, stroke=1, fill=1)
        c.setFillColor(colors.HexColor(hex_c))
        c.rect(x + 12, y + 20, 56, 56, stroke=1, fill=1)
        c.setFillColor(PARCHMENT)
        c.setFont("Times-Bold", 12)
        c.drawString(x + 80, y + 60, name)
        c.setFillColor(GOLD)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(x + 80, y + 42, hex_c)
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 8.5)
        c.drawString(x + 80, y + 26, role)

    # Typography box
    c.setFillColor(CHARCOAL)
    c.setStrokeColor(GOLD_DARK)
    c.rect(48, 85, 696, 150, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 14)
    c.drawString(66, 208, "TYPOGRAPHY HIERARCHY")
    c.setFillColor(PARCHMENT)
    c.setFont("Times-Bold", 20)
    c.drawString(66, 175, "Display Serif (Cinzel / Georgia Bold) — THE GOLDEN TREE")
    c.setFont("Times-Italic", 16)
    c.drawString(66, 145, "Editorial Italic (Cormorant Garamond / Georgia Italic) — Discover something worth keeping.")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 11)
    c.drawString(66, 115, "Clean Sans-Serif (Inter / Helvetica) — Body copy, schedules, captions, and mobile UI controls.")
    c.showPage()


def page_4_flyers(c: canvas.Canvas) -> None:
    bg_dark(c, 4, "Digital & Service Hours Flyers")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Print & Digital Flyers")
    draw_fit_image(c, "05-print-and-digital-flyers/flyer-digital.png", 55, 78, 325, 420)
    draw_fit_image(c, "05-print-and-digital-flyers/service-hours-flyer.png", 412, 78, 325, 420)
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 10)
    c.drawCentredString(217, 60, "Main Gallery Digital Flyer (8.5\" × 11\")")
    c.drawCentredString(574, 60, "Service Hours & Appointments Flyer (8.5\" × 11\")")
    c.showPage()


def page_5_signage(c: canvas.Canvas) -> None:
    bg_dark(c, 5, "Signage, Desk Banner & Flag")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Storefront & Event Signage Suite")
    draw_fit_image(c, "06-signage-and-banners/lawn-sign-arrow.png", 48, 250, 410, 250)
    draw_fit_image(c, "06-signage-and-banners/store-desk-banner.png", 48, 78, 410, 145)
    draw_fit_image(c, "06-signage-and-banners/flag-design.png", 490, 78, 250, 422)
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9)
    c.drawCentredString(253, 234, "Lawn Sign with Directional Arrow (24\" × 18\")")
    c.drawCentredString(253, 62, "Store Desk / Counter Banner (6' × 2')")
    c.drawCentredString(615, 62, "Vertical Storefront Flag")
    c.showPage()


def page_6_gifts(c: canvas.Canvas) -> None:
    bg_dark(c, 6, "Gift Certificates & Gift Cards")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Gift Certificates & Keepsake Gift Cards")
    draw_fit_image(c, "07-gift-certificates-and-cards/gift-certificate.png", 48, 255, 696, 245)
    draw_fit_image(c, "07-gift-certificates-and-cards/gift-card-front.png", 95, 76, 275, 158)
    draw_fit_image(c, "07-gift-certificates-and-cards/gift-card-back.png", 422, 76, 275, 158)
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9.5)
    c.drawCentredString(PAGE_W / 2, 240, "Embossed Horizontal Gift Certificate")
    c.drawCentredString(232, 60, "Gift Card — Front (3.5\" × 2\")")
    c.drawCentredString(560, 60, "Gift Card — Back with QR & Terms")
    c.showPage()


def page_7_social_qr(c: canvas.Canvas) -> None:
    bg_dark(c, 7, "Social Media Kit & QR Codes")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Facebook Presence & QR Code System")
    draw_fit_image(c, "08-social-media/facebook-banner.png", 48, 300, 696, 200)
    draw_fit_image(c, "08-social-media/facebook-profile.png", 68, 76, 200, 200)
    draw_fit_image(c, "10-qr-codes/qr-website.png", 335, 76, 160, 200)
    draw_fit_image(c, "10-qr-codes/qr-mobile-app.png", 545, 76, 160, 200)
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9)
    c.drawCentredString(PAGE_W / 2, 285, "Facebook Cover Banner (1640 × 624 px)")
    c.drawCentredString(168, 60, "Facebook Profile Cover (1080 × 1080 px)")
    c.drawCentredString(415, 60, "Website QR Code")
    c.drawCentredString(625, 60, "Mobile App QR Code")
    c.showPage()


def page_8_photography(c: canvas.Canvas) -> None:
    bg_dark(c, 8, "Photography Service Portfolio")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "In-House Antique & Estate Photography Samples")
    samples = [
        ("09-photography-samples/Sample (1).png", "01. Jewelry & Watches Macro"),
        ("09-photography-samples/Sample (2).png", "02. Lighting & Interiors"),
        ("09-photography-samples/Sample (3).png", "03. Porcelain & Fine China"),
        ("09-photography-samples/Sample (6).jpg", "04. Natural Light Capture"),
        ("09-photography-samples/Sample (2).JPG", "05. Gallery Detail Study"),
        ("09-photography-samples/Sample (4).JPG", "06. Ambient Composition"),
    ]
    cw, ch = 218, 162
    for i, (path, cap) in enumerate(samples):
        col, row = i % 3, i // 3
        x = 48 + col * 238
        y = 315 - row * 205
        draw_fit_image(c, path, x, y + 20, cw, ch - 20)
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x + cw / 2, y + 4, cap)
    c.setFillColor(GOLD)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(PAGE_W / 2, 62, "Mid-Michigan Rates: Single Item $15  •  10-Piece Consignor/Booth Pack $65  •  Estate Archive from $125")
    c.showPage()


def page_9_digital(c: canvas.Canvas) -> None:
    bg_dark(c, 9, "Digital Ecosystem")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 24)
    c.drawString(48, PAGE_H - 96, "Digital Ecosystem: Website, Mobile App & TV Ads")

    blocks = [
        ("Responsive Website (02-website/index.html)",
         "Full desktop & mobile gallery experience with Three Pillars showcase, filterable Featured Treasures catalog, Photography Service spotlight, Consignment & Vendor Booth inquiry form, Gift showcase, and QR visit panel."),
        ("Mobile App PWA (03-mobile-app/index.html)",
         "Installable mobile-first web app with 5-tab navigation (Home, Treasures with search & saved favorites, Photo Service, Digital Gift Pass, and One-Tap Visit & Directions)."),
        ("TV Commercial Suite (04-tv-ads/tv-ads-showcase.html)",
         "Three 16:9 animated HTML5 broadcast spots (15s Grand Discovery, 30s Three Pillars, 15s Consignment & Visit) plus voiceover scripts and shot-by-shot storyboards."),
        ("Master Brand Hub (index.html)",
         "Central launchpad linking all 14 deliverables—print PNGs, HTML previews, QR codes, digital apps, photography portfolio, and this Brand Book PDF."),
    ]
    y = 410
    for title, desc in blocks:
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(GOLD_DARK)
        c.rect(48, y, 696, 82, stroke=1, fill=1)
        c.setFillColor(GOLD)
        c.setFont("Times-Bold", 13)
        c.drawString(66, y + 58, title)
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 9.5)
        c.drawString(66, y + 38, desc[:108])
        if len(desc) > 108:
            c.drawString(66, y + 23, desc[108:])
        y -= 98

    c.setFillColor(GOLD)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(PAGE_W / 2, 58, "Brand Identity & Digital Suite by ChillVibez Studios")
    c.showPage()


def page_10_visual_spec(c: canvas.Canvas) -> None:
    bg_dark(c, 10, "Addendum I: Visual Identity Spec Sheet")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Addendum I: Hex/CMYK Swatches, Typography & Logo Rules")

    swatches = [
        ("Metallic Warm Gold", "#D4AF37", "CMYK 15/28/86/4", "Wordmark, borders & foil"),
        ("Deep Espresso", "#14100C", "CMYK 68/66/70/86", "Primary dark backdrop"),
        ("Deep Gallery Forest", "#1B241E", "CMYK 76/56/70/72", "Section headers & accents"),
        ("Antique Cream", "#F8F2E4", "CMYK 2/4/11/0", "Forms, receipts & tags"),
    ]
    x = 48
    for name, hx, cmyk, role in swatches:
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(GOLD_DARK)
        c.rect(x, 365, 166, 130, stroke=1, fill=1)
        c.setFillColor(colors.HexColor(hx))
        c.rect(x + 12, 435, 142, 48, stroke=1, fill=1)
        c.setFillColor(PARCHMENT)
        c.setFont("Times-Bold", 11)
        c.drawString(x + 12, 415, name)
        c.setFillColor(GOLD)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(x + 12, 400, f"{hx}  |  {cmyk}")
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 8)
        c.drawString(x + 12, 382, role)
        x += 176

    # Clear-space & Dos/Don'ts
    c.setFillColor(CHARCOAL)
    c.setStrokeColor(GOLD_DARK)
    c.rect(48, 82, 340, 260, stroke=1, fill=1)
    c.rect(404, 82, 340, 260, stroke=1, fill=1)

    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 13)
    c.drawString(66, 316, "TYPOGRAPHY & CLEAR-SPACE")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9.2)
    left_lines = [
        "• Display Serif: Cinzel / Palatino Linotype Bold",
        "  (-- THE -- GOLDEN TREE with enlarged G & T)",
        "• Tagline Italic: Cormorant Garamond / Garamond Italic",
        "• Body & Forms: Inter / Arial Clean Sans",
        "• Clear Space: Minimum 1x cap-height of 'G' on all sides",
        "• Dark Surfaces: Use metallic gold on #14100C / #1B241E",
        "• Print Forms: Use Espresso & #B8860B on #F8F2E4",
    ]
    ly = 290
    for ln in left_lines:
        c.drawString(66, ly, ln)
        ly -= 24

    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 13)
    c.drawString(422, 316, "OFFICIAL LOGOS & USAGE DOS/DON'TS")
    draw_fit_image(c, "01-brand-assets/logo-circular-seal.png", 422, 198, 105, 105, border=True)
    draw_fit_image(c, "01-brand-assets/logo-crest-badge.png", 542, 198, 105, 105, border=True)
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 8)
    c.drawCentredString(474, 185, "Primary Seal")
    c.drawCentredString(594, 185, "Heritage Crest")
    c.setFont("Helvetica", 8.6)
    right_lines = [
        "DO keep '-- THE --' centered above 'GOLDEN TREE'.",
        "DO use Primary Seal on headers, stamps & receipts.",
        "DO use Heritage Crest on signs, flyers & covers.",
        "DON'T stretch, skew, or recolor the logos.",
    ]
    ry = 160
    for ln in right_lines:
        c.drawString(422, ry, ln)
        ry -= 19
    c.showPage()


def page_11_photo_ops_standard(c: canvas.Canvas) -> None:
    bg_dark(c, 11, "Addendum II: Photography Standard & New Assets")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Addendum II: Product Photography Standard & New Templates")

    # Left guidelines card
    c.setFillColor(CHARCOAL)
    c.setStrokeColor(GOLD_DARK)
    c.rect(48, 84, 340, 410, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 13)
    c.drawString(66, 466, "PHOTOGRAPHY & LIGHTING STANDARD")
    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 9)
    guidelines = [
        "1. Lighting: Warm 3200K-4000K diffused key at 45 deg.",
        "   Avoid harsh front camera flash; use bounce cards",
        "   for sterling silver, brass & crystal reflections.",
        "2. Backdrops: Deep espresso velvet for Style & Sparkle;",
        "   natural mahogany/walnut for Home & Heritage;",
        "   clutter-free dark wood/linen for Rare Finds.",
        "3. Shot List: 3/4 Hero + Straight Front + Macro",
        "   close-up of maker's marks, stamps & patina.",
        "4. Resolution: Min 2400px long edge (sRGB) master;",
        "   1080x1350 (4:5) for social; 1200x900 for web.",
        "5. Naming: [VendorCode]-[ItemID]-[Angle].jpg",
    ]
    gy = 438
    for ln in guidelines:
        c.drawString(66, gy, ln)
        gy -= 26

    # Right previews of new Window Cling & Social Templates
    draw_fit_image(c, "02_InStore_Checkout/window-cling-door-decal.png", 408, 250, 160, 225)
    draw_fit_image(c, "03_Local_Marketing/social-template-style-sparkle.png", 584, 250, 160, 225)
    draw_fit_image(c, "03_Local_Marketing/social-template-home-heritage.png", 408, 84, 160, 145)
    draw_fit_image(c, "03_Local_Marketing/social-template-rare-finds-booth.png", 584, 84, 160, 145)

    c.setFillColor(CHAMPAGNE)
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(488, 236, "Storefront Window Cling")
    c.drawCentredString(664, 236, "Social: Style & Sparkle")
    c.drawCentredString(488, 70, "Social: Home & Heritage")
    c.drawCentredString(664, 70, "Social: Rare Finds / Booth")
    c.showPage()


def page_12_ops_marketing(c: canvas.Canvas) -> None:
    bg_dark(c, 12, "Addendum III: Operations, Checkout & Local Marketing")
    c.setFillColor(GOLD)
    c.setFont("Times-Bold", 22)
    c.drawString(48, PAGE_H - 94, "Addendum III: Operations, Checkout & Local Marketing")

    sections = [
        ("1. Consignment & Vendor Booth Operations Pack  (01_Consignment_Vendor_Ops/)",
         [
             "• Editable Consignment Agreement & Intake Packet: 60/40 split (70/30 for $500+ heirlooms), 90-day markdown/pickup schedule, liability disclaimers & Item Intake Log.",
             "• Editable Vendor Booth Rules & Pricing Sheet: Showcase/Shelf ($55/mo), Standard Booth 6'x8' ($125/mo), Corner Gallery 8'x10' ($185/mo) + 10% commission.",
             "• Editable Printable Inventory & Booth Tags: 10-up Letter sheet with Booth/Code, Item ID, Category checkboxes (Style & Sparkle, Home & Heritage, Rare Finds) & Price.",
         ]),
        ("2. In-Store & Checkout Templates  (02_InStore_Checkout/)",
         [
             "• Branded Customer Receipt Template: Store header, itemized category table, MI 6% tax block & 'All antiques & resale items sold as-is' policy notice.",
             "• Editable Consignor & Vendor Payout Statement: Monthly/periodic itemized sales breakdown, commission/rent deductions & net payout check summary.",
         ]),
        ("3. Local Marketing & Directory Pack  (03_Local_Marketing/)",
         [
             "• Editable Seasonal Sale / Open House Event Flyer: Click-to-edit event title, dates, weekend specials & gallery details ready for print or PDF.",
             "• Google Business Profile & Local Directory Copy Pack: Ready-to-paste description, categories, 6 services & Q&A entries optimized for 127 E. Maple St., Gladwin, MI 48624.",
         ]),
    ]

    y = 400
    for title, bullets in sections:
        c.setFillColor(CHARCOAL)
        c.setStrokeColor(GOLD_DARK)
        c.rect(48, y, 696, 108, stroke=1, fill=1)
        c.setFillColor(GOLD)
        c.setFont("Times-Bold", 12.5)
        c.drawString(64, y + 86, title)
        c.setFillColor(CHAMPAGNE)
        c.setFont("Helvetica", 8.8)
        by = y + 66
        for b in bullets:
            c.drawString(64, by, b)
            by -= 22
        y -= 124

    c.setFillColor(GOLD)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(PAGE_W / 2, 58, "Complete Brand Identity, Operations & Digital Suite by ChillVibez Studios")
    c.showPage()


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    c = canvas.Canvas(OUT_PDF, pagesize=landscape(letter))
    c.setTitle("The Golden Tree — Brand Book (v1.0.0)")
    c.setAuthor("ChillVibez Studios")
    page_1_cover(c)
    page_2_story(c)
    page_3_palette_type(c)
    page_4_flyers(c)
    page_5_signage(c)
    page_6_gifts(c)
    page_7_social_qr(c)
    page_8_photography(c)
    page_9_digital(c)
    page_10_visual_spec(c)
    page_11_photo_ops_standard(c)
    page_12_ops_marketing(c)
    c.save()
    print("Saved Brand Book PDF:", OUT_PDF)


if __name__ == "__main__":
    main()
