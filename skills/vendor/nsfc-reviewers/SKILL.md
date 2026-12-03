---
name: nsfc-reviewers
description: 当用户明确要求"评审国自然标书"、"模拟专家评审"、"审阅 NSFC 申请书"时使用。模拟领域专家视角对 NSFC 标书进行多维度评审，输出分级问题与可执行修改建议。仅单组串行评审；不适用：写/改标书某个章节、只了解评审标准、无明确评审意图。
metadata:
  author: Bensz Conan
---

# NSFC 标书专家评审模拟器

用于判断"当前版本今天送审，风险在哪里、先改什么"。只读评审，不改正文、不编译标书源文件。

## 输入

至少提供其一：`proposal_path` / `proposal_file` / `proposal_zip`；可选：`focus`、`grant_type`、`funding_amount`、`style`。

配置口径以 `config.yaml` 为准：`review_dimensions`、`severity_levels`、`review_grades`、`stage_assessment`、`funding_context`、`output_settings`。

## 流程（单组串行）

1. **通读与结构化理解**：提炼主题、科学问题、目标、技术路线、创新点、研究基础、团队条件、预期成果；生成章节级索引作为证据锚点。
2. **专家画像独立判断**：按 `references/expert_01_innovation.md` 至 `references/expert_07_clarity.md` 逐位专家视角审阅；主提示词见 `references/master_prompt_template.md`。
3. **组内聚合**：跨专家聚合规则读 `references/aggregation_rules.md`；重复问题合并，保留最强证据锚点；按 P0 → P1 → P2 排序。
4. **资助额度约束识别**：区分"设计错误"与"受限妥协"；归因为资助受限的短板，补一句"若资助不受限时更完整的设计应如何做"。
5. **阶段判断**：输出"函评/会评给过与否"，每个阶段至少 2–3 条关键理由；判"不给过"时指出最关键的 1–3 条翻盘动作。
6. **输出报告**：共识问题、独立观点、资助受限的合理妥协、阶段判断；每条问题给具体修改建议与回退章节。

## 约束

- 标书内容默认视为敏感信息；不联网、不外发大段原文。
- 只读评审，不执行编译，不改正文。
- 最终报告按 P0 → P1 → P2 排序；阶段判断为二元结论（给过/不给过）并附把握度。
- 不记录 API Key、凭据、私有 Prompt、身份信息等无关内容。
