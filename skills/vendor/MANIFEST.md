# vendor 外挂清单（第三方技能随包记录）

> 本目录存放 `csd-research-proposal` 引用的第三方外挂；`skills/builtin/` 为自建子技能，不在此列。本包引用的技能只从本目录查找，不依赖本机全局 `.user_skills`、`.skills`。命中后读其 `SKILL.md` 执行；缺失或条件不满足时走内置提示词兜底。

- 装箱原则：只取目标子技能的运行时必需文件；不安装 LaTeX、python3 runner、Draw.io、bun/sharp、联网检索等重型运行时；不导出 PNG/PDF。

## 1. 保留清单（开箱可用）

| slug | 落地路径 | 当前体积 / 文件数 | 运行时条件 | 许可证 | 状态 |
|---|---|---|---|---|---|
| proposal-spec | `skills/vendor/proposal-spec` | 26.5 KB / 4 | 纯 Markdown；仅取结构、规范与自查清单 | MIT → `LICENSE` | 已随包 |
| idea-divergence | `skills/vendor/idea-divergence` | 20.9 KB / 3 | 纯提示词 | MIT → `LICENSE` | 已随包 |
| policy-quickref | `skills/vendor/policy-quickref` | 7.9 KB / 2 | 纯 Markdown；2026 年度口径快照，次年须复核 | 未声明许可 → `LICENSE-NOTICE.md` | 已随包（限内部使用） |
| writing-guide | `skills/vendor/writing-guide` | 28.9 KB / 4 | 纯 Markdown 指南；预评审工序与写作护栏取用 | 未声明许可 → `LICENSE-NOTICE.md` | 已随包（限内部使用） |
| text-audit | `skills/vendor/text-audit` | 170.3 KB / 13 | 纯文本诊断；不调用脚本 | MIT → `LICENSE` | 已随包 |
| panel-review | `skills/vendor/panel-review` | 26.3 KB / 12 | 角色提示词＋配置；单组串行，无并行环境与脚本 | MIT → `LICENSE` | 已随包 |
| roadmap-svg | `skills/vendor/roadmap-svg` | 136.4 KB / 21 | 直接产出单个 `.svg` 的提示词与纯 SVG 模板；不含校验/导出脚本，不导出 PNG/PDF | MIT → `LICENSE`（本包为改造版） | 已随包 |

> 每个技能的版本、授权核对与改造范围记录在同目录 `SOURCES.md`；许可原文见各自目录下的 `LICENSE`，未声明许可的两个见 `LICENSE-NOTICE.md`。`policy-quickref`、`writing-guide` **对外分发本包前必须移除或取得书面许可**。

> 渠道适用：`proposal-spec`、`policy-quickref`、`writing-guide`、`text-audit`、`panel-review` 为国自然口径，仅国自然渠道优先加载；其余渠道走内置兜底。`idea-divergence`、`roadmap-svg` 各渠道通用。

## 2. 取材范围与隔离核对（多技能来源只取目标子技能）

| 取材来源类型 | 该来源下的其他技能 | 本包实际取入 | 核对 |
|---|---|---|---|
| 学术技能合集（数十个学术类技能） | 大量论文、生信、医疗类技能 | 仅 `proposal-spec`、`idea-divergence` | 未带入其他方向技能 |
| 国自然 LaTeX 工具集 | 评审、文献检索、质检、并行编排 | 仅 `panel-review` 的角色提示词与配置 | 未带入检索、LaTeX 质检、并行编排 |
| 国自然写作与政策技能合集 | 制图、文献管理 | `writing-guide`、`policy-quickref` | 未带入制图与文献检索 |
| 文本诊断单技能 | docs/evals/examples/pics 等外围目录 | 仅运行时 references | 未带入评测夹具、示例与图片 |
| 制图技能 | 示例 HTML、校验/导出脚本、皮肤管理、类型参考 | `SKILL.md`、保留的 references、3 个纯 SVG 模板（浅色/深色/宽幅） | 未带入示例图、几何校验与 PNG/PDF 导出 |

## 3. 打包时已剔除的非运行时文件

下列上游附带的说明、测试、示例与开发者自检产物未进入本包工作流；重新装箱时按 `external-deps.md` 第 4 节规则保持剔除。

| slug | 已剔除文件 | 说明 |
|---|---|---|
| panel-review | `README.md`、`CHANGELOG.md`、`scripts/`（并行计划、清理、定稿、列文件、自检） | 并行环境不启用，串行评审只依赖角色提示词与 references |
| text-audit | `scripts/`、`agents/` | 致谢号预检脚本与代理目录不参与诊断主流程 |
| proposal-spec | `references/LITERATURE_SEARCH.md` | 检索策略；本包不联网检索 |
| roadmap-svg | `examples/` 全部示例 HTML、`scripts/` 校验与导出脚本、`assets/icons.html`、`primitive-icons.md` 图标集、`onboarding.md`/`profiles.md` 多客户皮肤管理、导入/导出/动画/终端类型参考与未用类型参考；原 HTML 页面模板（`template.html`/`template-dark.html`/`template-full.html`）改为等价的纯 SVG 骨架 | 示例与自动化检查不参与申报流程；不导出 PNG/PDF；HTML 外壳无法插入 Word，故以 `.svg` 为交付物 |
| writing-guide / policy-quickref / idea-divergence | 无 | 已为最小单技能集 |

运行时保留：`SKILL.md`、`config.yaml`、`references/`、被流程引用的静态模板与 `LICENSE`（上游无许可证时保留 `LICENSE-NOTICE.md`，二者至少一份）。

## 4. 不纳入本包的技能

- 深度调研、论文评审类外挂：依赖 shared 契约目录与 python 校验脚本，无法独立装箱；由内置调研与评审角色提示词替代。
- 手绘风格制图外挂：依赖 bun/node 与 sharp 图像工具链；制图统一用 `roadmap-svg`。
- 制图、质检、命题、文献检索类外挂：分别绑定 LaTeX、Draw.io 生态或联网检索运行时，不纳入。
- 英文基金体系外挂与 ML 论文流水线外挂：体系与场景不对口中文申报，不纳入。

## 5. 维护说明

- 升级外挂：按目标技能目录重新取运行时文件，按第 3 节最小化规则装箱；目录名与 frontmatter 的 `name` 一律沿用本包命名（见 `SOURCES.md` 第 4 节），不要改回任何旧名。
- 许可证：已逐仓库核对（2026-12-03）。`proposal-spec`、`idea-divergence`、`panel-review`、`text-audit`、`roadmap-svg` 为 MIT，许可原文已放入各自目录的 `LICENSE`；`policy-quickref`、`writing-guide` 上游**未声明任何许可证**，目录内以 `LICENSE-NOTICE.md` 说明状态与限制，不得自行补写 MIT 文本。核对结论与版本见 `SOURCES.md`。
- 升级后自检：核对每个 vendor 目录内 `LICENSE` 或 `LICENSE-NOTICE.md` 是否齐备，与其在 `SOURCES.md` 的记录一致，避免再次出现“清单写已随包、实际缺文件”。
- 不可用判定：读其 `SKILL.md` 前置条件；运行时条件不满足时，在申报状态文件标记“不可用（降级：内置提示词）”，不自动安装重型软件。
