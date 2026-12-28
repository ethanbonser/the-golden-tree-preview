# The Golden Tree — Project Rules (`AGENTS.md`)

## Stack & Versions
- **Frontend / Print:** Static HTML5, CSS3, Vanilla JS (no bundler)
- **Video Player:** ArtPlayer.js `(v5.4.1)` vendored locally at `04-tv-ads/artplayer.js`
- **Asset Scripts:** Python `(v3.14.0)` with `Pillow` `(v12.3.0)` and `qrcode` `(v8.2.0)` (see `requirements.txt`)
- **Android App:** Native Flutter / Dart (`android-app/`, package `com.chillvibez.goldentree`)

## Directory Ownership
- `index.html`: Master Brand Hub linking all client deliverables.
- `01-brand-assets/` – `11-brand-book/`, `01_Consignment_Vendor_Ops/` – `06_Wallpapers/`, `13_Staff_Training_and_Inventory/`: Client-facing brand, web, mobile, print, video, and operations assets.
- `android-app/`: Native Flutter Android app source, bundled offline `.webp` assets, and unit/widget tests.
- `scripts/`: Asset generation, PDF rendering, and verification utilities (excluded from client ZIP).
- `00_Personal_Reference/`: Private studio backups and personal reference files (git-ignored).

## Project-Level UI & Brand Exceptions
- **The Golden Tree:** Dark-espresso & metallic-gold heritage palette (`#14100C`, `#1E1813`, `#D4AF37`, `#F3E2B3`) with subtle frosted sticky headers (`backdrop-filter: blur(...)`) on `02-website/` and `03-mobile-app/`, and high-contrast parchment/cream (`#FBF7EE`) for printable forms.
- **ChillVibez Studios:** Pink, purple, and blue studio branding (`#EC4899`, `#8B5CF6`, `#3B82F6`) reserved exclusively for studio rate cards and onboarding PDFs in `05_Store_Addons_and_Pitch/`.
- **Do not** replace **The Golden Tree** original hero/seal logos with ChillVibez Studios logos.

## Verification Commands
```powershell
python scripts/verify_links.py
python "C:/Users/ethan/.gemini/config/skills/audit-standing-rules/scripts/scan_standing_rules.py" "."
```
