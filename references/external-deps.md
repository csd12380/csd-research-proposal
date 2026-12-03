# 依赖技能清单与开箱规则（external-deps）

本技能包内核（`skills/builtin/`）不依赖外部技能即可运行；下列第三方技能**均已落地 `skills/vendor/<slug>`**，不依赖全局 `.user_skills` 或 `.skills` 目录，安装本包即可用。命中后先读其 `SKILL.md` 按其流程执行；渠道口径不适配、文件缺失或运行条件不满足时，走各子技能文件内的**内置提示词兜底方案**（按真实科研申报书口径设计），不阻塞主流程。

## 1. 目录约定

- **自建子技能**：`skills/builtin/`，本包自带，不下载、不替换。
- **第三方外挂落地目录**：`skills/vendor/<slug>/`。本包引用的技能只从这里查找；不再回退本机全局技能目录。
- 装箱时同一仓库含多个独立技能，**只复制目标子技能目录**，不整仓铺入。

## 2. Vendor 保留清单（开箱可用）

| 能力 | slug | 来源仓库（技能相对路径） | 运行时条件 | 内置兜底 |
|---|---|---|---|---|
| 申报书结构与规范参考 | `nsfc-proposal` | https://github.com/LeonChaoX/qinyan-academic-skills （`skills/04-研究方法与科学思维/nsfc-proposal`） | 纯 Markdown；仅取结构/规范/清单，跳过其检索阶段 | 本包 `channels.md`＋`writing-guards.md` |
| 选题发散 | `scientific-brainstorming` | https://github.com/LeonChaoX/qinyan-academic-skills （`skills/04-研究方法与科学思维/scientific-brainstorming`） | 纯提示词 | 选题与命题子技能内置提问清单 |
| 政策与申请代码速查 | `nsfc-policy` | https://github.com/njzjz/nsfc-agent-skills （`nsfc-policy`） | 纯 Markdown；**政策快照，以当年指南为准，每年复核** | 直接读取当年指南原文 |
| 写作规范与评审扣分点参考 | `nsfc-write` | https://github.com/njzjz/nsfc-agent-skills （`nsfc-write`） | 纯 Markdown 指南；由预评审工序与写作护栏取用 | 各章节子技能内置要点与护栏 |
| 表述与文本诊断 | `nsfc-benzi-audit` | https://github.com/jiankang1991/nsfc-benzi-audit | 纯文本诊断；不调用脚本 | 预评审/创新点内置分级清单 |
| 多角色串行评审 | `nsfc-reviewers` | https://github.com/huangwb8/ChineseResearchLaTeX （`skills/nsfc-reviewers`） | 角色提示词＋配置；单组串行，无并行环境与脚本 | 预评审工序内置多角色专家提示词 |
| 技术路线图 | `diagram-design` | 由全局同名技能最小化复制入 vendor（SKILL.md＋references＋纯 SVG 模板） | 直接产出单个 `.svg` 文件：内联 `<style>`、本地字体栈、无外部依赖，可插 Word/WPS/Illustrator；不含校验/导出脚本，不导出 PNG/PDF | 文字版路线流程图 |

**渠道适用条件**：`nsfc-proposal`、`nsfc-policy`、`nsfc-benzi-audit`、`nsfc-reviewers`、`nsfc-write` 的规则与诊断口径面向国自然体系，**仅国自然渠道优先加载**；社科、重点研发、协同育人、国培省培、产学研基金、平台建设、人才计划、省部级项目、校级横向委托及通用其他，直接走各子技能内置兜底，不套用其国自然专属口径。`scientific-brainstorming`、`diagram-design` 各渠道通用。

## 3. 未纳入本包的上游技能

| slug / 来源 | 不纳入原因 | 本包替代 |
|---|---|---|
| `nsfc-figure` | 绑定 Draw.io 生态、python 校验脚本与 SVG/PDF/PNG 官方渲染导出 | `diagram-design` |
| `hypothesis-generation` | 报告生成绑定 XeLaTeX/LuaLaTeX、tcolorbox、自定义 `.sty`/`.tex` 模板，属 LaTeX 重运行时 | 选题与命题内置命题收敛提示词 |
| `research-literature-search` | 依赖 python3 runner 与 Crossref/OpenAlex/Semantic Scholar 联网接口 | 立项依据内置文献梳理提示词＋用户提供材料 |
| `nsfc-qc` | 绑定 LaTeX 工程＋python3＋Crossref 联网核验 | 形式审查走内置合规清单 |
| `deep-research` | 依赖 `shared/` 契约目录与 python ledger，无法独立装箱 | 内置调研与证据清单提示词 |
| `academic-paper-reviewer` | 依赖 `shared/` 契约目录与 python 校验脚本 | 预评审内置评审角色提示词 |
| `baoyu-diagram` | 依赖 bun/node 与 sharp 图像工具链 | `diagram-design` |
| K-Dense `research-grants` | 面向 NSF/NIH/DOE/DARPA 英文基金体系，不对口中文申报 | 不纳入 |
| ARIS 论文流水线 | 面向 ML 论文实验与 rebuttal，非申报书方向 | 不纳入 |

## 4. 查找、装箱与降级规则

1. **查找顺序**：调用某子技能前，只在 `skills/vendor/<slug>` 中查找；本包不引用全局 `.user_skills`、`.skills` 中的同名技能。
2. **最小体积装箱**：复制子技能时只保留运行时必需文件（`SKILL.md`、`config.yaml`、`references/`、被引用的静态模板、`LICENSE`）；剔除 `README.md`、`CHANGELOG.md`、`examples/`、`evals/`、`docs/`、`tests/`、测试与开发者自检脚本、示例截图与临时产物。
3. **不装重型运行时**：不自动安装 LaTeX、python3 runner、Draw.io、bun/sharp、联网检索服务；需要此类产出时由用户自行准备环境，本包先走内置兜底。
4. **降级记录**：在 `申报状态.md` 的 `依赖状态` 段写明：`vendor 已加载 <slug>` / `不可用（降级：<内置兜底方案>）`。
5. **失败处理**：技能文件缺失、渠道口径不适配时，不反复重试，直接使用内置提示词完成，并在状态文件注明原因。
6. **政策复核触发点**：`nsfc-policy` 为年度快照，出现以下任一情形即视为可能过期——① 新一年度指南/通告发布；② 距上次复核跨年；③ 用户提到“今年/新政策”。此时先读当年指南原文核对，把差异写进约束卡，并在状态文件记 `【待补P1:政策年度复核】`；无法联网核对时，稿中相关数字一律标“以当年指南为准”，不引用快照数值。

## 5. 与外挂的口径差异（以本包为准）

外挂是参考材料，不承担最终口径。出现下列差异时按本包执行，并在状态文件记一条，防止两套标准并存：

| 事项 | 外挂口径 | 本包口径（执行） |
|---|---|---|
| 正文结构 | `nsfc-policy` 自身不一致（一处列四部分含（四），一处只列三项，总述仍写“三部分”）；`nsfc-proposal` 表述为“三个核心模块” | 四部分：（一）立项依据（二）研究内容（三）研究基础（四）其他需要说明的情况 |
| 可行性分析位置 | `nsfc-proposal` 未明确 | （三）研究基础 1. 研究基础与可行性分析 |
| 项目名称字数 | `nsfc-proposal`：20 字以内 | 建议 ≤20 字，以系统字段上限为准 |
| 青年 B 类期限 | 部分外挂与外部解读写 5 年（与青A 混淆） | **3 年**。依据《青年科学基金项目（B类）管理办法》第二条“研究期限为 3 年”及资助期限问答（青C、青B 同列 3 年档，青A 5 年档）；资助强度青B 约 200 万。**后续复核若再遇“5 年”提法，按本条判定为错，不据此修改本包** |
| 评分方式 | `nsfc-reviewers` 要求二元“给过/不给过” | 三档（优先资助/可资助/不资助）＋可选分数；二元结论可作附加判断 |
| 图件产出形态 | 全局 `diagram-design` 产出 HTML 页面，并可用 `scripts/export_svg.py` 等导出 PNG/SVG/PDF | vendor 版**直接产出单个 `.svg`**，无 HTML 外壳、无导出脚本；不提供 PNG/PDF |

> 图件形态的差异是有意为之：申报书要的是能插进 Word 的图，不是可浏览的网页。全局版那套 HTML 页面 + 手动另存的链路，在赶稿时必被跳过，所以 vendor 版直接以 `.svg` 为交付物；字体也随之改为本地栈，因为远程字体在 Word 里取不到。

## 6. 许可与署名

各仓库许可证以其目录内 `LICENSE` 文件为准；打包分发前逐仓库核对许可证类型并保留来源署名。`skills/vendor/` 内是按最小体积复制的外部技能文件（来源仓库、文件数、体积与已剔除项见 `skills/vendor/MANIFEST.md`），调用契约与降级规则写在本文件。
