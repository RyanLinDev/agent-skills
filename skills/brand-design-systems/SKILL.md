---
name: brand-design-systems
description: Design and implement polished web UIs in the measured visual systems of Vercel, Apple, Linear, Figma, Ramp, Mercury, Wise, OpenAI, Stripe, Notion, and Airbnb. Use when the user asks for a landing page, product interface, dashboard, marketing site, redesign, style direction, design tokens, component rules, or design critique in one of these styles, or asks which style fits a product.
icon: icon.png
---

# Brand Design Systems

These references are measured style systems, not official brand guidelines. Use them to create coherent interfaces and campaigns; do not copy proprietary assets, imply endorsement, or reproduce a brand's logo without a legitimate reason.

## Quick Start

1. Identify the product, audience, page type, desired mood, theme, and content assets.
2. If the user names a system, read only that reference file.
3. If no system is named, choose one from the selection table and state the choice in one sentence. Ask only when the product genuinely straddles two incompatible directions.
4. Write a short style contract before coding.
5. Implement the page as one coherent composition, not a collection of generic cards.
6. Render it and run the quality gate before delivering.

Never load all 11 references by default. One system per artifact.

## System Selection

| System | Mode | Choose when | Defining move |
| --- | --- | --- | --- |
| [Vercel](references/vercel.md) | Light | Developer tools, AI infrastructure, APIs, technical SaaS | Paper-white canvas, monochrome ink, mono labels, hairline rings |
| [Apple](references/apple.md) | Light | Premium hardware, consumer products, photography-led launches | Quiet white room, oversized product imagery, one blue action |
| [Linear](references/linear.md) | Dark | Developer productivity, issue tracking, dense product UI | Midnight surfaces, hairline borders, one acid-lime action |
| [Figma](references/figma.md) | Light | Creative tools, portfolios, communities, visual collaboration | White gallery wall, ultra-light display type, electric indigo |
| [Ramp](references/ramp.md) | Light | B2B finance, spend management, operational products | Editorial warm white, monochrome structure, neon highlighter |
| [Mercury](references/mercury.md) | Dark | Premium banking, fintech, trust-sensitive products | Alpine navy, graphite cards, ivory type, one cobalt action |
| [Wise](references/wise.md) | Light | Consumer fintech, transfers, global money products | Massive 900-weight type, moss ink, lime voltage |
| [OpenAI](references/openai.md) | Light | AI research, knowledge products, editorial technology | Research-notebook whitespace, monochrome ink, pill controls |
| [Stripe](references/stripe.md) | Light | Payments, infrastructure, developer platforms | Frosted cool white, 300-weight type, indigo ledger, 4px geometry |
| [Notion](references/notion.md) | Mixed | Workspaces, docs, knowledge management, productivity | Midnight hero stage followed by warm paper |
| [Airbnb](references/airbnb.md) | Light | Travel, marketplaces, photo-first consumer discovery | Photography-first grid, white space, coral action |

### Selecting Without a Brand

- Technical infrastructure: prefer Vercel for editorial clarity, Linear for dense product UI.
- Premium physical product: prefer Apple.
- Creative or community product: prefer Figma.
- Fintech: prefer Ramp for warm editorial B2B, Mercury for dark premium banking, Stripe for precise infrastructure, Wise for mass-market consumer money.
- AI or research: prefer OpenAI for restraint, Vercel for technical energy.
- Workspace or knowledge product: prefer Notion.
- Marketplace or travel: prefer Airbnb.

## Style Contract

Write this before implementation. Keep it visible while working.

```text
SYSTEM:
MODE:
ROLE IN PRODUCT:
CANVAS / SURFACE / INK / MUTED:
ACCENT + ALLOWED USES:
BORDER / RADIUS:
DISPLAY TYPE / BODY TYPE:
TYPE SCALE + TRACKING:
SECTION RHYTHM:
ELEVATION:
SIGNATURE ELEMENT:
FORBIDDEN MOVES:
```

Then translate the contract into semantic CSS custom properties. Do not scatter raw hex values or arbitrary radii through the stylesheet.

```css
:root {
  --canvas: ...;
  --surface: ...;
  --surface-raised: ...;
  --ink: ...;
  --ink-muted: ...;
  --accent: ...;
  --border: ...;
  --radius-control: ...;
  --radius-card: ...;
  --space-section: ...;
  --font-display: ...;
  --font-body: ...;
}
```

## Implementation Rules

### Composition

- Build one page-level narrative: navigation, hero, proof or product evidence, feature sequence, closing action, footer.
- Let one element carry the visual idea. It may be type, photography, a product screenshot, a data visualization, or a single accent—not all of them.
- Use a centered max-width container with full-bleed backgrounds. Do not box every section.
- Vary section density and surface. A page made only of equal cards feels generated.
- Use real, specific copy. Label mock data as sample data. Never ship lorem ipsum.
- Use one icon family and one stroke weight. Do not mix emoji, filled icons, and outline icons.

### Typography

- Use two core families; add at most one utility face (mono or editorial), for three total.
- Keep the reference's weight discipline. Many of these systems are defined by avoiding bold weights.
- Preserve the specified tracking at display sizes. Remove negative tracking from CJK glyphs.
- Body text should normally be 14–18px with 1.4–1.65 line-height.
- Keep prose measure around 60–75 characters.

### Color and Accent Budget

- One accent has one job. The primary action is usually the only saturated element in a viewport.
- Do not invent secondary accents, decorative gradients, or colored glows.
- Use ink, surface, and spacing for hierarchy before reaching for color.
- Meet WCAG AA for body text and interactive states.

### Geometry and Elevation

- Use the reference's radius vocabulary exactly. Do not round every element uniformly.
- Prefer borders and surface shifts over shadows. Use shadows only for the element types the reference permits.
- Keep control heights consistent within a region.
- Use an 8px spacing rhythm unless the reference specifies a 4px grid.

### Interaction and Accessibility

- Define hover, focus-visible, active, disabled, loading, empty, and error states.
- Focus rings must be visible and must not rely on color alone.
- Provide keyboard access, semantic landmarks, labels, and alternative text.
- Respect `prefers-reduced-motion`. Keep interface motion generally under 240ms.
- Do not use color alone to communicate selection, status, or validation.

### Responsive Behavior

- Preserve the system's character at mobile sizes; do not merely stack desktop cards.
- Collapse navigation into a compact sheet or single action row.
- Reduce display type proportionally without flattening the hierarchy.
- Let photography and product visuals crop intentionally. Avoid distorted images.
- Keep tap targets at least 44×44px.

## Brand Isolation

- Do not mix palettes, type rules, radii, or elevation from multiple systems.
- A hybrid may borrow information architecture from another reference, but all visual tokens must come from one base system.
- Do not reproduce a brand's logo, proprietary typeface, or distinctive copyrighted illustration unless the user owns or supplies it.
- Name the reference when presenting the result: “Vercel-style system” or “measured Stripe reference” is accurate; “official Vercel design” is not.

## Review Standard

When critiquing or revising:

1. Name the intended system and its signature.
2. Check whether the accent is scarce and purposeful.
3. Check whether hierarchy comes from scale, space, and contrast.
4. Check whether the radius and border rules are consistent.
5. Remove generic SaaS decoration before adding anything.
6. Give concrete replacement values, not vague praise.

## Quality Gate

- [ ] One named system governs the entire artifact.
- [ ] The accent appears only in the roles allowed by that system.
- [ ] Display type, body size, weight, and tracking match the reference.
- [ ] Radius values follow the reference's tiers.
- [ ] Borders and shadows follow the reference's elevation rule.
- [ ] Section rhythm is intentional and consistent.
- [ ] Real content and credible imagery replace placeholders.
- [ ] Mobile, tablet, and desktop compositions all preserve the hierarchy.
- [ ] Interactive states and keyboard focus are visible.
- [ ] The page does not look like a generic template with a new color swap.

## References

Load one:

- [Vercel](references/vercel.md)
- [Apple](references/apple.md)
- [Linear](references/linear.md)
- [Figma](references/figma.md)
- [Ramp](references/ramp.md)
- [Mercury](references/mercury.md)
- [Wise](references/wise.md)
- [OpenAI](references/openai.md)
- [Stripe](references/stripe.md)
- [Notion](references/notion.md)
- [Airbnb](references/airbnb.md)

## Source Material

The style measurements were extracted from the 11-image “Refero 设计系统速查” set:
[x-post-images-hd / 2026-12 / 01 Refero 设计系统速查](https://github.com/doublesq97-ui/x-post-images-hd/tree/main/2026-12/01%20Refero%20%E8%AE%BE%E8%AE%A1%E7%B3%BB%E7%BB%9F%E9%80%9F%E6%9F%A5).

The images describe measurements of public sites, captured 2026-12-03. They are independent references, not official brand guidelines.

