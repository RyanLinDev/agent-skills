# Element recipes

Every element needs: `id`, `type`, `x`, `y`, `width`, `height`, `angle`, `strokeColor`, `backgroundColor`, `fillStyle`, `strokeWidth`, `strokeStyle`, `roughness`, `opacity`, `groupIds`, `frameId`, `roundness`, `seed`, `version`, `versionNonce`, `isDeleted`, `boundElements`, `updated`, `link`, `locked`.

Use readable ids (`node_pchg`, `arrow_pchg_to_pid`) rather than random strings, so cross-section references stay checkable.

## Frame (section)

```json
{
  "id": "frame_process", "type": "frame", "x": 2400, "y": 0,
  "width": 1200, "height": 900, "angle": 0,
  "strokeColor": "#2e2e2e", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": null,
  "roundness": null, "seed": 31001, "version": 1, "versionNonce": 31001,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "name": "Process"
}
```

A frame's `frameId` must be `null`. Leave at least 200px between sections; do not nest.

## Node (rectangle + bound text)

```json
{
  "id": "node_start", "type": "rectangle", "x": 400, "y": 200,
  "width": 200, "height": 60, "angle": 0,
  "strokeColor": "#37b24d", "backgroundColor": "#12291a",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_process",
  "roundness": { "type": 3 }, "seed": 31002, "version": 1, "versionNonce": 31002,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_start" }],
  "updated": 1, "link": null, "locked": false
}
```

```json
{
  "id": "text_start", "type": "text", "x": 415, "y": 220,
  "width": 170, "height": 25, "angle": 0,
  "strokeColor": "#b2f2bb", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_process",
  "roundness": null, "seed": 31003, "version": 1, "versionNonce": 31003,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "text": "READY", "fontSize": 20, "fontFamily": 4,
  "textAlign": "center", "verticalAlign": "middle",
  "containerId": "node_start", "originalText": "READY", "lineHeight": 1.25
}
```

Sizes: width = measured text width + 60, height 60 for one line. Text starts 10px inside the container; widen the container rather than shrinking the text. Measure at the real font size — do not reuse one width for every node.

| Label | Text @20px | Width |
| --- | --- | --- |
| `Done` | 47 | 110 |
| `Enrich rows` | 99 | 160 |
| `Receive batch` | 120 | 180 |
| `Retry with backoff` | 158 | 220 |

A 220-wide box holding 100px of text leaves a 120px hole; that is the defect this rule removes. Ellipses and diamonds may run 20–40px wider because their outline eats the corners.

## Decision (diamond)

```json
{
  "id": "dec_check", "type": "diamond", "x": 420, "y": 340,
  "width": 160, "height": 100, "angle": 0,
  "strokeColor": "#f08c00", "backgroundColor": "#2b2410",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_process",
  "roundness": { "type": 2 }, "seed": 31004, "version": 1, "versionNonce": 31004,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_check" }],
  "updated": 1, "link": null, "locked": false
}
```

Keep the label to one short clause; if it needs more, split into a node plus branch labels.

## Start / end (ellipse)

```json
{
  "id": "start_entry", "type": "ellipse", "x": 400, "y": 80,
  "width": 160, "height": 60, "angle": 0,
  "strokeColor": "#e03131", "backgroundColor": "#2b1414",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_process",
  "roundness": null, "seed": 31005, "version": 1, "versionNonce": 31005,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false
}
```

## Arrow (bound at both ends)

```json
{
  "id": "arrow_start_to_check", "type": "arrow", "x": 600, "y": 230,
  "width": 140, "height": 0, "angle": 0,
  "strokeColor": "#e6e6e6", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 4, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_process",
  "roundness": { "type": 2 }, "seed": 31006, "version": 1, "versionNonce": 31006,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_arrow_start" }],
  "updated": 1, "link": null, "locked": false,
  "points": [[0, 0], [140, 0]],
  "lastCommittedPoint": null,
  "startBinding": { "elementId": "node_start", "focus": 0, "gap": 4 },
  "endBinding": { "elementId": "dec_check", "focus": 0, "gap": 4 },
  "startArrowhead": null, "endArrowhead": "triangle", "elbowed": false
}
```

The containers must list the arrow back:

```json
"boundElements": [
  { "type": "text", "id": "text_start" },
  { "type": "arrow", "id": "arrow_start_to_check" }
]
```

An arrow label is its own text element whose `containerId` is the arrow id.

Width: 4px for the main chain, 2px for branches. 8px is reserved for a single emphasis chain and is off by default — at 8px the head reads as a blob.

## Elbow arrow (cross-frame)

An arrow whose two ends live in different frames turns at right angles instead of cutting diagonally across the canvas. Bake the corners into `points` and set `elbowed: true`:

```json
{
  "id": "arrow_reject_retry", "type": "arrow", "x": 590, "y": 350,
  "width": -360, "height": 410, "angle": 0,
  "strokeColor": "#e6e6e6", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "dashed",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_recover",
  "roundness": null, "seed": 31008, "version": 1, "versionNonce": 31008,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_arrow_reject_retry" }],
  "updated": 1, "link": null, "locked": false,
  "points": [[0, 0], [0, 220], [-360, 220], [-360, 410]],
  "lastCommittedPoint": null,
  "startBinding": { "elementId": "node_reject", "focus": 0, "gap": 4 },
  "endBinding": { "elementId": "node_retry", "focus": 0, "gap": 4 },
  "startArrowhead": null, "endArrowhead": "triangle", "elbowed": true
}
```

Route it in the empty band between frames: drop out of the source, run horizontally, then drop into the target. Put the label on the horizontal run, above the line, never on a corner.

## Line (signal, bus, table)

```json
{
  "id": "line_signal", "type": "line", "x": 200, "y": 600,
  "width": 600, "height": 0, "angle": 0,
  "strokeColor": "#0c8599", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "dotted",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_hw",
  "roundness": null, "seed": 31007, "version": 1, "versionNonce": 31007,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "points": [[0, 0], [600, 0]]
}
```

## Legend

One `Legend` frame: a vertical stack of 40×20 swatches with 12px labels, listing only the semantics the diagram uses.
