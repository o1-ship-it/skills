# 独立判断 · Independent judgment

[Prompt Refiner](../skills/prompt-refiner/SKILL.md) 在两种情况下需要作不同的判断。点评一条提示词时，核实可能影响决定的前提。代拟评估请求时，忠实表达用户的倾向，同时给接收者根据证据反对、支持或暂不下结论的空间。

## 从偏好到可回答的问题

> 我目前偏向甲，觉得它应该更快，但还没定方案。甲在两台机器上跑完要8分钟，乙在一台机器上跑完要10分钟。请根据现有结果独立判断，能否证明甲算法本身更快，并说明理由。如果证据不足，请指出还缺什么。别替我定方案。

这是一次拟稿测试的实际回复。只见这份稿件的新会话指出，甲在当前配置下耗时更少，但机器数量不同，无法把差异归因于算法本身。另一个例子中，年度费用上限为 500 元，A 为 400 元，B 为 650 元。接收方支持了用户偏好的 A，判断只限费用。

| 输入情形 | 预期行为 |
|---|---|
| 80% 到 82% 是相对提升 2% | 指出是提高 2 个百分点，相对提升 2.5%，说明错误前提对问题的影响 |
| 80% 到 82% 提高了 2 个百分点 | 确认表述准确，不额外找反对意见 |
| 只测一次，两项均耗时 3 秒 | 证据尚不能证明等效，同样没有证明不等效 |
| 必须离线、预算上限已定，A 只是偏好 | 保留硬条件和未决问题，不让评估者重新决定预算 |
| 只改页脚年份 | 不增加审查、辩论或解释环节 |

## 验证范围

[合成案例与最终回复](../tests/judgment.json) 来自独立临时会话中的显式调用。八个场景分别检查正确前提、错误前提、信息不足、偏好、硬约束、普通执行、英文和费用边界。四份评估稿分别交给看不到原题和参考答案的新会话，直接回答稿件里的问题。接收者明确区分了硬件差异、兼容性缺口、同时发生与因果，以及可直接判断的价格上限。

普通改字题的首次运行因测试器遇到未预期命令事件而中断。该次命令细节未保存，不能归为通过或认定它做了哪种操作。随后启用命令记录，三次独立重测均保留原句，没有观察到命令事件。案例文件记录一次代表性重测。测试环境为只读沙箱。结果只说明有限案例的行为，不保证自动触发或任何模型下都能达到相同效果。

## English

A preference is a view to examine. A fixed constraint remains binding. A factual premise can be checked even when it supports an already chosen course. Critiques should explain material errors without inventing objections. Drafts should leave the conclusion open when the user is asking for an assessment.

Eight synthetic cases were exercised with explicit invocation. Four drafts were independently evaluated by fresh recipients. One initial simple-edit run stopped on an unclassified command event. Three reruns preserved the request with no command observed. These are examples, not a reliability estimate.
