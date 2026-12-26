# 设计记录

## 哪些工作交给宿主

- [Codex 命令](https://developers.openai.com/codex/cli/slash-commands/)支持在同一工作中压缩上下文，或基于当前会话分叉。目标未变且历史均可共享时可直接使用原生能力。只想换窗口继续同一线程可优先恢复原会话。涉及接收范围变化、需保留精确原句或交给不同主体时再制作交接包。
- [App Server](https://developers.openai.com/codex/app-server/) 提供 thread/compact/start。返回请求成功不代表完成，实验另等 contextCompaction 和 turn/completed。接口只用于验证。实际技能不依赖某版本的 RPC。
- [Memories](https://developers.openai.com/codex/memories/) 可能使新聊天仍看到此前背景。独立判断需控制提供的文件、工作区、记忆和继承方式。仅要求回避既有评价不能证明未见过评价。
- [Skills](https://developers.openai.com/codex/skills/) 负责发现和按需使用。正文不注册自动化。上下文接近极限时宜主动留档。若未来原生能力支持按角色投影、失效记录和可审计来源，优先对原生输入跑同一套案例，删除失去必要性的手工步骤。

## 读过的开源实现

- [taige221/session-handoff-skill](https://github.com/taige221/session-handoff-skill/blob/59126a6a089384928b87744df0a79259c1e86728/README.md) 采用 MIT 许可，阅读了 [入口](https://github.com/taige221/session-handoff-skill/blob/59126a6a089384928b87744df0a79259c1e86728/skills/session-handoff/SKILL.md)和[十节模板](https://github.com/taige221/session-handoff-skill/blob/59126a6a089384928b87744df0a79259c1e86728/skills/session-handoff/assets/session-handoff-template.md)。其已核实工作、假设、待验证事项和工作区快照适合软件接续。这里仅参考组织方法，未打包其模板或代码。
- [jumpifequal/handoff-skill](https://github.com/jumpifequal/handoff-skill/blob/0e6cb31a66ede5c4791e8fa077e23bee002bb698/README.md) 采用 MIT 许可，查看了[入口](https://github.com/jumpifequal/handoff-skill/blob/0e6cb31a66ede5c4791e8fa077e23bee002bb698/SKILL.md)、[接手说明](https://github.com/jumpifequal/handoff-skill/blob/0e6cb31a66ede5c4791e8fa077e23bee002bb698/docs/intake.md)和[压缩前钩子](https://github.com/jumpifequal/handoff-skill/blob/0e6cb31a66ede5c4791e8fa077e23bee002bb698/scripts/codex_handoff_hook.js)。参考交出与接手分工，以及保留原始证据的做法。没有移植脚本、启用钩子或把原始会话写入项目。未对该项目做效果排名。

## 研究依据

- [LongMemEval](https://arxiv.org/abs/2410.10813) 把时间推理、知识更新、跨轮记忆与信息不足分开评估。交接时将授权丢失和误判有效区分开。
- [Lost in the Middle](https://arxiv.org/abs/2307.03172) 提示关键信息位置值得关注。交接时提取位于长对话中段的纠正，保留原始出处。
- [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778) 区分可从磁盘恢复的进度与只能从对话恢复的行为约束。因此单独检查判定正确性、授权分类和接手后的产物。

上述研究提供问题设计依据。这里未复现原论文基准，也没有把论文结果当成本技能的性能数据。

## 取舍

主路径为简短文本。持久化只在用户要求时发生。附加脚本通过区域、记录类别、明确替换关系和盲评选入清单减少机械错误。没有向量库、后台扫描或模型供应商依赖。普通权限记录是历史事实，交接时不自动转换成接手者的执行权。不可见的撤销无法通过文本推断，重要操作回到有权来源核验。

把已有短包交给新会话也可以直接做任务。涉及过期授权、断点或工作区变化时，再按需使用接手指引。短任务不强制阅读结构化记录说明。
