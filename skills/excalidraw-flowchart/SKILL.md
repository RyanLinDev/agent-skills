---
name: excalidraw-flowchart
description: "Build or audit dark-themed Excalidraw flowcharts: state machines, pipelines, control and interrupt flows, system blocks. Use when a request asks for an Excalidraw 流程图 / 架构图 / 状态机图, or to restyle, lint, or migrate an existing .excalidraw file to a consistent dark palette."
---

# Excalidraw Flowchart (Dark)

A measured spec for dark Excalidraw diagrams: one canvas color, eight semantic color groups, six type sizes, four stroke widths, and frames as the only layout primitive.

The numbers come from an audit of a 1,351-element Obsidian diagram (22 frames, 46 stroke colors, 27 fills, 25 font sizes, 170 single-character texts). That file is what a diagram looks like without a spec; the rules below are the same style cleaned up.

## Read what you need

- Palette, contrast, what each color is for → [references/dark-palette.md](references/dark-palette.md)
- JSON recipes for every element type → [references/element-recipes.md](references/element-recipes.md)
- Migrating a light or drifted diagram → [references/migration-map.md](references/migration-map.md)
- Starter file → `assets/flowchart-template.excalidraw`

## Non-negotiables

- Canvas `#121212`, `gridSize` 20; every element except a frame carries `frameId`
- Eight semantic color groups only; arrows and lines may also use `#e6e6e6` / `#9a9a9a`
- Font sizes 12 / 16 / 20 / 28 / 36 / 60 only; stroke widths 1 / 2 / 4 / 8 only
- One text per node, bound through `containerId`; never split a sentence into per-character texts
- Arrows bind at both ends; a cross-frame arrow is dashed and carries a label
- `roughness: 0`, `opacity: 100`, `fillStyle: "solid"`; `hachure` only for board or hardware regions tagged `customData.role = "hardware"`
- Fonts: `fontFamily: 4` for body and CJK (the Obsidian fourth font, set to a CJK face such as LXGW WenKai); `fontFamily: 3` (Cascadia) for code, registers, formulas

## Workflow

1. Read the file. For an Obsidian plugin `.md`, take `elements` from the fenced json block; for `.excalidraw`, read it directly.
2. Write the style contract below: decide the frames first, then the single main chain.
3. Build section by section — frames, then nodes and text, then arrows. Check bindings at the end of every section.
4. Run `python scripts/lint_excalidraw.py <file>` and fix until it reports zero.
5. Look at it: open in Obsidian or drag into excalidraw.com. Fix text overflow, arrows crossing nodes, and floating labels.
6. Deliver the `.excalidraw` file, the contract, and the lint result.

## Style contract

```text
SYSTEM: dark Excalidraw flowchart
CANVAS: #121212 / grid 20
INK: #e6e6e6
SEMANTICS: state green / stop red / input blue / variable purple / compute orange / note yellow / data teal
TYPE: 12 note · 16 secondary · 20 body · 28 section · 36 title · 60 display
FLOW: solid execution · dashed bypass · dotted signal
FRAMES: <list this diagram's sections>
MAIN CHAIN: <the one 8px chain, from where to where>
```

## Checklist

- [ ] Each frame does one job and is named so it reads without context
- [ ] Exactly one 8px main chain; branches never outweigh it
- [ ] Color appears only in semantic positions, never as decoration
- [ ] All text is readable at 100% zoom and not clipped by its container
- [ ] No arrow crosses a node; cross-frame arrows say where they go
- [ ] The legend frame lists only the semantics this diagram actually uses
