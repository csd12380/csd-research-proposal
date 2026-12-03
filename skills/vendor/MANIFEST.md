# vendor 外挂清单（第三方技能随包记录）

> 本目录存放 `csd-research-proposal` 引用的第三方外挂；`skills/builtin/` 为自建子技能，不在此列。本包引用的技能只从本目录查找，不依赖本机全局 `.user_skills`、`.skills`。命中后读其 `SKILL.md` 执行；缺失或条件不满足时走内置提示词兜底。

- 装箱原则：只取目标子技能的运行时必需文件；不安装 LaTeX、python3 runner、Draw.io、bun/sharp、联网检索等重型运行时；不导出 PNG/PDF。

## 1. 保留清单（开箱可用）

| slug | 来源仓库 | 仓库内技能子路径 | 当前体积 / 文件数 | 运行时条件 | 状态 |
|---|---|---|---|---|---|
| nsfc-proposal | https://github.com/LeonChaoX/qinyan-academic-skills | `skills/04-研究方法与科学思维/nsfc-proposal` | 25.4 KB / 3 | 纯 Markdown | 已随包 |
| scientific-brainstorming | https://github.com/LeonChaoX/qinyan-academic-skills | `skills/04-研究方法与科学思维/scientific-brainstorming` | 19.7 KB / 2 | 纯提示词 | 已随包 |
| nsfc-policy | https://github.com/njzjz/nsfc-agent-skills | `nsfc-policy` | 7.1 KB / 1 | 纯 Markdown；2026 年度口径快照，次年须复核 | 已随包 |
| nsfc-write | https://github.com/njzjz/nsfc-agent-skills | `nsfc-write` | 28.1 KB / 3 | 纯 Markdown 指南；预评审工序与写作护栏取用 | 已随包 |
| nsfc-benzi-audit | https://github.com/jiankang1991/nsfc-benzi-audit | `nsfc-benzi-audit/nsfc-benzi-audit` | 170.4 KB / 13 | 纯文本诊断；不调用脚本 | 已随包 |
| nsfc-reviewers | https://github.com/huangwb8/ChineseResearchLaTeX | `skills/nsfc-reviewers` | 25.3 KB / 11 | 角色提示词＋配置；单组串行，无并行环境与脚本 | 已随包 |
| diagram-design | 由全局同名技能最小化复制入 vendor | 原全局 `.user_skills/diagram-design` | 135.1 KB / 20 | 直接产出单个 `.svg` 的提示词与纯 SVG 模板；不含校验/导出脚本，不导出 PNG/PDF | 已随包 |

> 渠道适用：`nsfc-proposal`、`nsfc-policy`、`nsfc-write`、`nsfc-benzi-audit`、`nsfc-reviewers` 为国自然口径，仅国自然渠道优先加载；其余渠道走内置兜底。`scientific-brainstorming`、`diagram-design` 各渠道通用。

## 2. 仓库隔离核对（多技能仓库只取目标子技能）

| 来源仓库 | 仓内独立技能 | 本包实际取入 | 核对 |
|---|---|---|---|
| qinyan-academic-skills | 约百个学术技能 | 仅 `nsfc-proposal`、`scientific-brainstorming` | 未带入假设成型、生信、医疗等其他技能 |
| ChineseResearchLaTeX | `nsfc-reviewers`、`research-literature-search`、`nsfc-qc`、`parallel-vibe` 等 | 仅 `nsfc-reviewers` 角色提示词部分 | 未带入检索、LaTeX 质检、并行编排等技能 |
| nsfc-agent-skills | `nsfc-write`、`nsfc-figure`、`nsfc-policy`、`nsfc-literature` | `nsfc-write`、`nsfc-policy` | 未带入制图与重复文献技能 |
| nsfc-benzi-audit | 仓内另有 `docs/`、`evals/`、`examples/`、`pics/` 等外围目录 | 仅内层技能目录的运行时 references | 未带入评测夹具、示例与图片外围目录 |
| diagram-design | 示例 HTML、python 校验/导出脚本、页面级皮肤管理、导入/动画/终端类型参考 | 仅 `SKILL.md`、保留的 references 与 3 个纯 SVG 模板（浅色/深色/宽幅） | 未带入示例图、几何校验与 PNG/PDF 导出脚本 |

## 3. 打包时已剔除的非运行时文件

下列上游附带的说明、测试、示例与开发者自检产物未进入本包工作流；重新装箱时按 `external-deps.md` 第 4 节规则保持剔除。

| slug | 已剔除文件 | 说明 |
|---|---|---|
| nsfc-reviewers | `README.md`、`CHANGELOG.md`、`scripts/`（并行计划、清理、定稿、列文件、自检） | 并行环境不启用，串行评审只依赖角色提示词与 references |
| nsfc-benzi-audit | `scripts/`、`agents/` | 致谢号预检脚本与代理目录不参与诊断主流程 |
| nsfc-proposal | `references/LITERATURE_SEARCH.md` | 检索策略；本包不联网检索 |
| diagram-design | `examples/` 全部示例 HTML、`scripts/` 校验与导出脚本、`assets/icons.html`、`primitive-icons.md` 图标集、`onboarding.md`/`profiles.md` 多客户皮肤管理、导入/导出/动画/终端类型参考与未用类型参考；原 HTML 页面模板（`template.html`/`template-dark.html`/`template-full.html`）改为等价的纯 SVG 骨架 | 示例与自动化检查不参与申报流程；不导出 PNG/PDF；HTML 外壳无法插入 Word，故以 `.svg` 为交付物 |
| nsfc-write / nsfc-policy / scientific-brainstorming | 无 | 已为最小单技能集 |

运行时保留：`SKILL.md`、`config.yaml`、`references/`、被流程引用的静态模板与 `LICENSE`。

## 4. 不纳入本包的技能

- `deep-research`、`academic-paper-reviewer`：依赖 `shared/` 契约目录与 python 校验脚本，无法独立装箱；由内置调研、评审角色提示词替代。
- `baoyu-diagram`：依赖 bun/node 与 sharp 图像工具链；制图统一用 `diagram-design`。
- `nsfc-qc`、`nsfc-figure`、`hypothesis-generation`、`research-literature-search`：分别绑定 LaTeX、Draw.io 生态或联网检索运行时，不纳入。
- K-Dense `research-grants`：英文基金体系；ARIS：ML 论文流水线。均不对口中文申报。

## 5. 维护说明

- 升级外挂：以来源仓库目标子技能目录为准，按第 3 节最小化规则重新装箱；不要改动其 frontmatter 的 `name`。
- 许可证：各仓库为 MIT 类开源许可，署名与 LICENSE 随技能目录保留。
- 不可用判定：读其 `SKILL.md` 前置条件；运行时条件不满足时，在申报状态文件标记“不可用（降级：内置提示词）”，不自动安装重型软件。
