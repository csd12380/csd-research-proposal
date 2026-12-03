# 依赖技能清单与开箱规则（external-deps）

本技能包内核（`skills/builtin/`）不依赖外部技能即可运行；下列第三方技能**均已落地 `skills/vendor/<slug>`**，不依赖全局 `.user_skills` 或 `.skills` 目录，安装本包即可用。命中后先读其 `SKILL.md` 按其流程执行；渠道口径不适配、文件缺失或运行条件不满足时，走各子技能文件内的**内置提示词兜底方案**（按真实科研申报书口径设计），不阻塞主流程。

## 1. 目录约定

- **自建子技能**：`skills/builtin/`，本包自带，不下载、不替换。
- **第三方外挂落地目录**：`skills/vendor/<slug>/`。本包引用的技能只从这里查找；不再回退本机全局技能目录。
- 装箱时同一仓库含多个独立技能，**只复制目标子技能目录**，不整仓铺入。

## 2. Vendor 保留清单（开箱可用）

| 能力 | slug | 落地位置 | 运行时条件 | 内置兜底 |
|---|---|---|---|---|
| 申报书结构与规范参考 | `proposal-spec` | `skills/vendor/proposal-spec` | 纯 Markdown；仅取结构、规范与清单，跳过检索环节 | 本包 `channels.md`＋`writing-guards.md` |
| 选题发散 | `idea-divergence` | `skills/vendor/idea-divergence` | 纯提示词 | 选题与命题子技能内置提问清单 |
| 政策与申请代码速查 | `policy-quickref` | `skills/vendor/policy-quickref` | 纯 Markdown；**政策快照，以当年指南为准，每年复核** | 直接读取当年指南原文 |
| 写作规范与评审扣分点参考 | `writing-guide` | `skills/vendor/writing-guide` | 纯 Markdown 指南；由预评审工序与写作护栏取用 | 各章节子技能内置要点与护栏 |
| 表述与文本诊断 | `text-audit` | `skills/vendor/text-audit` | 纯文本诊断；不调用脚本 | 预评审/创新点内置分级清单 |
| 多角色串行评审 | `panel-review` | `skills/vendor/panel-review` | 角色提示词＋配置；单组串行，无并行环境与脚本 | 预评审工序内置多角色专家提示词 |
| 技术路线图 | `roadmap-svg` | `skills/vendor/roadmap-svg` | 直接产出单个 `.svg` 文件：内联 style 块、本地字体栈、无外部依赖，可插 Word/WPS/Illustrator；不含校验/导出脚本，不导出 PNG/PDF | 文字版路线流程图 |

> 各外挂的版本、授权状态与改造范围见 `skills/vendor/SOURCES.md`；许可原文在其目录内。

**渠道适用条件**：`proposal-spec`、`policy-quickref`、`text-audit`、`panel-review`、`writing-guide` 的规则与诊断口径面向国自然体系，**仅国自然渠道优先加载**；协同育人、国培/省培、产学研、社科、重点研发、平台人才等渠道直接走各子技能内置兜底，不套用其国自然专属口径。`idea-divergence`、`roadmap-svg` 各渠道通用。

## 3. 未纳入本包的上游技能

| 未纳入项 | 不纳入原因 | 本包替代 |
|---|---|---|
| 制图类外挂（Draw.io 生态） | 绑定 Draw.io、python 校验脚本与 SVG/PDF/PNG 官方渲染导出 | `roadmap-svg` |
| 命题生成类外挂 | 报告生成绑定 XeLaTeX/LuaLaTeX、tcolorbox 与自定义 .sty/.tex 模板，属 LaTeX 重运行时 | 选题与命题内置命题收敛提示词 |
| 文献检索类外挂 | 依赖 python3 runner 与 Crossref/OpenAlex/Semantic Scholar 联网接口 | 立项依据内置文献梳理提示词＋用户提供材料 |
| 质检类外挂 | 绑定 LaTeX 工程＋python3＋Crossref 联网核验 | 形式审查走内置合规清单 |
| 深度调研类外挂 | 依赖 shared 契约目录与 python ledger，无法独立装箱 | 内置调研与证据清单提示词 |
| 论文评审类外挂 | 依赖 shared 契约目录与 python 校验脚本 | 预评审内置评审角色提示词 |
| 手绘风格制图外挂 | 依赖 bun/node 与 sharp 图像工具链 | `roadmap-svg` |
| 英文基金体系外挂 | 面向 NSF/NIH/DOE/DARPA，不对口中文申报 | 不纳入 |
| ML 论文流水线外挂 | 面向实验与 rebuttal，非申报书方向 | 不纳入 |

## 4. 查找、装箱与降级规则

1. **查找顺序**：调用某子技能前，只在 `skills/vendor/<slug>` 中查找；本包不引用全局 `.user_skills`、`.skills` 中的同名技能。
2. **最小体积装箱**：复制子技能时只保留运行时必需文件（`SKILL.md`、`config.yaml`、`references/`、被引用的静态模板、`LICENSE`）；剔除 `README.md`、`CHANGELOG.md`、`examples/`、`evals/`、`docs/`、`tests/`、测试与开发者自检脚本、示例截图与临时产物。
3. **不装重型运行时**：不自动安装 LaTeX、python3 runner、Draw.io、bun/sharp、联网检索服务；需要此类产出时由用户自行准备环境，本包先走内置兜底。
4. **降级记录**：在 `申报状态.md` 的 `依赖状态` 段写明：`vendor 已加载 <slug>` / `不可用（降级：<内置兜底方案>）`。
5. **失败处理**：技能文件缺失、渠道口径不适配时，不反复重试，直接使用内置提示词完成，并在状态文件注明原因。
6. **政策复核触发点**：`policy-quickref` 为年度快照，出现以下任一情形即视为可能过期——① 新一年度指南/通告发布；② 距上次复核跨年；③ 用户提到“今年/新政策”。此时先读当年指南原文核对，把差异写进约束卡，并在状态文件记 `【待补P1:政策年度复核】`；无法联网核对时，稿中相关数字一律标“以当年指南为准”，不引用快照数值。

## 5. 与外挂的口径差异（以本包为准）

外挂是参考材料，不承担最终口径。出现下列差异时按本包执行，并在状态文件记一条，防止两套标准并存：

| 事项 | 外挂口径 | 本包口径（执行） |
|---|---|---|
| 正文结构 | `policy-quickref` 自身不一致（一处列四部分含（四），一处只列三项，总述仍写“三部分”）；`proposal-spec` 表述为“三个核心模块” | 四部分：（一）立项依据（二）研究内容（三）研究基础（四）其他需要说明的情况 |
| 可行性分析位置 | `proposal-spec` 未明确 | （三）研究基础 1. 研究基础与可行性分析 |
| 项目名称字数 | `proposal-spec`：20 字以内 | 建议 ≤20 字，以系统字段上限为准 |
| 青年 B 类期限 | 部分外挂与外部解读写 5 年（与青A 混淆） | **3 年**。依据《青年科学基金项目（B类）管理办法》第二条“研究期限为 3 年”及资助期限问答（青C、青B 同列 3 年档，青A 5 年档）；资助强度青B 约 200 万。**后续复核若再遇“5 年”提法，按本条判定为错，不据此修改本包** |
| 评分方式 | `panel-review` 要求二元“给过/不给过” | 三档（优先资助/可资助/不资助）＋可选分数；二元结论可作附加判断 |
| 图件产出形态 | 全局同名制图技能产出 HTML 页面，并可用导出脚本另存 PNG/SVG/PDF | vendor 版**直接产出单个 `.svg`**，无 HTML 外壳、无导出脚本；不提供 PNG/PDF |

> 图件形态的差异是有意为之：申报书要的是能插进 Word 的图，不是可浏览的网页。全局版那套 HTML 页面 + 手动另存的链路，在赶稿时必被跳过，所以 vendor 版直接以 `.svg` 为交付物；字体也随之改为本地栈，因为远程字体在 Word 里取不到。

## 6. 许可与署名

- 每个外挂目录内保留许可文件：`LICENSE`（MIT 原文，随目录复制）或 `LICENSE-NOTICE.md`（未声明许可时的状态说明）。**这两类文件不得删除**——再分发时它们是履行署名义务的唯一依据。
- 各外挂的版本、授权核对结论与改造范围（含哪些是改造版）统一记录在 `skills/vendor/SOURCES.md`，该文件随包保留、不对外展示；`MANIFEST.md` 只记体积、运行时条件与许可列。
- 技能 slug 一律采用本包命名，不沿用任何上游原名；新旧对照见 `SOURCES.md` 第 4 节。调用方（`skills/builtin/` 各章节与工序、`references/` 各文档）只认新名，改名后不存在旧名回退。
- 分发前按 `SOURCES.md` 第 3 节清单过一遍：两个未声明许可的外挂（`policy-quickref`、`writing-guide`）必须先移除或取得书面许可。
