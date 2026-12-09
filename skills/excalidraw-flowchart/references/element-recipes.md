# 元素写法

所有元素都要有：`id`、`type`、`x`、`y`、`width`、`height`、`angle`、`strokeColor`、`backgroundColor`、`fillStyle`、`strokeWidth`、`strokeStyle`、`roughness`、`opacity`、`groupIds`、`frameId`、`roundness`、`seed`、`version`、`versionNonce`、`isDeleted`、`boundElements`、`updated`、`link`、`locked`。

`id` 用可读短名（`node_pchg`、`arrow_pchg_to_pid`），不要用随机串，跨节引用才查得动。

## frame（分区）

```json
{
  "id": "frame_pid", "type": "frame", "x": 2400, "y": 0,
  "width": 1200, "height": 900, "angle": 0,
  "strokeColor": "#2e2e2e", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": null,
  "roundness": null, "seed": 31001, "version": 1, "versionNonce": 31001,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "name": "PID"
}
```

frame 的 `frameId` 必须是 `null`。分区之间留 200px 以上空隙，不嵌套。

## 节点（矩形 + 绑定文本）

```json
{
  "id": "node_pchg", "type": "rectangle", "x": 400, "y": 200,
  "width": 200, "height": 60, "angle": 0,
  "strokeColor": "#37b24d", "backgroundColor": "#12291a",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_pid",
  "roundness": { "type": 3 }, "seed": 31002, "version": 1, "versionNonce": 31002,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_pchg" }],
  "updated": 1, "link": null, "locked": false
}
```

```json
{
  "id": "text_pchg", "type": "text", "x": 415, "y": 220,
  "width": 170, "height": 25, "angle": 0,
  "strokeColor": "#b2f2bb", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_pid",
  "roundness": null, "seed": 31003, "version": 1, "versionNonce": 31003,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "text": "PCHG_STAGE", "fontSize": 20, "fontFamily": 4,
  "textAlign": "center", "verticalAlign": "middle",
  "containerId": "node_pchg", "originalText": "PCHG_STAGE", "lineHeight": 1.25
}
```

尺寸约定：单行节点 120–360 × 35–60；文本 `x/y` 取容器内边距 10px 起；`width` 不小于文本实际宽度，宁可加宽容器。

## 判断（菱形）

```json
{
  "id": "dec_freq", "type": "diamond", "x": 420, "y": 340,
  "width": 160, "height": 100, "angle": 0,
  "strokeColor": "#f08c00", "backgroundColor": "#2b2410",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_pid",
  "roundness": { "type": 2 }, "seed": 31004, "version": 1, "versionNonce": 31004,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_freq" }],
  "updated": 1, "link": null, "locked": false
}
```

菱形里的文字 ≤ 8 个汉字或 12 个字符，超了就拆成节点 + 分支标签。

## 起止 / 硬件节点（椭圆）

```json
{
  "id": "start_isr", "type": "ellipse", "x": 400, "y": 80,
  "width": 160, "height": 60, "angle": 0,
  "strokeColor": "#e03131", "backgroundColor": "#2b1414",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_pid",
  "roundness": null, "seed": 31005, "version": 1, "versionNonce": 31005,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false
}
```

## 箭头（两端绑定）

```json
{
  "id": "arrow_pchg_to_pid", "type": "arrow", "x": 600, "y": 230,
  "width": 140, "height": 0, "angle": 0,
  "strokeColor": "#e6e6e6", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 8, "strokeStyle": "solid",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_pid",
  "roundness": { "type": 2 }, "seed": 31006, "version": 1, "versionNonce": 31006,
  "isDeleted": false,
  "boundElements": [{ "type": "text", "id": "text_arrow_pchg" }],
  "updated": 1, "link": null, "locked": false,
  "points": [[0, 0], [140, 0]],
  "lastCommittedPoint": null,
  "startBinding": { "elementId": "node_pchg", "focus": 0, "gap": 4 },
  "endBinding": { "elementId": "node_pid", "focus": 0, "gap": 4 },
  "startArrowhead": null, "endArrowhead": "triangle", "elbowed": false
}
```

容器侧也要登记这条箭头：

```json
"boundElements": [
  { "type": "text", "id": "text_pchg" },
  { "type": "arrow", "id": "arrow_pchg_to_pid" }
]
```

箭头标签是另一个 text，`containerId` 指向箭头 id。

## 线（波形、总线、表格）

```json
{
  "id": "line_vbus", "type": "line", "x": 200, "y": 600,
  "width": 600, "height": 0, "angle": 0,
  "strokeColor": "#0c8599", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "dotted",
  "roughness": 0, "opacity": 100, "groupIds": [], "frameId": "frame_hw",
  "roundness": null, "seed": 31007, "version": 1, "versionNonce": 31007,
  "isDeleted": false, "boundElements": [], "updated": 1, "link": null, "locked": false,
  "points": [[0, 0], [600, 0]]
}
```

## 图例

一个 `图示` frame，竖排若干「色块 + 12 号说明」，色块用 40×20 的矩形，只列本图实际用到的语义色。
