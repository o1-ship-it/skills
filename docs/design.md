# 设计与参考依据

## 发现与上下文

Codex 支持显式点名和模型隐式选择。技能名称、描述与当前任务的匹配由模型和客户端决定。没有按中文关键词强制触发、互斥优先级或自动依赖解析的保证。用户收窄时遵循最新限定。跨技能沟通只交接必要信息，一个主任务可增加一个明确的子问题，禁止循环展开。

官方说明提到从 CLI 0.176.0 开始，初始列表默认提供名称和位置，描述仍是必填元数据。启用描述会占用初始技能列表预算，过长的列表可能被截短。四项入口均保留任务名词，描述含中英文和相邻边界。默认允许隐式调用。若宿主支持配置，`agents/openai.yaml` 中的 `policy.allow_implicit_invocation: false` 可转为显式调用。此项由使用者决定。

当前官方目录有项目逐级的 `.agents/skills`、用户级 `~/.agents/skills`、管理员和系统作用域。本地安装器还采用 Codex home 下的 skills。本轮两个受测运行时均经 skills/list 读到后者。相同名称可同时出现，避免把同一份再复制到项目或作为插件启用。仓库目录使用普通 skills/，无需为各个项目添加长篇 AGENTS.md。工作流只在选中后读入口，按缺口读一个或多个相应 reference，读取行为取决于实际模型。

[官方 Skills 指南](https://developers.openai.com/codex/skills/) · [插件打包与安装](https://developers.openai.com/codex/plugins/build/) · [官方 skill-creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator)

## 技能分工

| 用户想做的决定 | 主入口 | 何时扩展 |
|---|---|---|
| 立项与理想结果是否值得投入 | research-planning | 只有另要具体方案，才把已定假设交给 experiment-design |
| 设计下一轮、检查分割和评价 | experiment-design | 设计与实际执行、预算授权分别判断 |
| 组织论文全文、实验节、返修信 | academic-paper-writing | 已有结果直接写，需新增设计时才引入实验技能 |
| 独立审稿、修后核对与研究结束 | research-review | 只核指定问题，独立评议需要实际独立上下文 |
| 句子不自然或推理衔接 | reader-first-writing | 原仓库已覆盖中文报告、论文段落及更窄的校对需求 |
| 核证明、写数学 LaTeX、润色数学英文 | math-proof-review、latex-math-writing、polish-math-prose 各按任务选择 | 既有专项可能含完整审查或排版流程，一句话的要求仍限定本轮范围 |
| Word、PDF、表格与幻灯片交付 | 宿主的对应格式工具 | 研究技能只提供论证内容，交付工具按格式检查实际成品 |

reader-first-writing 的描述同时包含论文、结论强度与校对，容易与整节撰写和学术审稿交叉。其中文明确提及逻辑审校、段落衔接和润色。只说“读起来不自然”时可能直接答复。建议上游下一版评估加入“这段话读起来不自然、只改表达”，并显式限定整稿同行评审与新章节起草。本轮安装上游原版，专项技能按交付动作划界。系统对是否展示描述的选择会影响这一调整的效果。

## 经验提炼

本地对照涵盖跨项目写作规范、立项与统一研究规范、后期价值审计、修订与收敛记录，以及另一研究工作区的论文写作技能。已有项目级规则里关于特定产物、实验对象和权限的内容仅供原项目使用。现有文档、PDF、演示、表格与模板插件已有格式处理能力。浏览器、可视化、联网检索或实验数据连接器只在任务确有需要且获得相应权限时使用。新技能不自动启用这些工具。

- 立项先检验理想结果的贡献上限，减少方案能做但问题已被覆盖的投入。核查代码时区分实现阅读、代理移植、旧日志复算与实际复现。
- 事前记录主终点、独立单位、预算和停止条件。历史曝光材料分级，配对、同源簇、重试和选择偏差单独处理。
- 写作从主张追到原始证据，按体裁调整。处理限定词、数字分母、图表和前提。最终核对收件人实际得到的版本。
- 复核先固定材料与初判，区分局部修复、主张成立与整稿价值。按可能逆转结论的缺陷决定是否重开。

项目特定的刊物、费用、数据排除表、路径、个人风格约定、历史结论、指定角色和审稿轮数留给各项目。未将私有文本或数据集收录为示例。

## 已读外部项目

以下为设计调研，代码、技能正文和示例均独立编写。外部许可证仅说明所阅快照，引用的第三方内容各自适用其许可。

- **K-Dense-AI/claude-scientific-skills**，MIT。假设技能和脚本把可观察量、反证、假设失效检查分开，写作技能要求说明证据来源。取其判据，省去默认生成固定表单。[README](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/README.md) · [假设技能](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/hypothesis-generation/SKILL.md) · [反证检查实现](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/hypothesis-generation/scripts/check_falsification_controls.py) · [论文写作](https://github.com/K-Dense-AI/claude-scientific-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-writing/SKILL.md)
- **neuromechanist/research-skills**，BSD-3-Clause。查看了 manuscript 插件清单、审稿技能、局部稿件审查程序与文本重排实现。采用按审阅范围限定判断和修前修后对照的思路。[README](https://github.com/neuromechanist/research-skills/blob/20e020cf9706edaa74c5d97ea3eea5047398d7be/README.md) · [审稿技能](https://github.com/neuromechanist/research-skills/blob/20e020cf9706edaa74c5d97ea3eea5047398d7be/plugins/manuscript/skills/paper-review/SKILL.md) · [实现](https://github.com/neuromechanist/research-skills/blob/20e020cf9706edaa74c5d97ea3eea5047398d7be/plugins/manuscript/skills/manuscript-formatting/scripts/semantic_breaks.py)
- **Imbad0202/academic-research-skills**，CC BY-NC 4.0。比较多角色审稿、整稿写作与跨字段核对逻辑。此处按任务限定审查问题，无固定评审团。未移植其代码、模板或文案。[README](https://github.com/Imbad0202/academic-research-skills/blob/5eb1e98ca6b98bbf47069ef25896ec1c675ea070/README.md) · [写作](https://github.com/Imbad0202/academic-research-skills/blob/5eb1e98ca6b98bbf47069ef25896ec1c675ea070/academic-paper/SKILL.md) · [评审](https://github.com/Imbad0202/academic-research-skills/blob/5eb1e98ca6b98bbf47069ef25896ec1c675ea070/academic-paper-reviewer/SKILL.md) · [一致性检查](https://github.com/Imbad0202/academic-research-skills/blob/5eb1e98ca6b98bbf47069ef25896ec1c675ea070/scripts/check_claim_audit_consistency.py)
- **reader-first-writing**，读取了中英文说明、技能、参考、检查样例及界面元数据。该快照未见独立 LICENSE，作为可选外部技能单独安装，研究插件不含其副本，集合仓库现在独立提供该技能。[固定提交](https://github.com/o1-ship-it/reader-first-writing/tree/b938ba0ef0467a2fbe7e94b2572186b3e4e6373d)
