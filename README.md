<p align="center">
  <img src="01-brand-assets/logo-circular-seal.png" alt="The Golden Tree Circular Seal" width="130" />
  &nbsp;&nbsp;
  <img src="01-brand-assets/logo-crest-badge.png" alt="The Golden Tree Heritage Crest" width="130" />
</p>

# The Golden Tree — Antiques & Resale Gallery (Brand & Digital Suite v1.0.0)

**Prepared by:** ChillVibez Studios (Ethan Bonser)  
**Client:** The Golden Tree — Antiques & Resale Gallery  
**Location:** 127 E. Maple St., Gladwin, MI 48624 • **Phone:** 989-256-3040  
**Hours:** Monday – Saturday: 11:00 AM – 5:00 PM • Closed Sundays • Private Showings by Appointment  

---

## Suite Overview

- **`index.html`** — Master Brand Hub linking every digital, print, operational, and presentation asset.
- **`01-brand-assets/`** — Official Circular Seal (`logo-circular-seal.png`), Heritage Crest (`logo-crest-badge.png`), and Hero Golden Tree artwork (`golden-tree-hero.png`).
- **`02-website/`** — Responsive gallery website with Three Pillars (*Style & Sparkle*, *Home & Heritage*, *Rare Finds*), filterable Featured Treasures, Formspree-ready Consignment inquiry form, and QR visit panel.
- **`03-mobile-app/`** — 5-tab mobile-first PWA (Home, Treasures with search/favorites, Photo Service, Digital Gift Pass, Visit & Maps).
- **`android-app/`** — Native Flutter Android app (`com.chillvibez.goldentree`) with offline bundled `.webp` assets, Treasure Detail sheets, interactive 9-stamp Collector's Club tracker, and native Call/Maps/Share actions.
- **`04-tv-ads/`** — 3 broadcast-ready 16:9 `.mp4` TV commercials (`15s`, `30s`, `15s`), HTML5 animated players, and voiceover scripts.
- **`05-print-and-digital-flyers/`** — High-resolution `8.5" × 11"` Digital Flyer & Service Hours Flyer.
- **`06-signage-and-banners/`** — `24" × 18"` Lawn Sign with Arrow, `6' × 2'` Store Desk Banner, and Vertical Storefront Flag.
- **`07-gift-certificates-and-cards/`** — Embossed Gift Certificate & `3.5" × 2"` Metallic-Gold Gift Card (Front & Back).
- **`08-social-media/`** — Facebook Cover Banner (`1640 × 624`) & Profile Cover (`1080 × 1080`).
- **`09-photography-samples/`** — 14 studio & field photography samples with Mid-Michigan pricing (`$15` / `$65` / `$125+`).
- **`10-qr-codes/`** — Branded PNG & SVG QR codes for Website and Mobile App + printable counter card.
- **`11-brand-book/The-Golden-Tree-Brand-Book.pdf`** — Complete 12-page Brand Book PDF (Identity, Print, Photography, Digital & Operations Addenda).
- **`01_Consignment_Vendor_Ops/`** — Editable Consignment Agreement & Intake Packet, Editable Vendor Booth Rules & Pricing Sheet, and Printable 10-Up Inventory Tags.
- **`02_InStore_Checkout/`** — Storefront Window Cling / Door Decal, Customer Receipt ("Sold As-Is"), Editable Payout Statement, and `Customer_FAQ_and_Return_Policy.html`.
- **`03_Local_Marketing/`** — 3 Social Post Templates (`1080 × 1350`), Editable Seasonal Sale / Open House Flyer, and Google Business Profile Copy Pack.
- **`04_Brand_Book_Addendum/`** — Hex/CMYK Visual Identity Spec Sheet & Product Photography Lighting Standard.
- **`05_Store_Addons_and_Pitch/`** — Business Cards, Collector's Loyalty Punch Card, Checkout Review Card, Category & Editable Booth Signs, ChillVibez Studios Client Pitch Sheet, and `Grand_Opening_Launch_Checklist.html`.

## Regeneration & Domain Scripts (`scripts/`)
- `python scripts/generate_qr_codes.py` — Regenerate Website & Mobile App QR codes (PNG + SVG).
- `python scripts/generate_print_assets.py` — Regenerate core flyers, signage, gift cards, and social graphics.
- `python scripts/generate_new_additions.py` — Regenerate Window Cling and Social Post Templates.
- `python scripts/generate_addons.py` — Regenerate Business Cards, Loyalty Cards, Review Card, and Category Signs.
- `python scripts/render_tv_ads_mp4.py` — Render 16:9 H.264 `.mp4` TV commercials.
- `python scripts/build_brand_book.py` — Compile the 12-page Brand Book PDF.
- `python scripts/update_domain.py https://yourdomain.com` — One-command custom domain updater for all QR codes, print assets, GBP copy, and Brand Book PDF.
- `cd android-app && flutter test && flutter build apk --debug` — Run unit/widget tests and build the Android `.apk` (`android-app/build/app/outputs/flutter-apk/app-debug.apk`).

---
© 2026 **ChillVibez Studios** — **Ethan Bonser**. See [LICENSE](LICENSE) for full terms.
