---
name: "The Golden Tree — Antiques & Resale Gallery"
description: "Warm museum-gallery editorial Material 3 mobile design system in deep espresso, warm charcoal, and molten metallic gold for The Golden Tree in Gladwin, Michigan."
---

## Overview

The Golden Tree — Antiques & Resale Gallery is a luxury, warm heritage Android mobile application (390x844 Material 3 mobile layout) for a curated antiques and resale gallery at 127 E. Maple St., Gladwin, MI 48624. The design system evokes a quiet, museum-gallery editorial atmosphere: deep espresso grounds, warm charcoal cards framed by hairline gold borders, molten metallic gold accents, and classic serif typography paired with restrained modern UI controls.

## Colors

The palette anchors on **Deep Espresso** (`#14100C`) as the primary canvas and **Warm Charcoal** (`#1E1813`) for elevated surface cards, paired with **Molten Gold** (`#D4AF37`) for primary calls to action and active states. **Crisp Ivory** (`#FAF4E6`) carries primary headings and labels, while **Warm Champagne** (`#F3E2B3`) supports editorial body copy and secondary metadata.

- **Primary (`#D4AF37`):** Molten metallic gold used for primary action buttons, active navigation indicators, and selected filter chips, paired with Deep Espresso (`#14100C`) text.
- **Surfaces (`#14100C`, `#1E1813`, `#282019`):** Deep Espresso ground stepping outward to Warm Charcoal cards and elevated modal sheets, separated by 1px hairline gold borders (`rgba(212, 175, 55, 0.28)`).
- **Text (`#FAF4E6`, `#F3E2B3`):** Crisp Ivory for high-contrast titles and values; Warm Champagne for descriptions and secondary labels.

```yaml
colors:
  deep-espresso: "#14100C"
  warm-charcoal: "#1E1813"
  molten-gold: "#D4AF37"
  gold-highlight: "#FFF7CE"
  gold-shadow: "#9E6310"
  crisp-ivory: "#FAF4E6"
  warm-champagne: "#F3E2B3"
  primary: "#D4AF37"
  on-primary: "#14100C"
  primary-container: "#3C2F00"
  on-primary-container: "#FFEFCC"
  secondary: "#BEAA74"
  on-secondary: "#241A00"
  surface: "#14100C"
  surface-container-lowest: "#0F0C09"
  surface-container-low: "#19140F"
  surface-container: "#1E1813"
  surface-container-high: "#282019"
  surface-container-highest: "#332920"
  on-surface: "#FAF4E6"
  on-surface-variant: "#F3E2B3"
  outline: "#7F7663"
  outline-variant: "#4D4635"
  error: "#FF897D"
  on-error: "#410002"
```

## Typography

Three Google Fonts establish the editorial hierarchy: **Cinzel** (flared classic serif) for the gallery wordmark, section headers, and hero titles; **Cormorant Garamond** (italic editorial serif) for the brand tagline *"Discover something worth keeping."* and curatorial notes; and **Inter** for UI labels, filter chips, prices, and body copy.

Icons: Use crisp, thin-stroke (1.5px) inline `<svg>` vector line icons in metallic gold or warm champagne; do not use emojis or icon fonts.

```yaml
typography:
  display-lg:
    fontFamily: "Cinzel"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 42px
    letterSpacing: 1.5px
  display-lg-mobile:
    fontFamily: "Cinzel"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: 1.2px
  headline-lg:
    fontFamily: "Cinzel"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: 1px
  headline-md:
    fontFamily: "Cinzel"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0.8px
  headline-sm:
    fontFamily: "Cinzel"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.6px
  editorial-italic:
    fontFamily: "Cormorant Garamond"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.3px
  editorial-sm:
    fontFamily: "Cormorant Garamond"
    fontSize: 15px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.2px
  title-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0.1px
  body-sm:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 17px
    letterSpacing: 0.15px
  label-lg:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.4px
  label-md:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.3px
  label-sm:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.4px
```

## Layout & Spacing

Designed for a 390x844 Material 3 Android mobile viewport with generous breathing room, 16px horizontal page margins, and a strict 4px/8px spatial grid. Interactive touch targets (buttons, navigation tabs, filter chips, favorite toggles) maintain a minimum 48dp (48px) height or hit area.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 28px
  page-margin: 16px
```

## Elevation & Depth

Depth is achieved through **tonal layering** and **hairline metallic-gold borders** (`1px solid rgba(212, 175, 55, 0.28)`), never neon glow or heavy drop shadows. Surface cards sit on Warm Charcoal (`#1E1813`) over Deep Espresso (`#14100C`), while modal bottom sheets step up to `#282019` with a subtle top gold border and dark backdrop scrim.

## Shapes

Cards and containers use refined, softly rounded Material 3 corners (`12px`–`20px`), while filter chips, status pills, and primary action buttons use full pill radii (`9999px`) or `12px` architectural corners for grid action tiles.

```yaml
rounded:
  sm: 8px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Transitions are quiet, weighted, and deliberate—never flashy or looping. Interactive press and hover states respond in `150ms`, while bottom sheets enter smoothly over `260ms`.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 260ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 180ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Warm, knowledgeable, and unhurried—like a trusted museum curator or family estate jeweler in Gladwin, Michigan.
- **Formatting:** Prices use tabular figures (`$1,250`, `$480`); hours and phone numbers follow consistent formatting (`Mon – Sat: 11:00 AM – 5:00 PM`, `989-256-3040`).
- **Restraint:** No emojis, no exclamation-heavy sales hype, no neon glows, and no generic placeholder copy.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Modal** → `@components/modal.html` — `modal-standard`, `modal-alert`, `modal-drawer`
- **Searchbar** → `@components/searchbar.html` — `searchbar-standard`, `searchbar-with-suggestions`

## Do's and Don'ts

- **Do** use thin-stroke (1.5px) inline SVG vector icons in metallic gold or warm champagne.
- **Do** enforce 48px minimum touch targets on all buttons, nav items, and interactive rows.
- **Do** use hairline gold borders (`border border-molten-gold/30`) for card separation and outlined buttons.
- **Don't** use emojis anywhere in the UI.
- **Don't** use neon glows, bright saturated gradients, or backdrop blur glassmorphism.
