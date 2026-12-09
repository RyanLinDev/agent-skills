# Dark palette

Canvas `#121212`. Eight semantic groups, one per role. A node always uses a fill, stroke, and text color from the same group.

| Role | fill | stroke | text | Text contrast |
| --- | --- | --- | --- | --- |
| Neutral | `#1a1a1a` | `#2e2e2e` | `#e6e6e6` | 13.94 |
| State / success | `#12291a` | `#37b24d` | `#b2f2bb` | 12.01 |
| Stop / error | `#2b1414` | `#e03131` | `#ffc9c9` | 11.91 |
| Input / config | `#101f33` | `#1971c2` | `#a5d8ff` | 10.95 |
| Variable / counter | `#1e1633` | `#7048e8` | `#d0bfff` | 10.33 |
| Compute / transform | `#2e1616` | `#ff6b6b` | `#ffc9c9` | 11.63 |
| Note / warning | `#2b2410` | `#f08c00` | `#ffec99` | 13.00 |
| Data / result | `#0c2b2e` | `#0c8599` | `#99e9f2` | 10.92 |

Strokes sit at 3.37–7.54 against `#121212`: enough for borders and arrows, never for text.

## When to use which

- **State / success**: states, stages, mode bits, completed transitions.
- **Stop / error**: faults, aborts, error exits, interrupt entry points.
- **Input / config**: initialization, register or parameter setup, entry functions.
- **Variable / counter**: assignment, increment, flags, state variables being written.
- **Compute / transform**: arithmetic, lookup, control math, comparisons that produce a value.
- **Note / warning**: preconditions, timing requirements, easy-to-miss constraints.
- **Data / result**: return values, snapshots, outputs, payloads.
- **Neutral**: ordinary statements, unclassified nodes, container defaults.

## Rules

- Fill is background only; semantics live in stroke + text. Never mix groups within one node.
- Arrows and lines may use neutral ink: `#e6e6e6` for the main chain, `#9a9a9a` for secondary. These are not new semantic colors.
- Text elements set `strokeColor` (the glyph color) and leave `backgroundColor` transparent.
- Keep at most two saturated groups visible per viewport; the main chain stays neutral plus one semantic.
- To add a role, extend this table and the whitelist in `scripts/lint_excalidraw.py` in the same change.

## Not allowed

- Gradients, glows, shadows.
- Red for ordinary flow, green for failures.
- Two near-duplicate values of one hue (for example `#e03131` next to `#ef4444`).
