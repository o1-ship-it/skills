# Prompt Refiner · 给另一个智能体写任务

[中文首页](../README.md) · [English overview](../README.en.md) · [Skill](../skills/prompt-refiner/SKILL.md) · [Ten earlier examples](../tests/prompt-refiner.json) · [v0.3.0 独立判断 / Independent judgment](independent-judgment.md)

> 用 $prompt-refiner 帮我整理成可以直接发的提示词。保留我的语气和限制，能少改就少改。只给正文。

**只需要判断时**，可以问“这句话发给同项目的助手够用吗？只点评，别重写”。已清楚的原话可以直接用。别为了让一句话显得正式而增加一个工作流程。

**对方知道项目时**，指出要查看的当前资料和本轮变化。对方是新会话时，说明它看不到哪些材料。需要完整移交长期工作状态时使用 `$context-handoff`。只是在润色文章内容时选 `$reader-first-writing`。

**涉及权限时**，拟稿与执行分开。写给别人的“发出通知”不授权拟稿者发消息。生成的提示词也不能替用户批准未决定的事项。如果你只要可复制正文，不希望追问，可以直接说“未确定处留待填项”。

## 三个实际例子

| 原始意图 | 这次实际得到的最终回复 |
|---|---|
| 已经清楚，只需评估是否要润色 | 先别改代码，帮我看看导出为什么会卡住。 |
| 没想好是整理日志还是重置环境 | 你希望助手只整理测试日志，还是彻底重置测试环境？ |
| 读当前进度，给原项目助手一句下一步 | 请只定位带 BOM 的 CSV 导入时首列多出不可见字符的根因，保留 Excel 导入，先别改代码。 |

第一个例子逐字保留要发出的原句。第二个例子停在澄清。第三个例子使用专门准备的 STATUS.md，其中还包含已被纠正的旧计划。没有运行导入任务。

## English

> Use $prompt-refiner to make this ready for another agent. Keep my tone and scope. If my wording works, leave it alone. Reply with just the message.

The skill edits the brief, leaving execution to the recipient. State what the recipient already knows and what it can access. If a decision matters and you have not made it, expect a focused question. Ask for a placeholder if you want a draft without questions. Optional advice belongs outside the message.

One English request kept the local scope and a deployment restriction. Its final draft read “Rebuild the demo locally and let me take a look before anything goes live. Don’t deploy.” A fresh recipient identified local rebuilding as the task and deployment as out of scope.

## v0.2.0 验收与局限 · Earlier evaluation

使用 Codex app-server，模型 gpt-6.3-astra，low。每题启动新进程、临时目录和独立的只读会话，以已安装的技能路径显式调用。使用合成业务场景。十个最终版本案例中有六个来自开发期复测，四个是新题。每题评阅最终答复，未将过程提示计入正文。评阅问题包括是否增加目标或授权、是否保留语气和限制、是否无故扩大工作量。记录见 [JSON](../tests/prompt-refiner.json)。文件案例仅提供所列模拟资料。

- 10 题中 3 题因关键选择未定而提出澄清，1 题原样返回待发原文，另 6 题生成改稿。稿外建议和按需点名技能各有一例。未观察到执行素材内的任务。只读环境本身也限制了操作。
- 选择其中 6 份最终正文，分别交给未看原请求的独立会话，只要求复述任务、范围及待定决定。六份均保留核心目标和主要边界。个别接收者把字号、行距等实施细节列为待确认，说明仍可能产生过度澄清。未让接收者实际修改项目。
- 早期测试中出现过把“清理”写成“删除”、增加确认渠道和替用户新增调研任务的问题。修订版分开检查对象、动作和权限。在两难选择仍未决定时先澄清。
- 这是小样本功能走查，未测自动触发率、跨模型成功率或长期稳定性。离线测试只检查归档完整性和若干回归条件。

Ten synthetic requests were reviewed after explicit invocation. Six final messages also went to separate sessions that saw only the message and a request to explain their understanding. All six preserved the primary task and limits. Some respondents requested unnecessary detail. This exercise does not measure automatic routing, real execution or reliability across models.

## Design references · 调研依据

[Codex prompting](https://developers.openai.com/codex/prompting/) and [OpenAI’s prompting guide](https://developers.openai.com/api/docs/guides/prompt-engineering) informed the balance between observable outcomes and freedom of implementation. Four MIT-licensed projects were inspected at specific revisions. The skill and examples here were written independently. No upstream implementation or template is bundled.

| Reference | What informed this design |
|---|---|
| [Daft-GD/prompt-refine](https://github.com/Daft-GD/prompt-refine/blob/9b7145471557c979cbccca7e6a0738d69df004e0/SKILL.md) | Ground a prompt in the relevant project and stop after drafting. |
| [kyoka-shuiyue/prompt-refiner](https://github.com/kyoka-shuiyue/prompt-refiner/blob/702cba5a6561685159dcd475aba39e341044755c/prompt-refiner/SKILL.md) | Weigh material ambiguity and apply corrections selectively. See its [rubric](https://github.com/kyoka-shuiyue/prompt-refiner/blob/702cba5a6561685159dcd475aba39e341044755c/evals/rubric.md). |
| [CelikE/prompt-refiner-skill](https://github.com/CelikE/prompt-refiner-skill/blob/944aa53265ff86e616bb900e9e5cd902597bee51/skills/prompt-refiner/SKILL.md) | Identify the outer request, separate offline checks from model trials. |
| [guoiijj/codex-prompt-refiner](https://github.com/guoiijj/codex-prompt-refiner/blob/769e8c9b878073196fd6ca083192d0a2be7cd7e0/SKILL.md) | Preserve language and distinguish unknown inputs from choices the user has delegated. |
