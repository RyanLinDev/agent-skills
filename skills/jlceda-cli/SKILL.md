---
name: jlceda-cli
description: 通过嘉立创EDA专业版（lceda-pro）或 EasyEDA Pro 桌面客户端内置 CLI 自动化打开项目、查询扩展 API、编辑原理图与 PCB、检查 DRC、导出网表/BOM/Gerber/STEP/截图，并生成 .eprj3 文件。Use when the user mentions 嘉立创CLI、LCEDA CLI、EasyEDA Pro CLI、invoke、session、doc api，或要求用脚本驱动嘉立创EDA专业版桌面客户端。桌面客户端在线版不支持这些能力。
disable-model-invocation: true
---

# 嘉立创EDA专业版 CLI

把已安装的嘉立创EDA专业版桌面客户端当作可编程后端。先发现命令和 API，再操作会话，最后验证磁盘产物。

## 先做环境探测

1. 嘉立创国内版可执行文件通常为 `lceda-pro`，国际版为 `easyeda-pro`。Windows 常见位置包括 `D:/lceda-pro/lceda-pro.exe` 和 `C:/Program Files/easyeda-pro/easyeda-pro.exe`；也先查 `PATH`。
2. 第一次使用或版本不确定时运行：

   ```powershell
   <client>.exe --help
   <client>.exe doctor
   ```

3. `--help` 会打印实际版本。命令、选项、API 签名和文件字段若与网页文档冲突，以本机输出为准。
4. `doctor` 返回 `connected:false` 只表示当前没有编辑器窗口。需要新窗口时运行 `open`；`versionMatch:false` 时重启客户端，仍不一致再升级。不要自行下载安装客户端。
5. 浏览器版/在线版不支持本文的 session 与本地 bridge。遇到只能由 GUI 完成的步骤（例如导入 `.eext`）时交给用户。

PowerShell 可能无法用 `$x = & lceda-pro ...` 或普通 `>` 捕获输出。优先用支持捕获的终端；否则用 `| Out-String`，或 `Start-Process -Wait -RedirectStandardOutput/-RedirectStandardError` 写入临时文件后再读 JSON。

## 操作前必须确认

执行前确认四件事，不能自行编造：

- 目标项目路径或要打开的项目；
- 要创建、修改或导出的内容；
- 修改现有项目还是新建项目；
- 需要用户决定的名字、描述、材料、参数等业务值。

不要自动切换全局运行模式（`mode switch`）。需要半离线/离线切换时先征得同意。

## 安全与会话规则

- `.eprj3` 是双向同步的文件夹项目。优先通过编辑器 API 修改；不要一边让编辑器保存、一边并发手改磁盘文件。
- 文件写入仅限客户端许可的项目目录。先用 `eda.sys_FileSystem.getProjectsPaths()` 确认根目录，路径使用正斜杠 `/`。
- 一个编辑器窗口就是一个 session。`session list` 会显示 `origin`；只关闭自己创建的 `cli` 会话。
- 完成后对自己的会话运行 `session close --session <id> --destroy`。不要关闭或 abort `user` 会话，除非用户明确要求。
- `session abort` 会丢弃未保存编辑，只作为最后手段。
- 导出通常不会覆盖同名文件。优先新建输出目录；不要擅自删除用户已有文件。
- 下单 API 会生成真实订单数据，不能当作预览。用户未确认前不要调用下单 API，也不要打开订单页；停在制造文件导出即可。

## 命令地图

先用帮助发现准确语法：

```powershell
<client> --help
<client> --search <keyword>
<client> <command> --help
```

常用命令：

```powershell
<client> doctor
<client> open [--path <project.eprj3>] [--headless true|false]
<client> session list
<client> session close --session <id> --destroy

<client> doc api --search <english-keyword>
<client> doc api --class-name <Class>
<client> doc api --class-name <Class> --method-name <method>
<client> doc api --class-name <Enum>

<client> doc format --search <keyword>
<client> doc format --class-name <RecordType>
<client> format validate --file <path>

<client> invoke --session <id> --code-file <script.js>
<client> invoke --session <id> --code-file <script.js> --args '<json>' --timeout <ms>
```

先用 `doc api --search` 找到准确类名，再逐级读取类、方法、枚举。不要猜 API 签名。`doc external` 才需要 session，且只查询扩展注入的接口。

## `invoke` 契约

- `--code` 是异步函数体，可直接用 `await`，用 `return` 返回 JSON 可序列化结果。
- 每次 `invoke` 都是新函数作用域；上次的局部变量不会保留。用 `--args` 传 ID，或每次重新读取上下文。
- 源码较长、含中文/引号或需要维护时一律放到 `.js` 文件并用 `--code-file`。Windows 命令行约 32 KB，超长会直接 spawn 失败。
- 传参示例：`--args '{"designator":"R1","x":400,"y":610}'`，脚本中读取 `__CLI__.args`。
- 大批量操作按 20–25 个元件拆批，并增加 `--timeout`；超时不会中断正在运行的 JS。
- 把关键步骤返回的 JSON 保存到工作区证据目录，不要只留在对话里；临时脚本/中间 JSON 用完清理（用户的全局规则：中间产物、缓存文件一律删除）。
- Windows git-bash 下 `/tmp/...` 与 Windows 程序/Python 看到的临时目录不一致：传给 Windows CLI（`--code-file`）或 Windows Python 时先用 `cygpath -w <path>` 转成 Windows 路径。

## 返回结果判定

统一信封形如 `{ "ok": true, "value": ... }` 或 `{ "ok": false, "error": ... }`，但有三个例外：

1. `invoke` 的外层 `ok:true` 只表示 JS 执行完毕；业务结果仍要检查 `value`。
2. `format validate` 可能外层 `ok:true`、内层 `value.ok:false`；检查 `value.summary` 与 `value.problems`。
3. Source `add`/`update` 返回 `ok:true` 只表示写入 Source 数据，不代表网表、DRC 或磁盘已完成刷新。

## 默认路线：通过编辑器 API 操作

### 新建项目骨架

先查 `DMT_Project.createProject` 的当前签名，再创建项目并打开。典型顺序：

```javascript
const uuid = await eda.dmt_Project.createProject(
  'Friendly Name', 'project-name', undefined, undefined,
  'Description', undefined, EDMT_ProjectFileFormat.EPRJ3
);
await eda.dmt_Project.openProject(uuid);
await eda.dmt_Project.waitForReady();

const schUuid = await eda.dmt_Schematic.createSchematic();
const pageUuid = await eda.dmt_Schematic.createSchematicPage(schUuid);
const pcbUuid = await eda.dmt_Pcb.createPcb();
const boardName = await eda.dmt_Board.createBoard(schUuid, pcbUuid);
await eda.dmt_Project.waitForReady();
return { uuid, boardName, schUuid, pageUuid, pcbUuid };
```

`createProject()` 只创建项目索引；原理图、页面、PCB 和 board 要显式创建。打开项目不等于打开页面；操作文档层 API 前先 `openDocument()` 并等待文档就绪。

### 原理图优先用 Source API

- **同一批局部连线不要混用 Source 导线和画布导线**：两套接口对 WIRE 组的合并规则不同，混写容易出现叠线不导通、标签重复（见下文“原理图增量编辑防乱规则”）。批量生成/未打开图页的写入走 Source API；已打开画布上的小范围局部连线优先整套使用画布接口。
- 放置元件：`sch_SourcePrimitiveComponent.add()`。
- 放置网络标志：`sch_SourcePrimitiveComponent.addNetFlag()`。
- 读取引脚连接点：`sch_SourcePin.getGeometry()`；永远不要自己计算引脚坐标。
- 连线：`sch_SourcePrimitiveWire.add()`；线段必须水平/垂直，端点必须与几何结果完全一致。Source 写入不会自动吸附或合并，T 型连接要先拆段。
- 立即验证元件：`sch_SourcePrimitiveComponent.get()`。
- 放置前读取 `dmt_Project.getCurrentProjectInfo()`，从当前项目树取得 `projectId`、`schematicName`、`pageName`，并向每次 Source 调用传递上下文。

元件几何、总线/差分对、属性更新等精确参数先读 `doc api`。不要把 `get` 结果里的内部键（如 `Symbol`、`Device`、`Footprint`、`Unique ID`）原样塞回 `properties`。

### 用正确的等待屏障

| 下一步依赖 | 等待方式 |
| --- | --- |
| 项目树已填充 | `dmt_Project.waitForReady()` |
| 标签页已打开 | `dmt_EditorControl.waitForDocumentReady(tabId)` |
| Source 已刷新到磁盘 | `sch_SourceDocument.waitForPersistReady({ projectId, timeoutMs })` |
| 画布/拓扑已重建，随后做 DRC、网表或区域查询 | 原理图编辑器激活时调用 `sch_Document.waitForAllDocsConsistent()` |

- `waitForPersistReady` 的 `timeoutMs` 默认 30000、最大 120000；遇到可重试的 `PERSIST_TIMEOUT` 才提高预算再试一次。`PERSIST_FAILED`、`INTERNAL_ERROR` 是真实失败；`{ notApplicable: true }` 表示云项目无需落盘，视为成功。
- 磁盘刷新和画布重建是两条独立链，不能互相替代。
- PCB 编辑器激活时调用 `sch_Document.waitForAllDocsConsistent()` 可能返回 unavailable；这不是超时，应改用当前可见的 PCB 读取/校验 API。
- Source 写入完成后再 `save()`；做 DRC/网表前先等待画布重建。刚写完立即读到旧快照时，按 API 建议短等后重试，不要误判写入失败。
- 不要用固定 `sleep` 代替上述屏障。

### 原理图增量编辑防乱规则（实战经验，必读）

在已有用户器件的原理图上增量加元件/连线时，最容易出现“电气网表是对的，但画面上导线重叠、标签叠字、元件压标题栏”。严格遵守以下规则：

1. **先重读实时状态，不沿用上轮坐标和 ID**
   - 用户可能在两次调用之间在 GUI 里拖动元件、删除器件或关闭/重开窗口。动手前必须重新 `session list` 拿到有效 `sessionId`（遇到 `SESSION_NOT_FOUND` 不要重试旧句柄），并重新读取目标器件的实时坐标和引脚几何。
   - 用户已摆好的元件位置不要擅自挪动或调用全页 `sch_Document.autoLayout()`（它会重排用户已有布局，除非用户明确要求自动布局）。用户要求自己摆位置时，只负责读实时引脚坐标做电气连线或给出接线表。

2. **坐标方向与锚点必须实测，不要凭屏幕直觉猜**
   - 画布 `x, y` 是器件符号的**锚点**，不是外形中心，也不是引脚中心。不同符号原点偏移不同；放置前先用 `LIB_Symbol.getGeometry` 算引脚相对坐标，放置后立即用 `getAllPinsByPrimitiveId` 或 Source `get` 的 `pins` 读真实引脚坐标。连线端点必须用原始坐标值，不要四舍五入。
   - 注意坐标方向：部分工程中画布 **Y 值越大在画面上越靠上**，标题栏在底部低 Y 区（例如 `y = 0~165`）。把 `y` 当成屏幕像素“越小越靠上”会把元件直接放进标题栏。动手前先读取图页分区框/标题栏位置并用渲染图确认空白区。
   - `sch_PrimitiveComponent.create` 的参数顺序是 `(component, x, y, subPartName, rotation, mirror...)`；第 4 个参数是子部件名字符串，**旋转角度是第 5 个参数**。传 `(dev, x, y, 90)` 会把数字 90 当子部件名并报“数据不符合规范”。

3. **导线连通性与增删规则（实测踩坑）**
   - `SourcePrimitiveWire.add` **每次都新建独立 WIRE 组**，即使和旧导线坐标完全重合也不会合并；同一引脚处叠加新旧两组线时，引脚仍归旧组，新组的网络标签不生效。需要改线时用画布 `sch_PrimitiveWire.delete(ids)` 按组 ID 把旧组删掉，再画新线。
   - `SourcePrimitiveWire.removePinWires` 在部分器件上会失败并报 `PIN_NOT_FOUND: 器件 xxx 缺少 partId`；不要依赖它做改线，改用画布 `delete` + 重画。
   - 删除器件 `sch_PrimitiveComponent.delete` **不会自动删除连在它引脚上的短导线**！删元件时必须同步删掉关联短导线，并在事后检查是否有残留孤儿导线和孤立网络标签。
   - 画布 `sch_PrimitiveWire.create(line, net)` 会自动在落点打断已有线段并合并同网组（T 型连接能生成结点圆点）；新建支路连到主干时端点落在主干上即可，**主干不要留超出最后一个分支的悬空小尾巴**（会显示灰色未连接端点并触发 DRC 提示）。

4. **网络标签防叠字、防重复**
   - `create(line, net)` / `Source wire.add` 带 `net` 时会在**线段中点**自动创建一个 `key === 'Name'` 的标签属性。对同一个 WIRE 组多次带 `net` 调用会叠加多个标签（画面上出现一摞重复的竖排/横排字，DRC 报 `ONENETNAME`）。**每个 WIRE 组最多带一次 `net`**，其余并入段不传 `net`（不传时落点在同网图元上会自动跟随该网络）。
   - 密脚距（10 单位间距）引脚上的水平标签放在 30 单位短导线中点时，文字容易压回器件引脚号或相邻标签。解决方法：把出线画长一点（40~50 单位），再用 `sch_PrimitiveAttribute.modify(labelId, { x, y, rotation, fontSize })` 把标签移到靠外侧的位置；GND/电源优先用电源/接地符号（`createNetFlag('Ground', 'GND', ...)` / `('Power', '3.3V', ...)`）而非成堆文字标签，且注意别把 Power 符号顶到上方的分区线/其他符号上。
   - `key === 'Name'` 的网络标签属性用 `sch_PrimitiveAttribute.delete` 可能返回 `false` 删不掉。清理多余标签改用 `modify(id, { value: '', valueVisible: false })` 清空并隐藏（每组保留一个非空标签，验证网表不变）。
   - **局部电路组合（如 RC 复位 + 按键）优先物理导线直连**：先把 R、C、按键的相关引脚用导线直接连到 MCU 对应引脚形成一个节点，电源/接地脚用电源/GND 符号收尾，不要为了省线画一堆同名网络标签把一小坨电路拆散到各处（用户明确要求用标签时除外）。

5. **换器件型号优先 `replace`，拒绝时处理符号差异**
   - 改阻值/容值优先用 `SCH_SourcePrimitiveComponent.replace({ ...ctx, primitiveId, libraryUuid, name })`，它能保留位号和 `Unique ID`（PCB 关联不丢）。
   - `replace` 有符号外框和引脚相对坐标容差检查（>5% 返回 `REPLACE_REJECTED` 且零改动）。例如把宽体薄膜电容符号原位替换成 MLCC 符号会被拒。此时不要只改 `Value` 文字（BOM 里的 Manufacturer Part 不会变），应删除旧件后在干净位置放新器件并按实测引脚连线。

## 验证、导出与收尾

1. 元件写完核对数量、设计号、引脚几何；连线后核对网络。**注意：网表正确 ≠ 画面干净**，增量编辑还必须做视觉验收（见下）。

### 原理图增量修改的强制三重验收

交付给用户前必须同时完成以下三项，不能只跑网表就汇报完成：

1. **电气网表**：`sch_Netlist.getNetlist('JLCEDA')` 解析后检查关键网络的引脚成员（特别是电源、地、控制信号有没有误并或漏连）以及器件 Value/型号。
2. **DRC**：`sch_Drc.check(true, false, true)`。MCU 未用 IO/NC 脚和螺丝孔触发 `CHECKFLOATPIN` 属于正常提示；但短路、错误并网、`ONENETNAME` 必须处理干净。
3. **渲染图片亲眼检查**：用 `sch_Document.renderRegion` 渲染改动区域（及相邻的标题栏/分区边界），确认没有压线、标签叠字、器件重叠、压标题栏或残留孤儿线，再向用户交付。`renderRegion` 返回的 `File` 对象不能直接跨 JSON 返回，需在同一 `invoke` 脚本内转成 base64：

   ```javascript
   const r = await eda.sch_Document.renderRegion({
     projectId, schematicName, pageName,
     region: { minX, minY, maxX, maxY }, format: 'png', width: 1200
   });
   const f = r.value || r;
   const u8 = new Uint8Array(await f.arrayBuffer());
   let bin = '';
   for (let i = 0; i < u8.length; i += 0x8000) {
     bin += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000));
   }
   return { b64: btoa(bin) };
   ```

   - `region` 字段名是 `{ minX, minY, maxX, maxY }`（不是 `{ x, y, width, height }`）。
   - 渲染出的 PNG 默认透明底，直接看会变成黑底难以辨认；在本地用 Python PIL 垫白底后再查看：`bg = Image.new('RGBA', im.size, (255,255,255,255)); bg.alpha_composite(im.convert('RGBA'))`。
   - 也可用 `sch_Document.checkComponentOverlaps()` 对器件包围盒重叠做初筛（不检查导线和文字标签，不能替代渲染图检查）。
2. 原理图用 `SCH_Drc.check(true, false, true)` 取详情，再用 `false` 取总通过值（有 warn 时总通过值也可能返回 false）；PCB 先 `PCB_Drc.check(true, false, false)`，失败时读 `checkDetailed()`。
3. 保存文档：`sch_Document.save()` / `pcb_Document.save()`。
4. 导出后用 `sys_FileSystem.listFilesOfFileSystem()` 或文件大小确认产物落盘；`saveFileToFileSystem()` 返回布尔值且没有 `force` 参数。
5. 导出网表、BOM、截图、Gerber、坐标文件、STEP 等细节见 [references/workflows.md](references/workflows.md)。
6. 读回产物验证：网表连接、BOM 行、图片尺寸/可打开性、Gerber/STEP 非空。
7. 只关闭本轮创建的 CLI session。汇报实际验证过的内容，无法验证的项要明确说明（例如 DRC 剩余警告的原因）。

## 何时使用直接文件生成

默认使用 API。只有需要批量生成很多记录、做 Git 友好差异或明确要求直接生成 `.eprj3` 内容时，才使用 Workflow B：

- 仍先用 API 建项目骨架并保存；
- 从真实编辑器导出收集 `SYMBOL` / `FOOTPRINT` / `DEVICE` 文档，不手写库图形；
- 写前用 `doc format --class-name <type>` 核对每个字段；
- 在临时区生成，运行 `format validate` 并确认 `value.ok:true`；
- 写回项目后重新读取对象数量、网表和 DRC，并检查截图。

完整记录格式、写入顺序、ID/ticket 约束与批量 PCB 注意事项见 [references/workflows.md](references/workflows.md)。

## 参考

- [references/workflows.md](references/workflows.md)：完整原理图、PCB、导出、下单边界与直接文件生成流程
- [references/troubleshooting.md](references/troubleshooting.md)：版本、超时、输出捕获、陈旧快照和路径问题
- 官方指南：<https://prodocs.lceda.cn/storage/texts/api/guide/cli-for-ai.md>
- 最终权威：本机 `<client> --help`、`doc api`、`doc format`
