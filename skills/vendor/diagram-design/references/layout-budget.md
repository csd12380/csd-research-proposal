# Layout grid, per-type budgets, and in-figure layout

Routed from SKILL.md §1 设计原则 and §4 核心原语与规范. SKILL.md keeps the grid rule in one line, the universal complexity limits, and the split rule. This file holds the grid table, kept-type budget rows, the in-figure layout, and the card-group pattern.

## Layout & Spacing

### 4px grid

**Structural geometry, divisible by 4:** node origins, widths, heights, gaps, padding. Off-grid by design: type sizes (role ramp in `references/output-spec.md`), radii, data-derived positions, text baselines, arrow markers, `.5` offsets that keep 1px strokes crisp, stroke widths, opacity, and the 22×22 dot-pattern.

| Category | Allowed values |
|---|---|
| Node width / height | 80, 96, 112, 120, 128, 140, 144, 160, 180, 200, 240, 320 |
| Gap between nodes | 24, 32, 40, 48, 60 |
| Padding inside boxes | 12, 16, 20 |
| Border radius | 4, 6, 8 |

下限由字号决定，不能低于：doc-inline 节点高 56、间距 32、内边距 12；doc-wide 节点高 60、间距 40、内边距 12（字号见 `output-spec.md` §2）。盒高按"名称一行＋子标签一行＋上下内边距"算，装不下就加高，不要缩字号。

### Complexity budget (per diagram)

Universal rows from SKILL.md §1 设计原则 apply to every type: 9 nodes, 12 arrows or transitions, 2 accent focal elements, 2 annotation callouts. A semantic pattern's own budget in [semantic-patterns.md](semantic-patterns.md) can only tighten them.

| Limit | Rule |
|---|---|
| Max lanes (swimlane) | 5 |
| Max layers (layer stack) | 6 |
| Max tasks (Gantt) | 12 |
| Max stages (steps) | 7, exactly 1 focal stage |
| Max stages (timeline) | 7 |
| Max steps (process) | 11, ≤6 lanes |
| Max nodes (data flow) | ≤12, ≤4 lanes |

If you exceed, split into two diagrams (overview + detail).

### 图内版式（无页面外壳）

交付物是独立 `.svg`，没有页面外壳：标题、眉标、正文段落、页脚都不进图（图题由正文图注承担，见汇编规范）。图内只有绘图区与可选图框。

1. **标题条** — 默认带：`title` 角色基线 y=74，下沿 y=96 一条 1px `rule` 细线；不要标题时整段删除，绘图区上边距收回 40。
2. **绘图区** — 左右下三边距 `viewBox` 边界各 40px（有标题时上边界为 104）；内容不贴边，底部如需图例留 60px 带。
3. **可选图框** — 要与正文区隔时，在图内画 `<rect>`：`paper-2` 填充 + 1px `rule` 描边 + 8px 圆角，内侧再留 16px 再放节点。SVG 没有 `padding`/`overflow`，内边距靠坐标实现。
4. **分组标题** — `eyebrow` 角色，置于组框上方 24px。
5. **图例条** — `sublabel` 角色，底部 60px 带内左对齐，色块 8×8 圆角 2。

## 卡片式分组（图内）

组内需要并列卡片时，不要三张等宽同构卡片，按内容差异分配宽度（如 1.1 : 1 : 0.9 的像素比）：

```svg
<g>
  <rect x="80" y="160" width="240" height="180" rx="6" fill="#ffffff" stroke="#bfc0c0"/>
  <text class="eyebrow" x="96" y="184">分组标签</text>
  <circle cx="99" cy="204" r="3.5" fill="#bf4520"/>
  <text class="node-name" x="112" y="209">卡片标题</text>
</g>
```

规则：

- 卡片填充用白色（`#ffffff`，深色皮肤用 `#393e53`），比底色略提亮，不靠投影分层。
- 描边 1px，取 `rule` 色；圆角 6；内边距 16，靠坐标实现。
- **不用 `filter: drop-shadow`**：阴影在 1px 描边体系里显脏，且部分 Word 版本渲染不稳。
- 圆点 r=3.5，取 ink / muted / accent / link / soft 五个角色之一。
