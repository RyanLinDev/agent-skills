---
name: excalidraw-flowchart
description: "Draw or revise dark-themed Excalidraw flowcharts: state machines, ISR paths, PID and PWM flows, firmware block diagrams. Use when a request mentions Excalidraw 流程图, 有感方波, 无刷电机固件流程图, BLDC flowchart, or asks to restyle, audit, or lint such an .excalidraw file."
---

# Excalidraw 流程图（深色）

为固件画 Excalidraw 流程图，或审阅、整改已有图。规范来自 `有感方波.md` 的实测（BLDC 有感方波六步换相，1351 个元素、22 个分区、浅底马卡龙），改成近黑深色并收敛色板。

## 先读哪份

- 配色、对比度、每种颜色管什么 → [references/dark-palette.md](references/dark-palette.md)
- 各类元素的 JSON 写法 → [references/element-recipes.md](references/element-recipes.md)
- 把旧图或浅色图迁过来 → [references/migration-map.md](references/migration-map.md)
- 骨架文件 → `assets/flowchart-template.excalidraw`

## 不可协商

- 画布 `#121212`，`gridSize` 20；除 frame 自身外，所有元素都要有 `frameId`
- 只用 8 组语义色，不新增色值；箭头/线另可用 `#e6e6e6`、`#9a9a9a`
- 字号只允许 12 / 16 / 20 / 28 / 36 / 60；线宽只允许 1 / 2 / 4 / 8
- 一个节点一个 text，且 `containerId` 指回容器；禁止把一句话拆成多个单字 text
- 箭头两端都要 `startBinding` / `endBinding`；跨 frame 用 `dashed` 并在标签里写明去向
- `roughness: 0`、`opacity: 100`、`fillStyle: "solid"`；只有硬件区允许 `hachure`
- 字体：中文与正文 `fontFamily: 4`（Obsidian 第四字体＝霞鹜文楷）；代码、寄存器、公式 `fontFamily: 3`（Cascadia）

## 工作流

1. 读图。插件 `.md` 取围栏 json 代码块里的 `elements`；`.excalidraw` 直接读。
2. 写 style contract（模板在下方），先定分区，再定主链。
3. 按 frame 分节生成：先 frame，再节点与文本，最后箭头。每节写完就自查一遍绑定。
4. 跑 `python scripts/lint_excalidraw.py <file>`，改到 0 违规。
5. 渲染校验：在 Obsidian 里打开，或把文件拖进 excalidraw.com 目测；本机若装有带 `render_excalidraw.py` 的渲染 skill，也可直接出 PNG。改到没有压字、穿框、悬空箭头为止。
6. 交付 `.excalidraw`、style contract 和 lint 结果。

## style contract

```text
SYSTEM: BLDC 固件流程图（深色）
CANVAS: #121212 / grid 20
INK: #e6e6e6
SEMANTICS: 状态·阶段 绿 / 中断·停机 红 / 配置·入口 蓝 / 变量·计数 紫 / 运算·PID 橙红 / 提示 黄 / 数据 青
TYPE: 12 注释 · 16 次级 · 20 正文 · 28 分区 · 36 图题 · 60 硬件大字
FLOW: solid 执行 · dashed 旁路 · dotted 信号
FRAMES: <本图分区清单>
MAIN CHAIN: <唯一一条 8 宽主链，从哪到哪>
```

## 检查清单

- [ ] 每个 frame 只讲一件事，名字能直接读（函数名或中文功能名）
- [ ] 主链唯一、用 8 宽；分支不抢主线视觉重量
- [ ] 颜色只出现在语义位置，没有装饰性用色
- [ ] 文本在 100% 缩放下可读，没有被容器截断
- [ ] 箭头不穿节点，跨区有文字说明
- [ ] 图示 frame 列出本图实际用到的语义色
