# vendor 来源、授权与改名记录（内部档案，不对外展示）

核对时间：2026-12-03
核对方式：GitHub API 读取仓库元数据与默认分支 → 抓取上游许可证原文 → 与随包文件逐字节/归一化比对。

> 本文件是包内**唯一**记录上游来源的地方。七个外挂的目录名、`SKILL.md`、`MANIFEST.md`、`references/` 与 `skills/builtin/` 全部使用本包命名，不含任何上游仓库标识；只有本文件保留可追溯信息。对外展示或分发时本文件随包保留、不随技能正文露出。

## 1. 逐技能核对结果

| 现 slug | 上游仓库 | 上游原路径 | 核对 commit | 许可证 | 目录内许可文件 |
|---|---|---|---|---|---|
| proposal-spec | https://github.com/LeonChaoX/qinyan-academic-skills | `skills/04-研究方法与科学思维/nsfc-proposal` | `df5a498a81e0`（2026-07-20） | MIT，© 2026 LeonChaoX（仓库根 `LICENSE`） | `LICENSE` 原文 |
| idea-divergence | https://github.com/LeonChaoX/qinyan-academic-skills | `skills/04-研究方法与科学思维/scientific-brainstorming` | `df5a498a81e0`（2026-07-20） | MIT，与上行同一份仓库级许可 | `LICENSE` 原文 |
| policy-quickref | https://github.com/njzjz/nsfc-agent-skills | `nsfc-policy` | `ac06208c6aa1`（2026-08-27） | **无许可证**：仓库无 LICENSE/COPYING，README 与 SKILL.md 均无声明 | `LICENSE-NOTICE.md` |
| writing-guide | https://github.com/njzjz/nsfc-agent-skills | `nsfc-write` | `ac06208c6aa1`（2026-08-27） | **无许可证**：同上 | `LICENSE-NOTICE.md` |
| text-audit | https://github.com/jiankang1991/nsfc-benzi-audit | `nsfc-benzi-audit/nsfc-benzi-audit` | 随包既有文件 | MIT，© 2026 nsfc-benzi-audit contributors | `LICENSE`（与上游逐字节一致，复核通过） |
| panel-review | https://github.com/huangwb8/ChineseResearchLaTeX | `skills/nsfc-reviewers` | `9f4667f4eebe`（2026-12-02） | MIT，© 2024 Weibin Huang（仓库根 `license.txt`） | `LICENSE` 原文 |
| roadmap-svg | https://github.com/cathrynlavery/diagram-design | `skills/diagram-design` | `8a6398c954b6`（2026-12-01） | MIT，© 2025 Cathryn Lavery（仓库根 `LICENSE`） | `LICENSE` 原文 |

## 2. 改造与衍生说明

- `roadmap-svg`：非原样复制。交付物由 HTML 外壳改为单个自包含 `.svg`；图型收缩到申报书用得上的流程/过程/步骤/时间线/分层/泳道/数据流/循环/甘特等；剔除示例 HTML、校验与导出脚本、图标资产与多客户皮肤。frontmatter 标 `version: 2.7-svg`。按 MIT，修改与再分发须保留版权与许可声明，故 `LICENSE` 随目录保留。
- `proposal-spec`：裁剪版，去掉上游的文献检索参考（`references/LITERATURE_SEARCH.md`），frontmatter 标 `1.0.0-trimmed`。
- `panel-review`：仅取角色提示词、`config.yaml` 与 references；未带入并行编排脚本。
- `policy-quickref`、`writing-guide`、`text-audit`、`idea-divergence`：原文照录，未改正文。

## 3. 分发前检查清单

1. `policy-quickref`、`writing-guide` 上游未授权（未声明许可即保留所有权利）：对外分发本包前必须先取得书面许可，或从包内移除这两个技能，改走 `references/external-deps.md` 第 2 节内置兜底。
2. 五个 MIT 外挂的 `LICENSE` 必须随目录保留，不得删除或改写；这是再分发时的署名义务。
3. 每次重新装箱后，用本表 commit 比对上游是否换过许可证；上游补发 LICENSE 的，以新文件覆盖 `LICENSE-NOTICE.md`。
4. 任何文档、frontmatter、目录名都不得写入上游仓库名；来源信息只允许出现在本文件。

## 4. 改名对照表（2026-12-03 全量改名）

| 上游原名 | 本包 slug | 中文名 | 说明 |
|---|---|---|---|
| `nsfc-proposal` | `proposal-spec` | 申报书结构与规范 | 首次改名 |
| `scientific-brainstorming` | `idea-divergence` | 选题发散 | 首次改名 |
| `nsfc-policy` | `policy-quickref` | 政策与申请代码速查 | 上一轮已改 |
| `nsfc-write` | `writing-guide` | 写作规范与评审扣分点 | 上一轮已改 |
| `nsfc-benzi-audit` | `text-audit` | 表述与文本诊断 | 首次改名 |
| `nsfc-reviewers` | `panel-review` | 多角色串行评审 | 首次改名 |
| `diagram-design` | `roadmap-svg` | 技术路线图 | 首次改名 |

改装范围：目录名、`SKILL.md` 的 frontmatter `name`、`MANIFEST.md` 与 `references/external-deps.md` 的表格与正文、`references/writing-guards.md`、`skills/builtin/chapters/*` 与 `skills/builtin/processes/*` 的调用点、`panel-review/config.yaml` 的 `skill_info.name` 与默认输出文件名、`roadmap-svg` 三个 SVG 骨架的标题注释、`panel-review/references/master_prompt_template.md`。同时移除了 frontmatter 中的 `author`/`skill-author` 元数据与 `config.yaml` 的 `author` 字段（版权署名仍在各自 `LICENSE` 内，未删）。

**改名只改标识，不改授权状态**：`policy-quickref`、`writing-guide` 仍为未声明许可、默认保留所有权利，第 3 节第 1 条照旧生效。
