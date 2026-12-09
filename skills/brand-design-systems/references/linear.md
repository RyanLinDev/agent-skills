# Linear

**System:** `midnight precision instrument`
**Mode:** Dark
**Use for:** developer productivity, issue tracking, product operations, dense dashboards, technical SaaS.

## Core Tokens

| Role | Value |
| --- | --- |
| Canvas | `#08090a` Void |
| Card / nav | `#0f1011` Carbon |
| Elevated / deeper panel | `#161718` Obsidian |
| Border / ghost outline | `#23252a` Graphite |
| Stronger hairline | `#383b3f` Smoke |
| Muted text | `#62666d` Ash / `#8a8f98` Fog |
| Secondary heading | `#d0d6e0` |
| Primary type | `#ffffff` Paper |
| Accent | `#e4f222` Acid Lime |
| Success | `#27a644` Pulse Green |
| Secondary accents | `#eb5757` Coral, `#02b8cc` Teal, `#6366f1` Iris, `#8b5cf6` Lavender |

Acid lime is a scarce action signal. Secondary accents are for tags, small state markers, and restrained data visualization—not additional button colors.

## Type

**Families:** Inter Variable with `cv01`, `ss03`, and `zero`; Berkeley Mono or JetBrains Mono for technical labels.

| Role | Size / line-height / tracking / weight |
| --- | --- |
| Display | 72px / 1.0 / -0.022em / 510 |
| Heading large | 64px / 1.0 / -0.022em / 510 |
| Heading | 48px / 1.0 / -0.022em / 510 |
| Heading small | 32px / 1.13 / -0.022em / 510 |
| Subheading | 24px / 1.33 / -0.012em / 510 |
| Body | 16px / 1.5 / normal / 400 |
| Caption | 13px / 1.2 / normal / 400 |

Weights sit between 400 and 510, with 590 as an absolute ceiling. Heavy bold breaks the instrument-panel character.

## Layout and Geometry

- Max width: 1200px.
- Section rhythm: 96px.
- Spacing ladder: 8 / 12 / 24 / 96px.
- Card padding: 24px.
- Card radius: 12px.
- Button radius: 6px.
- Badge radius: 4px.
- Input radius: 6px.
- Pills: 9999px.
- Hairlines: 0.5px or 1px; use inner shadows rather than drop shadows.
- Cards use Carbon `#0f1011`; a nested or elevated panel may lift to Obsidian `#161718`.
- Navigation: about 56px (illustrative), compact 8px 12px links.

## Components

- Primary action: lime fill, Void text, 6px radius, 10px 16px, 14px/510. Exactly one per view.
- Secondary action: transparent, `#23252a` outline, 14px/400.
- Navigation pill: translucent white `rgba(255,255,255,0.05)`, `#d0d6e0` text.
- Sign-up pill: white fill, Void text, 9999px, 13px/510.
- Card: Carbon `#0f1011`, 12px radius, subtle inner hairline, 24px padding, no outer shadow.

## Composition

Build a dark control-room page with hairline dividers and restrained technical detail. Dense product screenshots, small labels, and precise dividers are appropriate. Keep the hero short and sharp; use one lime CTA, not lime decoration. Avoid atmospheric glows unless they are extremely subtle and support the product image.

## Do

- Keep display and most UI type between 400 and 510; 590 is only for 17px+ body emphasis.
- Use negative tracking at 48px and above.
- Use only the 12 / 6 / 9999 radius tiers for cards, buttons, and pills.
- Use hairline borders and value shifts for depth.
- Keep the spacing rhythm tight and systematic.

## Don't

- Don't use bold or black weights.
- Don't put lime on secondary actions or decoration.
- Don't introduce another saturated action color.
- Don't use 16px+ card radii.
- Don't add soft drop shadows or glossy glass panels.

## Source

Measured from Refero Styles, captured 2026-12-03; this is an independent reference, not official Linear guidance.

