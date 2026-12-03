---
name: diagram-design
description: 为申报书生成技术路线图与实施路径结构图，支持流程图、过程图、步骤图、时间线、分层图、泳道图、数据流、循环、甘特图等类型，直接产出单个自包含 .svg 文件。不提供 drawio/Mermaid/Excalidraw/PlantUML 导入，不导出 PNG/PDF。
license: MIT
metadata:
  version: "2.7-svg"
---

# Diagram Design（技术路线图裁剪版）

直接生成单个自包含 `.svg` 文件，用于申报书的技术路线、实施路径、阶段流程等结构图；该文件可直接插入 Word 2016+/WPS/Illustrator，也可在浏览器中打开查看。静态图为默认，不做动画、不做位图导出。

## 1. 设计原则

- 每个节点表达一个独立想法；总是成对出现的节点合并为一个。
- 连线只在承载信息时保留；关系显而易见时去掉连线。
- 单图节点不超过 9 个、箭头不超过 12 个；超过就拆成总览图 + 细节图。
- 强调色每图最多 1–2 个焦点节点，其余用墨色/弱化色。

## 2. 样式

- 读 [`references/style-guide.md`](references/style-guide.md) 核对默认色板与字体角色；定制时直接在该文件调整色值，不另存多套皮肤。

## 3. 选用类型

行为语义优先：先读 [`references/semantic-patterns.md`](references/semantic-patterns.md) 选语义模式，再选布局类型。

| 用途 | 类型 | 参考文件 |
|---|---|---|
| 决策分支、阶段判断 | Flowchart 流程图 | [type-flowchart.md](references/type-flowchart.md) |
| 多角色顺序过程、数据交接 | Process 过程图 | [type-process.md](references/type-process.md) |
| 有序方法与编号阶段 | Steps 步骤图 | [type-steps.md](references/type-steps.md) |
| 按时间排列的事件与阶段 | Timeline 时间线 | [type-timeline.md](references/type-timeline.md) |
| 抽象层级堆叠 | Layer stack 分层图 | [type-layers.md](references/type-layers.md) |
| 跨角色/单位的交接流程 | Swimlane 泳道图 | [type-swimlane.md](references/type-swimlane.md) |
| 输入到输出的数据/任务流转 | Data flow 数据流 | [type-data-flow.md](references/type-data-flow.md) |
| 反馈循环、首尾相接 | Loop 循环 | [type-loop.md](references/type-loop.md) |
| 任务与阶段的时间安排 | Gantt 甘特图 | [type-gantt.md](references/type-gantt.md) |

绘图前先在一句话里说明：所选类型、尺寸预设、超出复杂度预算时裁掉什么。

> 各类型参考分两种体例：`type-data-flow`、`type-process`、`type-loop`、`type-gantt`、`type-steps` 为**参数化规范**（给输入 schema 与坐标公式，同输入须还原同图）；`type-flowchart`、`type-swimlane`、`type-timeline`、`type-layers` 为**约定式规范**（给形状、排布与反模式，坐标按 4px 网格与 [`layout-budget.md`](references/layout-budget.md) 自行排）。两类都必须遵守 §1 复杂度预算与 §6 输出边界。

## 4. 核心原语与规范

- 通用节点、连线、箭头标注、可访问 SVG 契约：[`references/primitives-core.md`](references/primitives-core.md)
- 标注 callout：[`references/primitive-annotation.md`](references/primitive-annotation.md)
- 手绘变体（可选）：[`references/primitive-sketchy.md`](references/primitive-sketchy.md)
- 尺寸预设、字号阶梯与 viewBox：[`references/output-spec.md`](references/output-spec.md)
- 4px 网格、复杂度预算、卡片样式：[`references/layout-budget.md`](references/layout-budget.md)

## 5. 模板

- 浅色默认（doc-inline 960×600）：`assets/template.svg`
- 深色（doc-inline）：`assets/template-dark.svg`
- 宽幅（doc-wide 1280×720）：`assets/template-wide.svg`

从最接近的模板复制骨架，替换 `diagram-slug`、`<title>`、`<desc>`、图内标题与图体；不保留示例内容。三个模板都已是纯 SVG，含内联 `<style>` 与 marker 定义，无外部依赖。

三个模板默认带**图内标题条**：标题基线 y=74，其下 y=96 一条 1px 细线，绘图区自 y=104 起。不需要图内标题时删掉该 `<text>` 与 `<line>`，把绘图区上边距从 104 收回 40。

## 6. 输出边界

- **只产出单个 `.svg` 文件**：XML 声明可省，根元素带 `xmlns`、`viewBox`、`role="img"`、`aria-labelledby`；样式写在内联 `<style>` 或用呈现属性；不引用外部字体、图片、脚本，不用 `<foreignObject>` 塞 HTML。
- `width`/`height` 用 mm 与版面宽度对齐（doc-inline 160mm × 100mm，doc-wide 160mm × 90mm）；坐标一律按 `viewBox` 单位与 4px 网格计算，不因 mm 换算改动。
- **字号按落纸磅值取，不按屏幕像素直觉取**：同一张 160mm 宽的图，doc-inline 每单位 0.4724pt、doc-wide 每单位 0.3543pt，用同一组字号会出现 doc-wide 明显偏小。具体数值见 `references/output-spec.md` §2，参数化类型另按 §6 换算。
- 字体只用本地字体栈回退（见 `references/output-spec.md` §5），**不得 `@import` 或 `<link>` 远程字体**——SVG 一旦脱离浏览器就取不到。
- 不提供其他格式导入，不做 PNG/PDF 导出；需要位图时由用户自行另存，本技能不代做。
- 不包含几何校验、导出等脚本；排版问题按参考文件规则人工核对。
- 插入 Word 后若类选择器样式丢失（个别旧版本对 SVG `<style>` 支持不全），把 class 换成元素上的呈现属性即可，图元与坐标不动。
- **图内标题与正文图注二选一**：正式申报书在图表下方已有「图 1 …」图注时，删掉图内标题条（否则同一句话印两遍）；单独提交的附图、或图注只写编号与来源时，保留图内标题。
