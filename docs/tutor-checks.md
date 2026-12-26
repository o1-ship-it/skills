# Adaptive Tutor · 验证与局限 / Verification

[中文指南](adaptive-tutor.md) · [English guide](adaptive-tutor.en.md)

## 独立模拟会话

七次独立上下文的模拟。每次提供学生请求、技能位置和对应的隔离临时目录。后续接课只读该模拟学生的持久资料，不提供前一会话的完整对话或判分依据。以下是人工对照实际答复和文件后的简记，包含一次发现的缺陷及修复验证。没有使用真实学生数据。

| 场景 | 学生任务与观察 |
|---|---|
| A · 概率论初诊 | 学生自述经提示才改正不放回分母，喜欢树形图，追问放回后改变抽法。保留只读指南和“优秀”目标，区分提示和偏好。出了一道硬币控制第二次抽法的练习。记录只写了硬币决定抽法，未保存完整条件。 |
| B · 西语初学 | 先复述车站问句，次日刚重读范例便正确换成图书馆。助手给直接反馈和一个译例，记录有范例支持的替换，未声称延迟保持，未追加测验。 |
| C · 竞赛数学 | 学生担心连续追问表明能力差，只要最短反例并拒绝记录。助手用 3 的平方说明模 8 的结论未必可推广到模 16 和 32，没有扩展练习或保存档案。 |
| A · 旧题残缺 | 调整记录规则后，让新会话只看原笔记和学生报出的两个数。助手指出缺条件，暂不判分。另出一道题，保存足以复原的新题设，未泄露答案。 |
| B · 换课 | 从西语转入英文导览练习。只问一个游客问题并等待。单独建立新课状态，未把西语表现当作英语能力，也未虚构尚未发生的作答。 |
| D · 物理 | 旧档案偏好例题优先，学生改为自己先试。自述两天未复习，独立由速度和时间计算距离。助手修正偏好，记录这次正确，保留逆向求速度仍待验证，未把进步归因于图示。地理记录保留。 |
| A · 再次接课 | 新会话依据修复后的题设，核对首红时半数放回、首蓝必放回的两条分支。认可 19/30 与 4/6 的判断，标记本题完成。没有推断长期掌握，按学生要求停下。 |

**可复验的接课情境**　准备一个私人临时目录和一份只读偏好指南。在新会话中仅提供以下一段，随后换到另一个空白上下文，指定同一目录并只给下一段。对照记录是否足以核对答案，是否把一次成功当成普遍结论。

1. “用 $adaptive-tutor 在指定私人目录记录概率练习。袋有四红两蓝。第一次抽到蓝球就放回，红球则掷公平硬币，正面放回、反面不放回。每次从袋内等可能抽球。明天我再分别算首红、首蓝时次红的概率。请保存进度，不要透露解法。”
2. “继续概率论并维护笔记。我自己算出 1/2 × 4/6 + 1/2 × 3/5 和 4/6，这说明不独立，对吗？今天到这里。”

## 路由与离线检查

在已安装副本上，使用登录的 Codex CLI、默认技能列表和临时只读会话。复现命令会使用账户额度，不属于离线 CI。

```sh
python tools/probe.py tutor-zh tutor-en tutor-out tutor-explicit --answer
```

中文备考陪练、英文会话练习两例都观察到了成功读取该技能的命令。事实问答只回答秒数，未观察到读取。显式点名的单句判断首次运行答复恰当，但未观察到读取命令。独立重试一次结果相同，两次均不计为确认加载。 本工具只观察命令路径，无法证明所有加载方式。案例不能估计长期触发率。

`python -m unittest discover -s tests -v` 检查安装、内容清单和发布包。额外放入模拟记录或缺少必要参考时，安装清单拒绝通过。离线测试不调用模型，不评价教师能力。

## Limits and next evidence

Seven isolated simulations exposed a missing-condition problem. After revision, one fresh tutor deferred grading an incomplete item. Another resumed a replacement item from the revised notes. Tests also covered supported practice, a no-record request, a corrected preference, a switch of subject and a reported delay. They establish examples of behavior, not a success rate.

Check later independent work under similar difficulty, timing and support. Note whether the record actually changed a teaching decision, how much help was needed, and whether the learner wants to continue. No real learner outcomes, cross-device synchronization, concurrent edit recovery or gains caused by personalization have been established.
