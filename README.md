# agent-skills

私人 Agent Skills 仓库（Magpie / Codex 共用）。

## 目录约定

```
skills/<skill-name>/
  SKILL.md            # 必需，frontmatter: name / description
  references/*.md     # 可选，按需加载的参考文件
  scripts/*           # 可选，可执行的校验或生成脚本
  assets/*            # 可选，模板等随技能分发的文件
  icon.png            # 可选，技能图标（部分客户端读取）
```

## 已有技能

| 技能 | 说明 |
| --- | --- |
| `brand-design-systems` | 11 套实测网页设计系统（Vercel / Apple / Linear / Figma / Ramp / Mercury / Wise / OpenAI / Stripe / Notion / Airbnb），按风格契约产出页面 |
| `excalidraw-flowchart` | 通用深色 Excalidraw 流程图规范（状态机 / 流水线 / 系统框图）：8 组语义色、frame 分区、节点按文字收紧、4px 主线 / 2px 分支、跨 frame 拐角箭头，附 R0–R13 `lint_excalidraw.py` 校验脚本与骨架模板 |
| `jlceda-cli` | 嘉立创EDA专业版 CLI 驱动与原理图/PCB 自动化：Source/画布接口规则、增量编辑防乱规则（防叠线/标签叠字/残线）、网表 + DRC + 渲染图三重验收、网表/BOM/Gerber/STEP 导出 |

## 安装

- Magpie：资源库 → 发现 → 从 GitHub 安装，填 `RyanLinDev/agent-skills` 与 `skills/<name>`
- Codex：把 `skills/<name>` 复制或链接到 `~/.codex/skills/`

## 说明

本仓库为公开仓库，仅存放自用技能；不包含任何第三方品牌素材，参考文件为公开站点的测量记录。
