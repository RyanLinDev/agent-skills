# Figma

**System:** `white gallery wall with a single indigo spotlight`
**Mode:** Light
**Use for:** creative tools, design communities, portfolios, visual collaboration, community-led products.

## Core Tokens

| Role | Value |
| --- | --- |
| Canvas | `#ffffff` Paper White |
| Primary ink | `#000000` Ink Black |
| Secondary surface | `#e2e2e2` Soft Mist |
| Muted text | `#595959` Graphite |
| Primary accent | `#4d49fc` Electric Indigo |
| Brand accents | `#00b6ff` cyan, `#24cb71` green, `#ff7237` orange |
| Illustration pastels | `#e4ff97`, `#c4baff`, `#ffc9c1`, `#c7f8fb` |
| Graphic accents | `#33dfdf`, `#b98e01` |

The UI chrome stays monochrome. Chromatic color belongs to the logo, CTA, community work, or illustration. Use one indigo CTA per viewport; never tint secondary controls.

## Type

**Families:** Figma Sans and Figma Mono. Use Inter and JetBrains Mono as substitutes.

| Role | Size / line-height / tracking / weight |
| --- | --- |
| Display | 72px / 1.1 / -0.02em / 330 |
| Heading large | 56px / 1.1 / -0.015em / 330–340 |
| Heading | 24px / 1.35 / -0.01em / 400 |
| Body | 18px / 1.4 / -0.01em / 340 |
| Body small | 16px / 1.45 / -0.007em / 340 |
| Caption | 12px / 1.3 / 0.04em / 340 |

Ultra-light display type is the signature. Do not “fix” 320–340 weight by bolding it.

## Layout and Geometry

- Max width: 1200px.
- Section gap: 80–120px.
- Card padding: 16–24px.
- Element gap: 12–16px.
- Radius tiers: 2px fine UI, 8px controls/inputs, 16px cards, 50px pills.
- Only the floating hero card may use `0 24px 70px rgba(0,0,0,0.10)`.
- Grid cards have no shadow.
- Navigation: 64px, white, 16px/400.

## Components

- Primary CTA: indigo fill, white text, 50px radius, 10px 20px, 16px/480.
- Ghost navigation button: transparent, black text, 1px black border, 8px radius, 8px 18px, 16px/400.
- Navigation pill: black fill, white text, 50px radius, 8px 18px, 16px/400.
- Card: white, 16px radius, 24px padding; no shadow unless it is the single floating hero card.
- Input: 8px radius, fine border.

## Composition

Use a white gallery wall and give artwork, product screenshots, or community content most of the visual weight. Headlines can be very large and very light. Keep secondary chrome thin and monochrome. A single object may float with a broad soft shadow; everything else stays flat.

## Do

- Use 320–340 weight for 56–72px display type.
- Keep the primary and pill radius at 50px.
- Use 8px for ghost controls and inputs.
- Use 16px for cards and 2px for fine details.
- Reserve saturated color for CTAs, the logo, and expressive content.

## Don't

- Don't use more than one indigo CTA per viewport.
- Don't color secondary buttons.
- Don't use bold body or heading weights above 520 for normal UI.
- Don't put shadows on grid cards.
- Don't use pill radii on cards or inputs.
- Don't turn the page into a generic black-and-white SaaS template; the ultra-light type and gallery scale are essential.

## Source

Measured from Refero Styles, captured 2026-12-03; this is an independent reference, not official Figma guidance.

