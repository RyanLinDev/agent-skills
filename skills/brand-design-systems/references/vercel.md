# Vercel

**System:** `typeset terminal on white paper`
**Mode:** Light
**Use for:** developer tools, AI infrastructure, APIs, technical SaaS, documentation-adjacent marketing.

## Core Tokens

| Role | Value |
| --- | --- |
| Canvas | `#fafafa` Paper White |
| Surface | `#ffffff` Pure White |
| Border | `#ebebeb` Hairline |
| Ink | `#171717` Carbon |
| Body | `#4d4d4d` Obsidian |
| Muted | `#666666` Stone |
| Disabled | `#c9c9c9` Ash |
| Accent | `#297a3a` Terminal Green |
| Absolute black | `#000000` only for the triangle/logo or CLI punctuation |
| Hero gradient | `#00ff95 → #ffd000 → #ff1744 → #9500ff → #00e5ff` |
| Feature-card gradient | `#ffdc30 → #38a2ff` Solar Edge |

Use only the three ink levels `#171717`, `#4d4d4d`, and `#666666`. The hero spectrum is the only large chromatic gesture; the yellow-blue Solar Edge gradient is reserved for a feature card. Terminal green is for confirmation, links, and small success labels.

## Type

**Families:** Geist Sans for reading, Geist Mono for labels and commands. Open-source substitutes: Inter and JetBrains Mono.

| Role | Size / line-height / tracking / weight |
| --- | --- |
| Display | 64px / 1.0 / -0.06em / 400–450 |
| Heading large | 56px / 1.0 / -0.06em / 450 |
| Heading | 30px / 1.1 / -0.05em / 400 |
| Body | 16px / 1.5 / normal / 400 |
| Caption | 13px / 1.54 / normal / 400 |
| Eyebrow | 11px mono / 1.5 / 0.071em / 400–500, uppercase |

Mono owns every label, metadata line, command, and status. Sans never impersonates a label.

## Layout and Geometry

- Max width: 1280px.
- Grid: 4px.
- Section rhythm: 96–128px.
- Navigation: 64px, blurred paper-white background, no bottom divider.
- Cards/buttons: 6px radius.
- Navigation details: 2px radius.
- Pills: 9999px, navigation only.
- Page canvas, white card surface, and occasional inverted `#171717` panel.
- Depth comes from hairline rings, not drop shadows.

## Components

- Filled button: Carbon `#171717`, white text, 6px radius, 12px 20px padding, 14px/400.
- Ghost button: transparent, Obsidian text, hairline border, 6px radius.
- Navigation pill: white or transparent, 9999px, compact 12px horizontal padding.
- Bordered card: white surface, 16px padding, double hairline ring around the surface.
- Inverted card: `#171717`, white type, used sparingly.
- CLI panel: white, 1px hairline, 6px radius, Geist Mono 12px; commands use a prefix, successful lines use terminal green.
- Logo/triangle: the only element allowed to be pure `#000000`; keep it a flat silhouette.

## Composition

Put the headline on paper, not in a card. Use asymmetric negative space and crisp rules. A hero may include one code/terminal artifact, a restrained product screenshot, or the spectrum. Everything else remains monochrome. Sections should feel typeset, not decorated.

## Do

- Use hairlines and surface shifts instead of shadows.
- Keep display headings at weight 400–450.
- Use mono uppercase for eyebrows and metadata.
- Keep rectangular cards and buttons at 6px.
- Maintain a calm 96–128px section rhythm.

## Don't

- Don't use pure black for ordinary text or buttons.
- Don't introduce colors beyond terminal green, the hero spectrum, and Solar Edge.
- Don't use 8px+ radii on rectangular cards.
- Don't add drop shadows, glassmorphism, or glowing borders.
- Don't use bold display type or sans-serif labels.

## Source

Measured from Refero Styles, captured 2026-12-03; this is an independent reference, not official Vercel guidance.

