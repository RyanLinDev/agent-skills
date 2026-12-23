# 故障排查

| 现象 | 处理 |
| --- | --- |
| `--help` 与网页文档不一致 | 以本机帮助为准；网页指南明确允许版本滞后。 |
| 找不到命令 | 用绝对路径或把安装目录加入 `PATH`。先查 `D:/lceda-pro/lceda-pro.exe`、`C:/Program Files/easyeda-pro/easyeda-pro.exe`。 |
| `doctor` 为 `connected:false` | 没有运行中的编辑器。需要操作时 `open`；不要让用户手动开一个仅用于探测的窗口。 |
| `doctor` 为 `versionMatch:false` | 重启编辑器；仍失败再升级客户端。 |
| 命令无输出或 PowerShell 捕获为空 | 换到能捕获 stdout 的终端；或使用 `\| Out-String`；或 `Start-Process -Wait -RedirectStandardOutput <file> -RedirectStandardError <file>` 后读取文件。 |
| `invoke` 外层 `ok:true` 但没结果 | 外层仅表示 JS 跑了。检查 `value`、session id、目标项目/文档是否已打开、代码是否 `return`。 |
| `--code` 出现 `ENAMETOOLONG` | 把源码写入 `.js` 并改用 `--code-file`。 |
| `invoke` 超时 | 提高 `--timeout`，把批量拆成 20–25 个；记住超时不会中断 JS，避免立刻重放同一副作用命令。 |
| 文件写入被拒绝或看不到 | 用 `sys_FileSystem.getProjectsPaths()` 查白名单；写入 `projects/...` 子目录；路径使用 `/`。 |
| `saveFileToFileSystem` 返回 `false` | 常见原因是目标同名文件已存在。换新目录/文件名；确需覆盖时先检查旧文件属于本次任务再删除。 |
| Source `add` 返回成功，但查询仍是旧结果 | 先区分 Source、磁盘与画布三条链；用 `get`/`getGeometry` 立即核对 Source，再按需要 `waitForPersistReady`、`waitForAllDocsConsistent`，异步网表/DRC 可短等重试。 |
| Source 连线没连上 | 端点没有精确落在 `getGeometry()` 返回点；Source 不吸附、不合并。核对方向、水平/垂直和 T 接拆段。 |
| `PERSIST_TIMEOUT` | 可把 `timeoutMs` 提高到最多 120000 再试一次；不要无限重试。 |
| `PERSIST_FAILED` / `INTERNAL_ERROR` | 当作真实失败，保存响应并检查项目状态，不要按超时重试。 |
| PCB 编辑器里 `waitForAllDocsConsistent()` unavailable | 这不是超时。该屏障只在原理图编辑器激活时可用；改用 PCB 当前 API 读回并验证。 |
| 自动布线一直 running | 用 `getAutoJobStatus(jobId)` 和 `getAutoJobLog(jobId)` 查询，不要重复启动任务。只有 `completed` 才提交结果。 |
| 格式验证外层成功 | 再看 `value.ok`、`value.summary`、`value.problems`；ERROR 未清零不能写回。 |
| `.eprj3` 字段跟示例不一致 | 在线页和示例可能滞后。运行 `doc format --class-name <type>` 读取本机 schema。 |
| 磁盘文件改了但编辑器没显示 | 等待编辑器双向同步并重新读对象；不要在编辑器同时保存时继续并发写。优先用 API。 |
| 要下单 | 没有用户明确确认时停在制造文件导出；不要调用会生成真实订单数据的 `get*OrderUrl()`，也不要打开订单页。 |
