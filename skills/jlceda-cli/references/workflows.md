# 嘉立创EDA CLI 工作流

## 目录

1. 启动与项目上下文
2. 原理图 Source API
3. 检查、保存与导出
4. PCB 布局与自动布线
5. 直接生成 `.eprj3` 文件
6. 完成标准

## 1. 启动与项目上下文

先读帮助和探测：

```powershell
<client> --help
<client> doctor
<client> open --help
<client> session list
```

需要已有项目或新建窗口时：

```powershell
<client> open --path "C:/Users/name/Documents/EasyEDA-Pro/projects/MyBoard/MyBoard.eprj3"
```

`open` 的输出包含 `sessionId`。同一个 `invoke` 是独立函数，不能复用上一段 JS 的变量；把 session id 留在 shell 变量或传给下一条 CLI 命令即可。

读取项目上下文：

```javascript
const p = await eda.dmt_Project.getCurrentProjectInfo();
return {
  projectId: p.uuid,
  schematicName: p.data[0].schematic.name,
  pageName: p.data[0].schematic.page[0].name,
  schematicPageUuid: p.data[0].schematic.page[0].uuid,
  pcbUuid: p.data[0].pcb.uuid
};
```

实际项目树可能含多个原理图、页面或 PCB。按名称定位，不要固定取 `[0]` 后假设就是目标。

Source API 通过 `{ projectId, schematicName, pageName }` 寻址，不依赖当前画布。文档层 API 则要求先用 `dmt_EditorControl.openDocument(uuid)`，再用 `waitForDocumentReady(tabId)`。

## 2. 原理图 Source API

先查设备库：

```javascript
const lib = await eda.lib_LibrariesList.getSystemLibraryUuid();
return { lib };
```

`lib_Device.search()` 是模糊搜索，可能返回近似料或社区伪编号。精确料号优先 `getByLcscIds()`；批量选型用 `batchSearchDevices()`；属性筛选用 `searchByProperties()`。先运行 `doc api --class-name LIB_Device --method-name <method>` 读取当前参数顺序、返回结构和示例，再调用；不要照抄旧版本的参数列表。

放置元件：

```javascript
const p = await eda.dmt_Project.getCurrentProjectInfo();
const ctx = {
  projectId: p.uuid,
  schematicName: p.data[0].schematic.name,
  pageName: p.data[0].schematic.page[0].name
};

// 先用 doc api 查明精确料号结果；这里只保留官方示例已验证的定位字段。
const deviceRef = {
  libraryUuid: '<system-library-uuid>',
  name: '<exact-device-name>'
};

const placed = await eda.sch_SourcePrimitiveComponent.add({
  ...ctx,
  ...deviceRef,
  x: 400,
  y: 610,
  designator: 'R1',
  rotation: 90,
  mirror: false
});
if (!placed.ok) throw new Error(JSON.stringify(placed.error));

const primitiveId = placed.value.primitiveId;
const pins = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId });
if (!pins.ok) throw new Error(JSON.stringify(pins.error));
return { primitiveId, pins: pins.value };
```

用 `doc api --class-name SCH_SourcePrimitiveComponent --method-name add` 确认当前版本接受的设备定位字段；不要猜字段名。`getGeometry()` 返回每个引脚的连接点、`side`、`length`、`direction`、`bodyBBox`。这些点才是连线端点。

批量放置建议每批 20–25 个，把 `primitiveId` 和几何结果写入证据文件。下一批可通过 `--args` 读取，不能用上一段 JS 的局部变量。

网络标志与导线：

```javascript
const vcc = await eda.sch_SourcePrimitiveComponent.addNetFlag({
  ...ctx, type: 'Power', net: 'VCC', x: 400, y: 690, rotation: 0, mirror: false
});

const wire = await eda.sch_SourcePrimitiveWire.add({
  ...ctx,
  line: [400, 660, 400, 630]
});
return { vcc, wire };
```

先用 `doc api` 确认 `addNetFlag` 和导线字段。Source 导线不吸附、不合并：端点必须与 `getGeometry()` 一致；只允许水平/垂直段；导线仅穿过引脚不算连接；已有导线上做 T 接时必须拆段。

写入后验证：

```javascript
const got = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, primitiveId });
const geo = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId });
return { got, pinCount: geo.ok ? geo.value.length : null };
```

持久化屏障：

```javascript
let ready = await eda.sch_SourceDocument.waitForPersistReady({
  projectId: ctx.projectId,
  timeoutMs: 60000
});
if (!ready.ok && ready.error?.code === 'PERSIST_TIMEOUT') {
  ready = await eda.sch_SourceDocument.waitForPersistReady({
    projectId: ctx.projectId,
    timeoutMs: 120000
  });
}
if (!ready.ok) throw new Error(JSON.stringify(ready.error));
return ready;
```

云项目返回 `notApplicable:true` 算成功。需要给另一进程、磁盘读取或关闭项目交接文件时用这个屏障；它不保证画布已重建。

## 3. 检查、保存与导出

### 原理图 DRC

```javascript
await eda.sch_Document.save();
const consistency = await eda.sch_Document.waitForAllDocsConsistent();
const verbose = await eda.sch_Drc.check(true, false, true);
const passed = await eda.sch_Drc.check(true, false, false);
return { consistency, passed, violations: verbose };
```

`strict` 固定传 `true`；脚本里 `userInterface=false`。如果 DRC/网表刚写完仍显示旧结果，按当前 API 要求短等后重试；不要把它当作 Source 写入失败。

### 网表与 BOM

```javascript
const net = await eda.sch_ManufactureData.getNetlistFile('MyBoard_NET', 'Protel2');
const netText = await net.text();

const BOM_DIR = 'C:/Users/name/Documents/EasyEDA-Pro/projects/MyBoard/outputs/run-001/';
const csvFile = await eda.sch_ManufactureData.getBomFile('BOM', 'csv');
const csvText = await csvFile.text();
const saved = await eda.sys_FileSystem.saveFileToFileSystem(
  BOM_DIR + 'BOM.csv',
  new Blob([csvText], { type: 'text/csv' })
);
return { netName: net.name, netText, csvText, saved };
```

XLSX 可直接把返回的 file/blob 写入 `BOM.xlsx`。相同料号通常会合并成一行并累计数量；用返回的 CSV 文本或读回文件验证设计号与数量。`saveFileToFileSystem` 无 `force` 参数；同名冲突时返回 `false`。

### 截图

整页原理图：

```javascript
const png = await eda.sch_ManufactureData.getPngFile('Check', { width: 1400 });
const ok = await eda.sys_FileSystem.saveFileToFileSystem(
  'C:/Users/name/Documents/EasyEDA-Pro/projects/MyBoard/outputs/run-001/' + png.name,
  png
);
return { name: png.name, size: png.size, ok };
```

当前可见区域：

```javascript
function toBase64(blob) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result).split(',')[1] || '');
    reader.onerror = () => reject(reader.error || new Error('FileReader failed'));
    reader.readAsDataURL(blob);
  });
}

const tabId = await eda.dmt_EditorControl.openDocument(pageUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const image = await eda.dmt_EditorControl.getCurrentRenderedAreaImage(tabId);
return { size: image.size, bytesB64: await toBase64(image) };
```

大图也可直接在编辑器内用 `saveFileToFileSystem()` 写盘，只返回路径、大小和校验结果，避免 JSON 过大。

### 制造文件

```javascript
const dir = 'C:/Users/name/Documents/EasyEDA-Pro/projects/MyBoard/outputs/run-001/';
const gerber = await eda.pcb_ManufactureData.getGerberFile('MyBoard-Gerber');
const bom = await eda.pcb_ManufactureData.getBomFile('MyBoard-BOM', 'xlsx');
const pnp = await eda.pcb_ManufactureData.getPickAndPlaceFile('MyBoard-PnP', 'csv');
const saved = [
  await eda.sys_FileSystem.saveFileToFileSystem(dir, gerber),
  await eda.sys_FileSystem.saveFileToFileSystem(dir, bom),
  await eda.sys_FileSystem.saveFileToFileSystem(dir, pnp)
];
return { saved, files: await eda.sys_FileSystem.listFilesOfFileSystem(dir) };
```

STEP、PDF、交互式 BOM、IPC-2581、ODB++ 等先查 `PCB_ManufactureData` / `SCH_ManufactureData` 的方法名与返回类型。文件 API 的 `uri` 以 `/` 结尾时视为目录，`fileName` 可决定文件名；不是目录结尾时 `uri` 是完整文件路径。检查每个写入布尔值和最终目录列表。

### 下单边界

可用方法包括 `getPcbOrderUrl()`、`getComponentsOrderUrl()`、`getSmtComponentsOrderUrl()`、`getLayoutOrderUrl()`、`get3DShellOrderUrl()`。它们会静默生成真实订单数据；不要用 `place*Order()` beta/交互接口。没有明确确认时，不调用下单方法，只导出 Gerber/BOM/坐标文件或说明需要用户确认。用户确认后，可返回 URL；是否 `sys_Window.open()` 仍按用户意图决定。

## 4. PCB 布局与自动布线

先读当前 `PCB_Document`、`PCB_PrimitiveComponent`、`PCB_PrimitivePolyline`、`PCB_Drc` 的方法。典型步骤：

1. 打开 PCB UUID，并等待 `waitForDocumentReady()`。
2. 用板框折线创建外形；`EPCB_LayerId.BOARD_OUTLINE = 11`，PCB 单位是 mil，`layerId=1` 是顶层。
3. 从同一 board 下的原理图导入变更：`await eda.pcb_Document.importChanges(undefined, true)`。`force=true` 会跳过确认并等待导入完成。
4. 读现有元件；布局坐标由任务需求或用户决定，按功能块和板框计算。
5. 批量修改使用 `beginCommandGroup()` / `commitCommandGroup()` / `rollbackCommandGroup()`，以便失败时整体回滚。
6. 布线前查当前参数；若使用超快引擎，传 `optimization: 2`（`EPCB_AutoRoutingOptimization.ULTRA_FAST`）。该引擎忽略 `RoutingNets`、`cornerStyle`、`layers`、`ignoreNets`，网络范围由 `engineConfig.classes` / `skipNets` 决定。

自动布线任务模式：

```javascript
const started = await eda.pcb_Document.startAutoRouting({ optimization: 2 });
const jobId = started.jobId;

for (;;) {
  const status = await eda.pcb_Document.getAutoJobStatus(jobId);
  if (!status) throw new Error('auto job not found: ' + jobId);
  if (['completed', 'failed', 'canceled'].includes(status.state)) {
    const log = await eda.pcb_Document.getAutoJobLog(jobId);
    return { jobId, status, log };
  }
  await new Promise((resolve, reject) => {
    const scheduled = eda.sys_Timer.setTimeoutTimer(`poll-${jobId}`, 1000, resolve);
    if (!scheduled) reject(new Error('failed to schedule poll'));
  });
}
```

只有 `completed` 会提交几何。超时、失败或 `cancelAutoJob()` 都会丢弃结果。随后：

```javascript
const passed = await eda.pcb_Drc.check(true, false, false);
const detail = passed ? null : await eda.pcb_Drc.checkDetailed();
await eda.pcb_Document.save();
return { passed, detail };
```

PCB DRC 还会比较原理图和 PCB 网表，因此只有两边的元件与 pad-net 一致时才会通过。不要只做视觉检查；核对 `PCB_Net.getAllNetsName()`、元件数、走线数和 DRC。

## 5. 直接生成 `.eprj3` 文件

默认用 API。仅在批量生成或明确要求文件级生成时使用；两种方式可以混合。

### 5.1 骨架与库文档

先用 API 创建项目、原理图、页面、PCB、board 并保存，避免手写项目索引。`.eprj3` 的基本结构：

```text
MyBoard/
  MyBoard.eprj3
  sch/<schematic>/<page>.esch2
  sch/<schematic>/<schematic>.ecfg
  sch/<schematic>/<schematic>.evar
  pcb/<pcb>.epcb2
  panel/<panel>.epan2
```

实际名称从磁盘读取。不要手写 `SYMBOL` / `FOOTPRINT` 图形定义：先通过编辑器放置一次元件并保存，再从真实 `.esch2` 中原样提取 `SYMBOL`、`FOOTPRINT`、`DEVICE` 文档段复用。

### 5.2 记录格式

`.esch2` / `.epcb2` / `.epan2` 每行一条 JSON 记录：

```text
{"type":"...","ticket":123,"id":"..."}||{...payload...}|
```

硬约束：

- 行尾必须是 `|` 加 LF（`\n`），不要 CRLF。
- `ticket` 在文档内唯一；元件的 ticket 必须小于它自己的属性。
- `id` 在文档内唯一。普通图元常见 16 位小写十六进制，但还存在 keyed、singleton、composite、panel 等形式，不能只靠长度判断。
- 写任何类型前运行 `doc format --class-name <type>`，逐字段满足当前 schema。
- 原理图多文档按 `SYMBOL -> FOOTPRINT -> DEVICE -> BLOB -> SCH_PAGE` 顺序写；`.esch2` 内嵌每个器件的符号/封装，不是单一“页面文件”。
- 原理图组件 `partId` 必须指向其 `SYMBOL` 文档中的 `PART.id`；属性的 `Symbol` / `Device` 指向对应文档 UUID。
- `ATTR` 的父指针必须回到真实组件；写前做引用完整性检查。

常见映射：

| 内容 | 类型 |
| --- | --- |
| 原理图元件 | `TMSchComponent` |
| 原理图属性/设计号/值 | `TSchAttr` |
| 原理图导线组/单段 | `TWire` / `TSchLine` |
| PCB 元件/属性 | `TMPcbComponent` / `TPcbAttr` |
| PCB pad-net | `TPadNetWire` |
| PCB 走线/板框 | `TPcbLine` / `TPcbPoly` + `TPcbBoard` |
| ID 与 part id | `TElementId` 系列 / `TPartId` |

角度换算：API 以逆时针为正；写原理图文件时 `rotation = (360 - API angle) % 360`，PCB 文件角度沿用 API 角度。

### 5.3 生成、验证、写回

1. 在临时目录生成完整文件，不直接改项目内的同名文件。
2. 运行：

   ```powershell
   <client> format validate --file C:/temp/build/P1.esch2
   ```

3. 检查外层 `ok` 与内层 `value.ok`、`value.summary`、`value.problems`；有 ERROR 不得写回。`--lenient`、`--no-schema` 只可用于诊断旧文件，不能当作通过标准。
4. 确认目标页面没有未保存的并发编辑，把校验后的完整文件写入项目目录，让编辑器按双向同步重载。不要做不完整的局部拼接。
5. 等待后验证对象数量和设计号，再跑 DRC、网表、BOM，并导出截图人工/程序化核对。
6. 如果对象数量不符，重新生成完整文件，不要继续叠加猜测性修补。

### 5.4 PCB 文件额外约束

- 复用编辑器导出的板模板记录（`LAYER`、`RULE`、`PREFERENCE`、`PRIMITIVE` 等），不要手造模板。
- 只生成业务记录：`NET`、`COMPONENT`、`ATTR`、`PAD_NET`、`POLY`、`LINE`。
- `PAD_NET.id` 的最后字段必须匹配 `FOOTPRINT` 中对应 `PAD` 的 id。
- 板框 `POLY` 使用 `layerId: 11`，顶层 `layerId: 1`。
- 写后核对元件数、走线数、网络名、PCB DRC 和截图；PCB DRC 还会对照原理图网表。

## 6. 完成标准

以下证据齐全后才能报告完成：

- CLI/session 返回信封已保存，业务字段已检查；
- 目标项目、页面或 PCB UUID 正确；
- Source 写入有立即读取证据，异步查询在正确屏障或重试后取得；
- 文档已保存，磁盘文件/导出文件存在且非空；
- 网表、BOM、DRC、对象数量与生成前计划一致；
- 截图或 SVG/PNG 已目视检查（适用时）；
- 只关闭本轮 CLI 会话，未关闭用户会话；
- 下单页没有在未确认时被生成或打开。
