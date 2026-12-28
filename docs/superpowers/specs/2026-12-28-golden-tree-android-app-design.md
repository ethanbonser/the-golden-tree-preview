# The Golden Tree — Android App Design

**Date:** 2026-12-28  
**Project Folder:** `android-app/`  
**Package / App Name:** The Golden Tree (`com.chillvibez.goldentree`)  
**Target Platform:** Android (Flutter native app, compiled to `.apk`)

---

## 1. Intent & Why

Bring **The Golden Tree — Antiques & Resale Gallery** (127 E. Maple St., Gladwin, MI 48624) to Android as a standalone, offline-capable native app. It mirrors and elevates the existing 5-tab mobile web experience (`03-mobile-app/`) with native Android navigation, bundled gallery photography and brand artwork, persistent local favorites and loyalty stamp tracking, and one-tap Call / Maps / vCard actions.

---

## 2. Goals, Non-Goals & Anti-Goals

### Goals
- **Customer-facing 5-tab experience** matching `03-mobile-app/`:
  1. **Home:** Hero banner ("Discover something worth keeping. / Timeless Treasures"), 4 quick actions (Browse Finds, Gallery, Gift Pass, Call Gallery), and the Three Gallery Pillars (*Style & Sparkle*, *Home & Heritage*, *Rare Finds*).
  2. **Treasures:** Live search bar, category filter chips (*All*, *Style & Sparkle*, *Home & Heritage*, *Rare Finds*, *Saved (n)*), 2-column catalog grid with persistent Save/Saved state, and a **tap-to-view Treasure Detail bottom sheet** (full photo, pillar tag, price, description, Save toggle, and **"Call to Inquire"** button).
  3. **Gallery:** Two horizontal carousels (*Studio Highlights* — 6 items, *Gallery & Field Captures* — 8 items) showcasing all 14 photography samples, tap-to-enlarge photo preview, and a bottom "Call Gallery: 989-256-3040" CTA.
  4. **Gifts:** Interactive **Collector's Club 9-Stamp Tracker** (tap stamps 1–9 to toggle progress, persists locally, shows "15% OFF Unlocked!" at 9 stamps with a Reset option), Digital Gift Card preview, Collector's Loyalty Punch Card preview, and the Gallery Gift & App Pass QR card.
  5. **Visit:** Heritage Crest emblem, address (`127 E Maple St., Gladwin, MI 48624`), hours (`Mon – Sat: 11:00 AM – 5:00 PM`, `Closed Sundays`, `Private Showings by Appointment`), phone (`989-256-3040`), and native buttons: **Call 989-256-3040**, **Open in Maps**, and **Share / Save Contact**.
- **Brand fidelity:** Dark-espresso & metallic-gold heritage palette (`#14100C` background, `#1E1813` cards, `#D4AF37` metallic gold, `#F3E2B3` warm cream text) per `AGENTS.md`, using `logo-circular-seal.webp` as the app icon and header seal and `logo-crest-badge.webp` on the Visit screen.
- **Offline-first:** All images, icons, and catalog data are bundled inside the APK (`android-app/assets/`) so the app works with zero network connection.

### Non-Goals
- No backend server, user accounts, online checkout/cart, or push notifications.
- No vendor/staff operations (no consignment intake, booth rules, payout statements, or inventory tags).
- No extra tabs or separate Consignment / FAQ & Return Policy screens beyond the 5 core tabs.

### Anti-Goals
- Do not use ChillVibez Studios pink/purple/blue branding anywhere in the UI (reserved for studio pitch PDFs per `AGENTS.md`), aside from the subtle footer credit `"Mobile Experience by ChillVibez Studios"` on the Visit tab.
- Do not replace The Golden Tree logos with ChillVibez Studios logos.
- Do not add unrequested neon/glow/AR HUD elements.

---

## 3. Approaches Considered

| Approach | Trade-offs | Decision |
|---|---|---|
| **Native Flutter Android App** (`android-app/`) | Smooth native Material 3 navigation, offline bundled assets, native `tel:` / Maps intents, persistent `shared_preferences`, compiles to a real `.apk` using the installed Flutter + Android SDK. | **Selected** |
| **WebView / Capacitor Wrapper** (`03-mobile-app/`) | Faster to wrap HTML/JS, but feels like a web page, relies on external Google Fonts when online, and lacks native bottom-sheet transitions. | Rejected |

---

## 4. Architecture & Parts Decided

- **Project location:** `android-app/` at the workspace root (`c:\Users\ethan\Downloads\The Golden Tree\android-app\`).
- **State & Persistence:** `shared_preferences` for `gt_saved` (saved treasure IDs) and `gt_stamps` (0–9 Collector's Club stamp count).
- **External Intents:** `url_launcher` for `tel:9892563040` and `https://maps.google.com/?q=127+E+Maple+St+Gladwin+MI+48624`, plus `share_plus` (or native share/clipboard fallback) for sharing/saving the gallery contact details.
- **Typography:** Clean serif display styling for headings/brand title (`THE GOLDEN TREE`) and readable sans-serif body text (using system/bundled fonts without requiring network font downloads).
- **Assets:** Copy the required `.webp` images from `web-thumbs/` into `android-app/assets/images/` and generate Android launcher icons from `01-brand-assets/logo-circular-seal.png`.
- **Verification:** `flutter analyze`, widget/unit tests (`flutter test`), and `flutter build apk --debug` (or `--release` if signing is not required; debug APK installs directly on any Android device/emulator).

---

## 5. Left to the Builder

- Exact widget decomposition (`lib/main.dart`, `lib/theme/`, `lib/data/`, `lib/screens/`, `lib/widgets/`).
- Minor spacing, card elevation, and responsive grid sizing for phone viewports.
- Android `AndroidManifest.xml` `<queries>` entries for `tel:` and `https:` intents on Android 11+.
