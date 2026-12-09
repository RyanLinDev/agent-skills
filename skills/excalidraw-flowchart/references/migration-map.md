# Migrating an existing diagram

Use this when a diagram already exists in light theme, or when it drifted. The reference audit behind this spec found: 1,351 elements, 22 frames, 46 stroke colors, 27 fills, 25 font sizes, 170 single-character texts, 14 nested frames, 69 unbound arrows, 127 elements outside any frame.

Work in this order: colors → merged text → frame assignment → arrow bindings → sizes and widths → lint → visual pass. Run the linter after every step; the violation count should fall monotonically.

## Colors

### Stroke and text

| Old | New | Note |
| --- | --- | --- |
| `#1e1e1e` `#000000` `#111111` | `#e6e6e6` (text) / `#2e2e2e` (border) | split by element type |
| `#bbb` `#a0a0a0` `#374151` `#343a40` | `#9a9a9a` | secondary text |
| `#2f9e44` `#22c55e` `#86efac` `#bbf7d0` `#047857` | `#37b24d` | green |
| `#e03131` `#c2255c` `#b30505` `#991b1b` `#ef4444` `#fca5a5` `#8f3131` | `#e03131` | red |
| `#1971c2` `#4a9eed` `#93c5fd` `#bfdbfe` `#3b82f6` `#2489ca` `#1070b3` `#0877b9` `#3c99d4` `#1387b9` `#1e3a5f` | `#1971c2` | blue |
| `#6741d9` `#9775fa` `#a5b4fc` `#4c1d95` `#4c6ef5` | `#7048e8` | purple |
| `#f08c00` `#f59e0b` `#fbbf24` `#c2410c` `#b45309` `#fed7aa` `#fef3c7` | `#f08c00` | yellow |
| `#0c8599` `#06b6d4` `#99e9f2` | `#0c8599` | teal |

### Fills

| Old | New |
| --- | --- |
| `#b2f2bb` | `#12291a` |
| `#ffc9c9` | `#2b1414` |
| `#a5d8ff` | `#101f33` |
| `#d0bfff` | `#1e1633` |
| `#ff8787` | `#2e1616` |
| `#ffec99` | `#2b2410` |
| `#0c8599` | `#0c2b2e` |
| dark cards such as `#252538` `#1e1e1e` `#1e1e2e` `#2d1b69` | `#1a1a1a` |
| `#ffffff` | `transparent` |

Text elements: change only `strokeColor`, set `backgroundColor` to `transparent`.

## Structure

1. **Merge characters.** Adjacent single-character texts inside one container become one text, in x order, bound to that container. Check the order first so two lines do not collapse into one.
2. **Flatten frames.** A container frame that swallows other frames keeps only its own content; move the children out and shrink it.
3. **Bind arrows.** For each unbound arrow, pick the nearest start and end container by geometry, write `startBinding` / `endBinding`, and register the arrow in both containers' `boundElements`.
4. **Assign frames.** Elements without `frameId` go to the frame they sit in; genuinely cross-cutting notes get a `Legend` or `Notes` frame.
5. **Snap type sizes.** 11.98→12, 19.97→20, 28.99→28, 58.79→60; drop anything outside 12/16/20/28/36/60.
6. **Snap widths.** 0.5→1, 3→4; otherwise nearest of 1/2/4/8. Collapse 8 to 4 unless it is the one emphasis chain — a 4px main chain with 2px branches reads better than 8px everywhere.
7. **Text roughness.** Set `roughness: 0` on every text element; roughness has no visual effect on text and only adds lint noise.
8. **Tighten nodes.** Recompute every rectangle and ellipse as text width + 60. Legacy diagrams reuse one 220-wide box for labels that need 100; the linter flags anything over 100px of slack (R11).
9. **Route cross-frame arrows.** Any arrow whose ends sit in different frames becomes elbowed, dashed, and labelled (R12). Bake the corners into `points`, run the horizontal leg in the gap between frames, and keep the label on that leg.
