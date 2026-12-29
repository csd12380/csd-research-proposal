# Style Guide

**The single source of truth for colors, typography, and tokens.** Every diagram draws from this — not from hex values inlined in other reference files. If you want to change the visual skin of Diagram Design, change this file.

Default skin is a cool editorial palette — white-smoke paper, jet-black ink, burnt-tangerine accent, blue-slate muted. It's designed to look good out of the box; swap these values and every new diagram inherits the new skin without touching any type-specific logic.

---

## Tokens

### Semantic roles

Every token is referred to by **semantic role**, not by its hex value. Type references (`type-*.md`) and SKILL.md say `accent`, not `#bf4520`.

| Role | Purpose | Default (light) | Default (dark) |
|---|---|---|---|
| `paper` | Page background, default node fill | `#f5f5f5` (white-smoke) | `#2d3142` (jet-black) |
| `paper-2` | Diagram container bg, secondary fill | `#ececec` | `#393e53` |
| `ink` | Primary text, primary stroke | `#2d3142` (jet-black) | `#f5f5f5` (white-smoke) |
| `ink-strong` | High-contrast text on warm accent fills | `#111111` | `#111111` |
| `muted` | Secondary text, default arrow stroke | `#4f5d75` (blue-slate) | `#bfc0c0` (silver) |
| `soft` | Sublabels, boundary labels | `#5a6580` | `#949eb2` |
| `rule` | Hairline borders | `rgba(45,49,66,0.12)` | `rgba(245,245,245,0.12)` |
| `rule-solid` | Stronger borders, baselines | `#bfc0c0` (silver) | `rgba(191,192,192,0.25)` |
| `accent` | Focal / 1–2 max per diagram | `#bf4520` (burnt-tangerine) | `#f08a59` |
| `accent-tint` | Fill for accent-bordered boxes | `rgba(191,69,32,0.08)` | `rgba(240,138,89,0.10)` |
| `link` | HTTP/API calls, external arrows | `#2e5aa8` | `#739fdf` |

> **Brand palette source:** this skin maps to a five-color brand palette: `jet-black #2d3142`, `silver #bfc0c0`, `white-smoke #f5f5f5`, `atomic-tangerine`, `blue-slate #4f5d75`. The light `accent` is not the raw brand tangerine. Raw atomic-tangerine reads 2.86:1 on `paper`, too faint for an arrow or a label, so the skin uses `#bf4520`, the same hue darkened until it clears 4.5:1 as text. The `soft`, `rule`, and `link` tokens are derived (a darker slate, ink at opacity, and a saturated variant in the blue-slate hue family) to cover roles the brand palette doesn't name directly. Every derived value is held to the contrast contract below.

### Contrast contract

Every token must clear the threshold for each role it plays, against the background it actually sits on, in both skins. 人工按下方比例核对 WCAG 对比度。

| Use | Minimum vs. its actual background |
|---|---|
| Regular text, including any `soft`, `link`, or `accent` used as text | 4.5:1 |
| Large text (24px+, or 18.7px+ at weight 600+) | 3:1 |
| Essential non-text marks: lines, arrows, borders, focus outlines, data points | 3:1 against the adjacent color |
| Decorative rules and translucent tints (`rule`, `rule-solid`, `paper-2`, `accent-tint`, fills at opacity) | No minimum, but never the only carrier of meaning |

- **A token used in several roles must pass each one.** `accent` is a stroke in one place and a label in another, so it is held to 4.5:1, not the 3:1 its strokes alone would need. Don't assume a token is non-text because it usually is.
- **Translucent colors are composited first.** An `rgba()` fill or stroke is blended over `paper` before its ratio is measured. A value that clears the bar at full strength can fail at 0.5 opacity.
- **Surfaces other than `paper` cost contrast.** Inside an `accent-tint` box or on `paper-2` every ratio drops. Measure text placed there against that surface, not against `paper`.
- **Current defaults:** light `accent` 4.71:1, `soft` 5.34:1, `link` 6.13:1, `muted` 6.11:1 on `#f5f5f5`; dark `accent` 5.21:1, `soft` 4.78:1, `link` 4.76:1 on `#2d3142`.

### Inversion rule (light → dark)

Any `rgba(45,49,66, X)` in light becomes `rgba(245,245,245, X)` in dark. Same opacities, RGB flipped. The accent gets a slight hue-shift brighter to read on dark paper.

---

## Typography

| Role | Family | doc-inline | doc-wide | Weight | Usage |
|---|---|---|---|---|---|
| `title` | serif stack | 28px | 37px | 400 | 图内标题条（模板默认带；正文已有图注时删掉） |
| `node-name` | sans stack | 16px | 22px | 600 | Human-readable labels |
| `sublabel` | mono stack | 15px | 20px | 400 | Port, protocol, URL, field type |
| `eyebrow` | mono stack | 13px | 18px | 500, tracked 0.14em, uppercase | Type tags, axis labels |
| `arrow-label` | mono stack | 14px | 19px | 400, tracked 0.06em | Arrow annotations |
| `callout` | serif stack *italic* | 16px | 21px | 400 | Editorial asides only |

字号由落纸磅值反算（1 单位 = doc-inline 0.4724pt / doc-wide 0.3543pt），换算规则与完整表见 `output-spec.md` §2。

### Font stack

字体只用本地栈，交付文件内不出现任何远程字体引用：

```css
.title     { font-family: 'Source Han Serif SC','Noto Serif SC','Songti SC','SimSun',Georgia,serif; }
.node-name { font-family: 'Source Han Sans SC','Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif; }
.sublabel  { font-family: 'JetBrains Mono','Cascadia Mono',Consolas,'Courier New',monospace; }
```

### Font source

Font source: `local`（唯一模式，不可切换）

| Value | What ships | Network |
|---|---|---|
| `local` | 无 `<link>`、无 `@import`；每个栈都以通用族收尾，缺字体时落到系统衬线/无衬线/等宽 | 零请求 |

- 原皮肤的 `web` 模式（Google Fonts）已停用：SVG 一旦插入 Word 或离开浏览器就取不到远程字体，会出现回退错位。
- 每个 `font-family` 必须以通用族（`serif` / `sans-serif` / `monospace`）收尾，保证任意机器都有可渲染字形。
- 回退字体与 Geist 度量不同，盒宽按实际字宽预算，不按某一款字体的窄宽度裁盒。

### 中文标签

本地栈首位即中文思源/系统黑体，中文标签不再单独追加回退：

```svg
<text class="node-name" x="170" y="224" text-anchor="middle">技术路线</text>
```

需要强制指定某款中文字体时，把它放到该角色栈首，并确认目标机器已安装。

**宽度预算。** 按字符逐个测量，不按文字类别估算：每个全角字符计 1em，其余字符按其字体的拉丁字宽（无衬线 0.60em、等宽 0.62em）计，附加/组合字符不计。字符串字数 × 字号后加内边距，盒宽向上取整到 4 的倍数。盒内文本超出边界 0.3em 以上即视为溢出，人工核对标签宽度。

- **子标签保留拉丁字符。** 端口、协议、字段类型、URL 留在等宽栈；若子标签是中文叙述，按第三条切换字重与字号。
- **字号下限 doc-inline 16px / doc-wide 22px（≈7.6pt）。** 汉字在同一 em 内笔画更密，再小落纸即糊；中文名称放不下时压缩名称或加宽盒，不要缩字号。
- **箭头标签、眉题、图例文字切换字族。** 这些位置本用于短标签，中文标签改为无衬线、字重 500，不加字距、不转大写，遮罩矩形相应加高（宽度按上述预算，仍取 4 的倍数）；同一图内拉丁标签仍用等宽处理。

**Load-bearing rule:** Mono 只用于技术内容（端口、命令、URL、字段类型）；名称用 Geist 无衬线，页面标题用 Instrument Serif，斜体 Instrument Serif 仅留给批注 callout（见 [primitive-annotation.md](primitive-annotation.md)）。**不要**把 JetBrains Mono 当作通用“开发”字体。

---

## Stroke, radius, spacing

| Token | Value | Use |
|---|---|---|
| `stroke-thin` | `0.8` | Tag-box outlines, leaf nodes |
| `stroke-default` | `1` | Most strokes |
| `stroke-strong` | `1.2` | Emphasis strokes |
| `radius-sm` | `4` | Small tags |
| `radius-md` | `6` | Node boxes |
| `radius-lg` | `8` | Containers, rings |
| `grid` | `4` | Every coord, size, and gap is divisible by 4 (hard rule) |

---

## Node type → treatment

Semantic role combinations — reference these by name in type specs.

| Type | Fill | Stroke |
|---|---|---|
| `focal` (1–2 max) | `accent-tint` | `accent` |
| `backend` | `#ffffff` (white) | `ink` |
| `store` | `ink @ 0.05` | `muted` |
| `external` | `ink @ 0.03` | `ink @ 0.30` |
| `input` | `muted @ 0.10` | `soft` |
| `optional` | `ink @ 0.02` | `ink @ 0.20` dashed `4,3` |
| `security` | `accent @ 0.05` | `accent @ 0.50` dashed `4,4` |

---

## Customizing the skin

Two options:

1. **Edit by hand** — change the hex values in the tables above. Run the pre-output taste gate afterward to verify the accent still reads as "focal" against the new paper color.
2. **Brand handoff** — paste your existing design-token JSON into a new section here and map its tokens to the semantic roles above.

### Constraints (don't break these)

- **Contrast**: every text token (`ink`, `muted`, `soft`, `link`, and `accent`) must clear 4.5:1 on `paper`, in both skins. See the [contrast contract](#contrast-contract)。
- **One accent**: pick one color for `accent`. Two accents erases the focal signal.
- **No rainbow palette**: if your brand ships 8 colors, pick 3 (paper, ink, accent). The rest become `muted` variants.
- **Serif + sans + mono**: three families, not more. If brand typography is all sans, keep Instrument Serif for `title` and `callout` anyway — the contrast is load-bearing.
- **Paper is warm-neutral, not pure white**: pure white turns the design sterile. Pick a cream, bone, or light grey with a hint of warmth.
- **Dot pattern is optional, not default**: the 22×22 dot pattern is an opt-in "dotted paper" variant (good for long-form editorial hero diagrams). The default background is a clean `paper` fill, no pattern. When the pattern is enabled, it should sit at ~10% opacity of `ink` on `paper` — visible but quiet.
- **Container is clean by default**: the diagram sits directly on the page paper, no secondary container background or border. A framed variant (`paper-2` bg + `rule` border + 8px radius + padding) is available as an opt-in for card-heavy layouts, but don't reach for it by default — the extra chrome fights the figure.
