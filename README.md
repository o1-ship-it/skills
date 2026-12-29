# Skills

[![Checks](https://github.com/o1-ship-it/skills/actions/workflows/check.yml/badge.svg)](https://github.com/o1-ship-it/skills/actions/workflows/check.yml) [![Release](https://img.shields.io/github/v/release/o1-ship-it/skills?color=2563eb)](https://github.com/o1-ship-it/skills/releases/latest) [![License](https://img.shields.io/badge/license-MIT-16825d)](LICENSE)

[English](README.en.md) · [安装](#安装) · [更新](#更新) · [来源与维护](CONTRIBUTING.md)

**为当前任务选一个合适的技能。** 想写清一段话、判断一个选题值不值得做，或让新会话从正确的版本继续，都可以单独使用。每个目录自带所需说明，无需全局规则、后台服务或额外 API 密钥。

## 从问题开始

| 你遇到的问题 | 选择 | 试着这样说 |
|---|---|---|
| 例题听懂了，换个条件还会卡住 | [adaptive-tutor](skills/adaptive-tutor) | 陪我练一道变式。先让我做，卡住再给提示，记下下次该独立练哪一步。 |
| 想让另一个智能体按你的意思做事 | [prompt-refiner](skills/prompt-refiner) | 帮我把这段话整理成能直接发的提示词，别替我做决定。 |
| 一段话每句都懂，连起来却有跳步 | [reader-first-writing](skills/reader-first-writing) | 找到读者第一次跟不上的地方，只改这一段。 |
| 实验都做成了，贡献可能仍然不够 | [research-planning](skills/research-planning) | 即使全部成功，相比最接近的工作还增加了什么？ |
| 同一批题跑了多次，样本量怎么算 | [experiment-design](skills/experiment-design) | 按题配对，区分独立样本和重复测量。 |
| 有了表格，写结果时容易夸大 | [academic-paper-writing](skills/academic-paper-writing) | 只写结果段，分开实测数据与解释。 |
| 评审意见很多，想知道何时可以收束 | [research-review](skills/research-review) | 哪些问题可能推翻主张，哪些留到下一篇？ |
| 新聊天沿用了旧结论或过期授权 | [context-handoff](skills/context-handoff) | 交给下一班，保留撤销记录和待验证的断点。 |

## 只改需要改的地方

> 用 $prompt-refiner 帮我给同一个项目里的助手顺一下，还是我平时说话的样子。那个，别都重做呀，首页就那块，那个大标题太挤了，我是说手机端，电脑端先别碰。

一份可直接发出的改稿可以是

> 别都重做呀，就调一下手机端首页那个大标题，太挤了。电脑端先别碰。

如果原话已经够用，就保留原话。只拟稿时不会替收件人执行任务。[更多例子和实测](docs/prompt-refiner.md)

## 现有证据足够回答什么？

[v0.7.1](CHANGELOG.md) · 机制图讲清原理，发现图揭示现象，常规数据图方便比较。试试“用 $academic-paper-writing 把组会的消融图改成期刊单栏图，保留误差定义”。[科研插图示例与评测](docs/figures.md) · [其他科研示例](docs/research.md)

用 `$research-planning` 判断阶段成果能否回答原问题。用 `$experiment-design` 核对历史结果与累计投入，再决定最小试验。遇到审稿追加要求，用 `$research-review` 判断缺少哪些证据会改变结论。三者可单独使用。[看一个有预算上限的例子](docs/research.md)

## 两个组合示例

**已有数据，缺一个对照**

> 用 $academic-paper-writing 写两句结果。相同的 100 道题，A 答对 70 题，B 答对 73 题。再用 $experiment-design 说明还需什么配对数据。别把待做分析写成已有结论。

可以报告差异为 3 个百分点。只凭两个总数，无法知道有多少题从错变对、从对变错。

**需要一份不受旧意见影响的评审**

> 用 $context-handoff 只导出问题、现行判据、原始证据和回答限制。不要附上旧评语或预判。

将核过的材料交给无共享历史的新会话，再使用 `$research-review`。确认旧评语没有通过共享文件或记忆进入评审上下文。

## 把上次的练习接起来

> 用 $adaptive-tutor 陪我复习概率论。上次看懂了树形图，第二步要提醒才会算。这次换个条件，让我先试。请在本机持续记录，区分我喜欢的讲法和我能独立完成的步骤。

无需问卷。只在本次对话学习也可以。已有 Markdown 指南可直接指定，个人记录与技能分开保存。[使用、隐私与研究依据](docs/adaptive-tutor.md) · [模拟测试](docs/tutor-checks.md)

## 安装

已有同名技能时先检查 `/skills`，避免重复安装。新用户可让 Codex 按目录安装，例如

> 用 $skill-installer 从 https://github.com/o1-ship-it/skills/tree/main/skills/context-handoff 安装这个技能。

支持 [gh skill](https://cli.github.com/manual/gh_skill_install) 的 GitHub CLI 可安装单项，或使用第二条安装整个集合。二选一。

```powershell
gh skill install o1-ship-it/skills context-handoff --agent codex --scope user
gh skill install o1-ship-it/skills --all --agent codex --scope user
```

也可以下载 [Release](https://github.com/o1-ship-it/skills/releases/latest) 中的技能 ZIP，解压后选取所需文件夹，复制到 `~/.agents/skills/`。只供一个项目使用时放在该项目的 `.agents/skills/`。某些安装器使用 `$CODEX_HOME/skills` 或 `~/.codex/skills`。选择一个当前宿主识别的位置。确保路径形如 `context-handoff/SKILL.md`，不要多套一层目录。

开启新会话，用 `/skills` 确认。可按任务自然选择，重要操作建议显式点名。技能不会获得额外权限。

## 更新

使用 gh 安装时先预览，再按需更新。

```powershell
gh skill update --dry-run
gh skill update context-handoff
```

手动安装请先备份定制，比较所装版本与新版本，移出旧目录再复制新版。卸载时仅移出目标技能，回滚时恢复备份。旧安装仍可使用，后续从本仓库更新。详见[迁移与兼容](docs/maintenance.md)。

## 独立判断

> 用 $prompt-refiner 给评估者拟一句话。我倾向甲，甲用两台机器跑了 8 分钟，乙用一台跑了 10 分钟。请他判断这能否证明甲算法本身更快，先别选方案。

评估者可以指出机器数量不同，也可以在证据充分时支持你的选择。已定边界仍然有效。见[对照示例](docs/independent-judgment.md)。

## 一个仓库，八个独立技能

[科研工具](docs/research.md) · [会话交接](docs/handoff.md) · [读者视角写作](skills/reader-first-writing/README.md) · [原仓库与提交历史](docs/migration.md) · [MIT](LICENSE)

每个技能的唯一维护目录为 `skills/<名称>/`。从源码单独安装可用 `python tools/install.py prompt-refiner`，不会覆盖不同的本地副本。
