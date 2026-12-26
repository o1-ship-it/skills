# Reader-First Writing

**读者第一次读到这里，凭什么知道下一句为什么出现？**

一个适用于中文和英文的写作 Skill。用它审阅课程报告、技术说明、学位论文和科研论文，找出读者必须自己补上的那一步，再决定该改写、调整顺序，还是把证据缺口留给作者。

[English guide](README.en.md) · [技能指令](SKILL.md) · [科研审校](references/research.md) · [修改示例](references/examples.md) · [试用题](CHECKS.md)

## 一句话能改好什么

> 加入历史特征后，模型准确率有所提高。随后，我们又做了时间打乱实验。

两句都读得懂，读者却可能想问，为什么要打乱时间？如果方法部分已经解释了实验目的，就可以把理由移到这里。

> 加入历史特征后，模型准确率有所提高。模型可能利用了历史观测值本身，也可能利用了这些观测值出现的顺序。为考察时间顺序的作用，我们保留每个样本的历史观测值，只随机打乱它们在该样本内的排列顺序。

这段虚构示例只解释了为什么做实验。没有结果，就不能接着说模型依赖时间顺序。

## 使用方式

将仓库克隆到本机的 Codex 技能目录，或把下载解压的文件夹命名为 `reader-first-writing`，放在其他技能旁边。确保 `SKILL.md` 直接位于该文件夹下。技能本身不需要安装 Python 包或设置 API 密钥。

```sh
git clone https://github.com/o1-ship-it/reader-first-writing.git ~/.codex/skills/reader-first-writing
```

PowerShell 用户可使用下列命令。如果自定义了 `CODEX_HOME`，请将目标位置改为该目录下的 `skills/reader-first-writing`。

```powershell
git clone https://github.com/o1-ship-it/reader-first-writing.git "$HOME\.codex\skills\reader-first-writing"
```

在能发现该技能的新会话里附上稿件，任选一种方式开始。

**课程报告**

> 用 $reader-first-writing 帮我改这份报告。假设读者学过这门课，但没参加过实验。开头先让人明白为什么要做实验，保留数据和格式。

**论文审阅**

> 用 $reader-first-writing 按同行评审的视角读摘要和结果。只指出最影响理解的三处跳步，说明哪句话需要什么证据，先别改稿。

**英文论文**

> Use $reader-first-writing to revise the discussion for specialist readers. Keep estimates, uncertainty and citations attached to the claims they support. Flag any conclusions that need new evidence.

## 它会怎样改

- **普通报告**　先说明谁遇到了什么问题。读者不知道为什么需要一个技术概念时，先交代它解决的问题。
- **科研论文**　先检查问题、方法和结论是否对应。读者是同行时，保留必要的专业表达，直接补足缺失的推理。
- **两者都适用**　原稿其他位置已有的信息可以前移。可以由前提推出的关系可以写清楚。确实没有的证据应指出来，不能靠润色补造。

只要求解释或审阅时，技能会保留原稿。润色也不能代替文献核查、数据复算或证明验证。可以用[六个试用题](CHECKS.md)检查它在具体模型上的表现。
