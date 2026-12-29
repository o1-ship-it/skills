# Changelog

## 0.7.1

- Academic Paper Writing now tailors figures to the reading task. Keep routine comparisons easy to read, make unusual findings visible and preserve explanatory detail in mechanism diagrams.
- 仅调整论文插图指南与入口验收语。常规数据图按比较需要取舍元素，保留必要的尺度、基线和不确定性。其余七个技能与安装方式不变。见[示例](docs/figures.md)。

## 0.7.0

- Academic Paper Writing now considers the visual explanation of a contribution during manuscript planning. An optional [figure guide](skills/academic-paper-writing/references/figures.md) covers design, evidence, editable production and inspection of rendered results.
- 论文写作增加按需加载的科研插图指南，区分观测、数学构造和机制假设。新增[合成图例与盲评记录](docs/figures.md)。其余七个技能保持 v0.6.1 内容。
- No mandatory drawing tools, new runtime dependencies or installation changes.

## 0.6.1

- Restore the full `research-planning` directory from v0.5.1 in the standalone package, collection and Research Toolkit plugin. The other seven skills are unchanged from v0.6.0.
- 单独将 `research-planning` 完整恢复到 v0.5.1，单项包、合集和研究插件均已同步。其他七个技能保持 v0.6.0 内容。

## 0.6.0

- Paper writing connects a finding to its practical cost and keeps essential reasoning in the main text. Reader edits preserve the full supported result and remove repeated qualifications.
- Planning separates reversible exploration from formal investment. Review checks what still holds and when new evidence could change the decision. Experiment Design retains the v0.5.1 runtime after [blinded comparisons](docs/calibration.md).
- 论文写作突出真实收益和代价，正文保留关键推理。局部润色只限定证据不足的部分。规划区分小试和正式投入，审稿区分仍成立的发现与必须补证的推断。实验设计沿用原规则，补充[分阶段示例](docs/research.md)。
- Eight standalone skills and four research plugin members. Discovery descriptions and installation paths are unchanged.

## 0.5.1

- Restore the entire `research-review` directory from v0.4.0, including its discovery description and review closure guidance. Research Planning and Experiment Design retain the v0.5.0 changes. No other skill content changed.
- 仅将审稿技能恢复到 v0.4.0。研究规划和实验设计保留 v0.5.0 的改进。

## 0.5.0

- Research Planning checks whether the next milestone will still resolve the original question. Experiment Design compares prior runs and reconciles cumulative spending before proposing staged funding. Research Review separates required evidence from optional extensions.
- See the [worked decisions](docs/research.en.md) and [中文示例](docs/research.md). The same eight standalone skills and four-skill research plugin remain available. No project records, account access or migration required.
- Research packages now reject missing or unlinked reference notes.

## 0.4.0

- Add [Adaptive Tutor](docs/adaptive-tutor.md) for goal-specific practice, optional private records and follow-up across sessions. Existing Markdown guides work without conversion.
- Include the standalone tutor and its reference in the collection. Keep personal records out of release archives. Existing installs need no migration. The research plugin still includes only the original four skills.
- [Verification and limits](docs/tutor-checks.md) cover simulated learners, missing context and privacy boundaries. No claims about real learning gains.

## 0.3.0

- Unify the three project histories, tests, guides and tools. Remove upstream snapshots and the sync step.
- Keep independent installs, the four-skill research plugin and legacy management groups.
- Preserve independent judgment in prompt critiques and evaluation drafts. Distinguish a preference, a fixed constraint and a claim to verify.
- See [migration](docs/migration.md) for original repositories and compatibility.

## 0.2.0

- Add Prompt Refiner for drafting requests to another agent without executing them.
- Preserve good prompts, tone, corrections and pending decisions. Include specific skills only when relevant and available.
- Keep all six existing skill snapshots unchanged.

## 0.1.0

Six independently installable skills for research, reader-first writing and scoped context transfer. Pinned snapshots preserve the individual projects as the source of truth.
