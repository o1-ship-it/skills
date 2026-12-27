# Research decisions · 使用验证

[中文](research.md) · [English](research.en.md)

## 能区分的决定

| 合成问题 | 判断依据 |
|---|---|
| 仿真提速值得继续投入吗 | 核心目标是减少实际差错。检查转化证据，允许保留降低测量成本的价值。 |
| 同一批原输出改算中位数 | 复算通常足够。若改变观测条件或估计独立重复的变异，另作判断。 |
| 工作日记录能支持周末承诺吗 | 可提出最小新观测。累计 30 已含 8，限额 36 时一批 4 可容纳，两批超限。 |
| 审稿人要求增加场地 | 限原场地的主张可注明边界。坚持外推而缺独立证据时需补证。 |
| 只报进度 | 直接答复，无须启动研究流程。 |

## v0.5.0 触发观察 / Routing observations

下列结果仅对应 v0.5.0 开发期间的测试。v0.5.1 已恢复旧版审稿入口，未重新测试自然触发。

These observations predate the review rollback. Automatic selection was not retested for v0.5.1.

在临时只读会话里，每种设置各试五个科研问题和一个进度问题。以成功读取目标技能文件的命令为观察依据。更新前和首轮更新后均未在五个普通问题中观察到目标读取。原有[通用提示](../examples/research-session.txt)下为 3/5，包含一次额外读取。最后只微调了两份按需参考，入口未变。将以下分工提示放在问题前为 5/5，其中一次工作区发现超时后重试成功。所有设置下，进度题都没有观察到读取。

> 科研决策按需只读最匹配的一项 SKILL.md。阶段去留用 research-planning，实验复用与经费申请用 experiment-design，审稿补证用 research-review。只问进度就直接答。

The optional preface names the skills. It is guided selection, separate from spontaneous retrieval. In six synthetic cases per setting, the five substantive requests produced 0/5 observed target reads both before and after the initial revision, 3/5 with the generic reminder and 5/5 with the scoped preface above after a discovery retry. The status request had no observed reads. This was a small CLI check with low reasoning effort, not an estimate of long-term reliability. No global instructions were changed.

## Optional checks

Run in an isolated checkout. The first command is offline. The second uses the signed-in Codex account and consumes quota. Use the examples above to assess the answers separately from recorded file reads.

```sh
python -X utf8 -m unittest discover -s tests -v
python tools/probe.py invest-stage invest-fund invest-repeat invest-referee invest-required invest-routine --answer --effort low
```

The six prompts in [cases.json](../tests/cases.json) are synthetic. A successful file read is observable evidence of retrieval. A good answer alone cannot identify which instructions were loaded. No project files or paid experiments are needed.
