# The Golden Tree Android App Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an offline-capable, native Flutter Android app (`.apk`) for **The Golden Tree — Antiques & Resale Gallery** at `android-app/` matching the 5-tab customer experience in `03-mobile-app/` with Treasure Detail sheets and an interactive 9-stamp Collector's Club tracker.

**Architecture:** A single-activity Flutter Material 3 app (`android-app/`) using a dark-espresso & metallic-gold heritage theme, bundled `.webp` assets from `web-thumbs/`, `shared_preferences` for persistent favorites (`gt_saved`) and loyalty stamps (`gt_stamps`), and `url_launcher` / `share_plus` for native phone, maps, and contact sharing.

**Tech Stack:** Flutter (Dart), `shared_preferences`, `url_launcher`, `share_plus`, Android SDK (`flutter build apk --debug`).

**Spec:** [2026-12-28-golden-tree-android-app-design.md](file:///c:/Users/ethan/Downloads/The%20Golden%20Tree/docs/superpowers/specs/2026-12-28-golden-tree-android-app-design.md)

## Global Constraints

- App name: `The Golden Tree`; Android package: `com.chillvibez.goldentree`.
- Palette: `#14100C` background, `#1E1813` surface/cards, `#D4AF37` metallic gold primary, `#F3E2B3` warm cream text.
- Exactly 5 tabs: `Home`, `Treasures`, `Gallery`, `Gifts`, `Visit` (no extra Consignment or FAQ screens).
- All images bundled offline under `android-app/assets/images/`; no network font or image dependencies.
- Business details: `127 E. Maple St., Gladwin, MI 48624`, phone `989-256-3040`, hours `Mon – Sat: 11:00 AM – 5:00 PM`, `Closed Sundays`, `Private Showings by Appointment`.
- Never use ChillVibez Studios pink/purple/blue colors or replace Golden Tree logos; keep only the subtle `"Mobile Experience by ChillVibez Studios"` credit on the Visit tab.

## Review Focus

- Empty search or empty Saved filter in `Treasures` renders a clear empty state instead of a blank screen or crash.
- Corrupted or out-of-range `gt_stamps` (< 0 or > 9) in `SharedPreferences` clamps safely to `0..9`.
- Tapping `Call` or `Open in Maps` when no dialer/browser is available (e.g. emulator/headless test) fails gracefully with a SnackBar instead of an unhandled exception.
- Long treasure titles or narrow 320px viewports do not cause `RenderFlex` overflow in the 2-column grid or 4-column quick actions.
- All 18+ bundled asset paths resolve cleanly via `AssetImage` with zero missing-asset errors.

---

### Task 1: Flutter Project Scaffold, Assets, Dependencies & Theme

**Files:**
- Create: `android-app/pubspec.yaml`
- Create: `android-app/android/app/src/main/AndroidManifest.xml` (modify generated manifest for `<queries>` & app label)
- Create: `android-app/lib/theme/app_theme.dart`
- Assets: Copy required `.webp` images from `web-thumbs/` to `android-app/assets/images/` and `01-brand-assets/logo-circular-seal.png` to Android `mipmap-*` launcher icons.

**Interfaces:**
- Produces: `AppColors` (`background`, `surface`, `surfaceBorder`, `gold`, `cream`, `mutedCream`) and `AppTheme.darkTheme` (`ThemeData`).

- [ ] **Step 1: Scaffold Flutter project and copy bundled assets**
  Run `flutter create --org com.chillvibez --project-name golden_tree_app --platforms android android-app` from workspace root, then copy the 20 `.webp` assets (`logo-circular-seal.webp`, `logo-crest-badge.webp`, `golden-tree-hero.webp`, `gift-card-front.webp`, `loyalty-card-front.webp`, `qr-mobile-app.webp`, and the 14 `sample-*` `.webp` files) into `android-app/assets/images/`.
- [ ] **Step 2: Configure `pubspec.yaml` and `AndroidManifest.xml`**
  Add `shared_preferences`, `url_launcher`, and `share_plus` to `android-app/pubspec.yaml`, register `assets/images/`, set `android:label="The Golden Tree"`, and add `<queries>` for `tel` and `https` schemes in `AndroidManifest.xml`. Generate launcher icon PNGs from `01-brand-assets/logo-circular-seal.png` into `android/app/src/main/res/mipmap-*` using Python Pillow.
- [ ] **Step 3: Implement `AppColors` and `AppTheme.darkTheme` in `android-app/lib/theme/app_theme.dart`**
  Define the `#14100C` / `#1E1813` / `#D4AF37` / `#F3E2B3` Material 3 dark theme with serif display titles and high-contrast buttons/chips.
- [ ] **Step 4: Run `flutter pub get` and `flutter analyze`**
  Expected: 0 issues.

---

### Task 2: Domain Models, Offline Data & Persistent State

**Files:**
- Create: `android-app/lib/models/treasure.dart`
- Create: `android-app/lib/data/gallery_data.dart`
- Create: `android-app/lib/state/app_state.dart`
- Test: `android-app/test/app_state_test.dart`

**Interfaces:**
- Consumes: `shared_preferences`.
- Produces:
  - `enum TreasureCategory { style, home, rare }`
  - `class TreasureItem` (`id`, `category`, `title`, `price`, `assetPath`, `description`)
  - `class GalleryPhoto` (`title`, `subtitle`, `assetPath`, `isStudio`)
  - `class AppState extends ChangeNotifier` (`savedIds`, `stampCount`, `isUnlocked`, `toggleSaved(int id)`, `toggleStamp(int index)`, `resetStamps()`)

- [ ] **Step 1: Write failing unit tests in `android-app/test/app_state_test.dart`**
  Test `toggleSaved`, persistence across `AppState.load()`, `toggleStamp` (0..9), `isUnlocked` at 9, `resetStamps()`, and clamping out-of-range stored `gt_stamps`.
- [ ] **Step 2: Run `flutter test test/app_state_test.dart` to verify it fails**
  Expected: FAIL (missing files/symbols).
- [ ] **Step 3: Implement `TreasureItem`, `GalleryPhoto`, `gallery_data.dart`, and `AppState`**
  Populate all 10 catalog treasures (matching `03-mobile-app/app.js` IDs, titles, prices, categories, plus concise descriptions) and all 14 gallery samples (6 studio, 8 field captures).
- [ ] **Step 4: Run `flutter test test/app_state_test.dart`**
  Expected: PASS.

---

### Task 3: App Shell, Header & Home Tab

**Files:**
- Create: `android-app/lib/main.dart`
- Create: `android-app/lib/screens/home_screen.dart`

**Interfaces:**
- Consumes: `AppTheme`, `AppState`, `gallery_data.dart`.
- Produces: `GoldenTreeApp` & `AppShell` with 5-item `NavigationBar` (`Home`, `Treasures`, `Gallery`, `Gifts`, `Visit`), top brand bar (`logo-circular-seal.webp`, `"THE GOLDEN TREE"`, `"Gladwin, MI"` pill), and `HomeScreen(onNavigateTab: ValueChanged<int>, onLaunchPhone: VoidCallback)`.

- [ ] **Step 1: Implement `HomeScreen` in `android-app/lib/screens/home_screen.dart`**
  Include the Hero card (`golden-tree-hero.webp`, *"Discover something worth keeping."*, *"Timeless Treasures"*, *"127 E Maple St. • Mon–Sat 11 AM – 5 PM"*), 4 quick actions (*Browse Finds*, *Gallery*, *Gift Pass*, *Call Gallery*), and the Three Gallery Pillars (*Style & Sparkle*, *Home & Heritage*, *Rare Finds*).
- [ ] **Step 2: Implement `AppShell` and `GoldenTreeApp` in `android-app/lib/main.dart`**
  Wire up `AppState.load()`, `IndexedStack` for the 5 tabs, bottom `NavigationBar`, and safe URL/phone launcher helper with SnackBar fallback.

---

### Task 4: Treasures Tab & Treasure Detail Bottom Sheet

**Files:**
- Create: `android-app/lib/screens/treasures_screen.dart`
- Create: `android-app/lib/widgets/treasure_detail_sheet.dart`

**Interfaces:**
- Consumes: `AppState`, `TreasureItem`, `gallery_data.dart`.
- Produces: `TreasuresScreen(appState: AppState, onCallGallery: VoidCallback)` and `showTreasureDetailSheet(BuildContext, TreasureItem, AppState, VoidCallback onCallGallery)`.

- [ ] **Step 1: Implement `TreasureDetailSheet`**
  Display full-bleed `.webp` image, category badge, title, price, description, Save/Saved toggle button, and **"Call to Inquire"** primary gold CTA.
- [ ] **Step 2: Implement `TreasuresScreen`**
  Include search input, 5 filter chips (*All*, *Style & Sparkle*, *Home & Heritage*, *Rare Finds*, *Saved (n)*), 2-column grid with overflow-safe titles, Save toggle button, tap-to-open detail sheet, and a clean empty state when no items match.

---

### Task 5: Gallery, Gifts (Interactive 9-Stamp Tracker) & Visit Tabs

**Files:**
- Create: `android-app/lib/screens/gallery_screen.dart`
- Create: `android-app/lib/screens/gifts_screen.dart`
- Create: `android-app/lib/screens/visit_screen.dart`

**Interfaces:**
- Consumes: `AppState`, `gallery_data.dart`.
- Produces: `GalleryScreen`, `GiftsScreen`, `VisitScreen`.

- [ ] **Step 1: Implement `GalleryScreen`**
  Display the Gallery Highlights banner, *Studio Highlights* horizontal carousel (6 items), *Gallery & Field Captures* horizontal carousel (8 items), tap-to-enlarge photo dialog, and bottom `"Call Gallery: 989-256-3040"` CTA.
- [ ] **Step 2: Implement `GiftsScreen`**
  Display the interactive **Collector's Club 9-Stamp Tracker** (3×3 or 9-badge grid, tap to toggle stamp count, `"Benefit Unlocked ✓ — 15% OFF"` when 9/9, Reset button), Digital Gift Card preview (`gift-card-front.webp`), Loyalty Card preview (`loyalty-card-front.webp`), and Gallery Gift & App Pass QR card (`qr-mobile-app.webp`).
- [ ] **Step 3: Implement `VisitScreen`**
  Display `logo-crest-badge.webp`, Gladwin address/hours/private showings/phone, **Call 989-256-3040** button, **Open in Maps** button, **Share / Save Contact** button, and `"Mobile Experience by ChillVibez Studios"` footer.

---

### Task 6: Widget Tests, Static Analysis & Debug APK Build

**Files:**
- Create: `android-app/test/widget_test.dart`

- [ ] **Step 1: Write widget tests in `android-app/test/widget_test.dart`**
  Verify all 5 tabs render without overflow, searching/filtering in `Treasures` works (including empty state), tapping a treasure opens the detail sheet, and tapping stamps in `Gifts` updates the Collector's Club progress to `9 / 9`.
- [ ] **Step 2: Run `flutter analyze` and `flutter test`**
  Expected: `No issues found!` and all tests PASS.
- [ ] **Step 3: Build the Android APK**
  Run `flutter build apk --debug` in `android-app/` and verify `android-app/build/app/outputs/flutter-apk/app-debug.apk` exists.
