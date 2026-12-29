# Evidence and scope · 证据与范围

> 这里记录 v0.6.0 的评测。v0.6.1 已将研究规划恢复到 v0.5.1。
> These results describe v0.6.0. The v0.6.1 release restores Research Planning from v0.5.1.

[中文示例](research.md) · [Worked example](research.en.md) · [Synthetic tasks and votes](../tests/calibration.json)

## 如何读结果

针对五个技能，各用独立的临时 Codex 会话，对比 v0.5.1 与开发中的候选版本。初测、复验各用 22 道中文合成题，两轮顺序不同。每轮按技能将 4 或 6 道题放入同一次请求，提供该版本的入口和本批相关参考页。每个版本独立作答，未提供答案。关闭记忆、联网搜索，禁止读文件和调用工具。

每对答复由两个新的同模型会话分别盲评。第一位按题随机排列，第二位交换左右。评委看题目和答案，不看版本、技能规则或历史评价。评判依据包括任务执行、事实与推断、已有价值和真实缺陷、清晰度与可用性。复验加强了能否直接使用和改变决策的要求。候选获胜、平局、原版获胜分别记为 +、=、-。每题四个符号按轮次、评委排列。

## Results · 结果

按候选胜 / 平 / 原版胜统计。初测与复验后，写作、润色、规划各用 3 个新场景，设计另用 5 个，共 58 题、116 对答复、232 次评判。各列的题、候选文本或评分提示有变，不能横向当作同一版的连续成绩。

| Skill | 初测 Dev | 复验 Validation | 修订后新题 Revision |
| --- | --- | --- | --- |
| academic-paper-writing | 0 / 14 / 2 | 4 / 7 / 5 | 6 / 2 / 4 |
| reader-first-writing | 0 / 16 / 0 | 8 / 5 / 3 | 0 / 4 / 8 |
| research-planning | 0 / 16 / 0 | 3 / 6 / 7 | 5 / 3 / 4 |
| experiment-design | 3 / 13 / 0 | 2 / 4 / 10 | 5 / 4 / 11 |
| research-review | 0 / 24 / 0 | 9 / 14 / 1 | — |

## 发布取舍

- 写作和规划采用第三列版本。摘要同时写节电收益和温度余量，规划能给出先核对一次计数或做可逆对照的决策。优势很小，仍可能漏掉第二个缺失分母或旧记录的测量口径。
- 润色采用第二列版本。试用更强的压缩示例后，评委认为明确的外推限制也被删了。即使样本范围已隐含部分限制，仍优先保证忠实。
- 实验设计沿用 v0.5.1。两次后续测试中候选对测量偏差、混杂或补测条件的处理不够稳定。使用示例保留小试与正式验证的区别。
- 审稿从 v0.5.1 已恢复的规则出发。第二列候选识别了泄漏、删除失败样本和反例。一次落后在没提到可有依据地收窄输入域。发布前把反例条款明确限定为全称保证，另用有容错率、无例外保证、预热混杂三题做单版检查，均给出相应裁定。这三题不计盲评分。

## 怎样复查

把题库里的 prompt 单独给答题者，隐藏 votes。新旧版使用相同顺序和篇幅要求，逐题打乱版本身份交叉复评。另行核对事实，例如订单准时率必须以全部订单为分母，重复读数不能增加独立地点数。审稿需净胜且没有新增重大漏判才换版。评委偏好不能证明事实正确。

初测暴露出写作候选会把词错率换成不同指标，也会多写一句。复验改用全新题目，保留初测记录。每轮答题和评判均使用 gpt-6.3-astra、low。评分共享模型、题目和批次，不能看作独立抽样。测试只覆盖已提供技能内容的短任务，无法估计自然触发率、长期项目效果或真实审稿结果。

## English

The first two suites each compared a candidate against v0.5.1 on 22 synthetic Chinese tasks. A targeted revision suite added 14 tasks, including one in English. Each cell shows candidate wins / ties / baseline wins. Two runs used fresh answer sessions per skill and version. Two new same-model judges compared each randomized pair with positions reversed. The later suites emphasized practical decisions and usable edits. Hide the votes before testing. Cases and candidates changed between suites. Do not pool columns.

We kept the revision for paper writing and planning, the validation candidate for reader edits, and the baseline for experimental design. Review required a net win with no new critical misses. The validation candidate passed this gate. The release clarifies that a single counterexample defeats a universal guarantee. Three separate, unblinded checks covered a rate target, a universal guarantee and a confound.

A development answer substituted a different metric for word error rate. Another exceeded the sentence budget. We revised the candidate before the second suite. Tasks share batches, judges share a model and all instructions were supplied explicitly. Results do not establish automatic activation, long-term scientific outcomes or statistical superiority. Only synthetic prompts and preference codes are included.
