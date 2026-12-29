# Research Toolkit

[English](research.en.md) · [Skills](../README.md) · [Design](design.md) · [History](research-history.md) · [MIT](../LICENSE)

**如果所有预期实验都成功，这项贡献值得发表吗？** 在立项时问清楚，做实验时确定怎样推翻假设，写论文时只报告已有证据，审稿时判断哪些问题会改变结论。

> 同一批 100 道题，A 答对 70 道，B 答对 73 道。写作时可以报告提高 3 个百分点。要判断差异的不确定性，还需取回逐题配对结果。把这个缺口交给实验设计技能，论文里仍保留原有证据边界。

| 需要什么 | 技能 | 示例 |
|---|---|---|
| 判断选题是否值得做 | [research-planning](../skills/research-planning/SKILL.md) | 这个研究方向还有创新性吗？即使全成功，贡献足够吗？ |
| 确定可检验方案 | [experiment-design](../skills/experiment-design/SKILL.md) | 帮我设计下一轮实验，只看切分和泄漏风险。 |
| 把证据写成论文 | [academic-paper-writing](../skills/academic-paper-writing/SKILL.md) | 完善论文实验章节，保留负结果。 |
| 评审与决定何时收束 | [research-review](../skills/research-review/SKILL.md) | 按目标期刊标准审稿，只指出会改变结论的问题。 |

## 同一个结果能写到哪一步

假设在白班的十批订单上，两种流程的处理时间中位数分别为 10 分钟和 7 分钟。运营要求中位数不超过 8 分钟。

- **探索**　若想知道差异是否来自排队，先用已有时间戳区分等待和处理。若日志只有总时长，就不能从总数归因。
- **验证**　若要确认对新班次也有效，先确定独立单位、阈值与判定方法。已经用来挑方案的批次只作探索依据。
- **写作**　“在受测白班批次中，新流程的处理时间中位数为 7 分钟，比原流程短 3 分钟，达到 8 分钟以内的要求。” 若要求每一单都达标，中位数无法回答。
- **审稿**　只说白班描述性结果时，夜班复测属于扩展。若主张全天适用，就要核对夜班依据或修正主张。

局部润色可单用 `$reader-first-writing`。改写章节用 `$academic-paper-writing`。交稿前可遮住附录，检查正文是否足以解释核心方法、证据和适用范围。[查看版本对照](calibration.md)

## 决定是否继续投入

以下为合成例子。按当前决定选一项即可。技能只在可访问的证据范围内判断，跨会话接续时请指出最新目标、记录或账目所在位置。

- **主线**　“用 $research-planning 看看，目标是减少真实分拣差错，仿真已经提速两次，还要再加速吗？” 先找提速能改变真实差错的证据。若提速仅降低测量成本，就把它当工具收益。
- **申请**　“用 $experiment-design 判断要不要买周末观测。历史累计 30 元，含本月 8 元，项目限 36 元。一批 4 元，最多两批。” 若旧记录仅有工作日且主张覆盖周末，新增观测有独立价值。假设无其他占用，一批后累计 34 元。两批会达 38 元，不能全批。先说明一批能判什么，精度不足时保留不确定性。若只为改算旧数据中位数，复算即可。
- **审稿**　“用 $research-review 判断还要不要换城市重测。” 只主张原城市时可列为扩展。若主张推广至新城市，又没有独立城市证据，保留原主张就要补证。

**如何用保留的实验设计规则做小试**　可以说“用 $experiment-design 判断已有日志能否回答这个探索问题，只给一次低成本检查和停止条件”。例如相机每分钟只记录一帧，不能靠重算排除数秒内的短时事件。先用已知事件校验测量能否捕捉它。测不到就先修测量。测得到再比较，阴性结果只覆盖有效观测窗口。正式验证时单独确定分析单位、判据和独立材料。

这些判断不会自动记账、付款或运行实验。重要决定可直接点名。也可在科研对话开始时加入[一句可选的分工提示](research-decisions.md)，无需改全局配置。

## Windows 用户级安装

已有源码可跳过前两行。管理工具使用 Python 3.11 及以上的标准库。技能正文是 Markdown，使用时无需 Python。

```powershell
git clone https://github.com/o1-ship-it/skills.git
cd skills
python tools/manage.py install
python tools/manage.py status
python tools/discover.py
```

工具默认写入本机 Codex 安装器使用的 `$CODEX_HOME/skills`，未设置时用 `~/.codex/skills`。若宿主只扫描当前官方文档的用户目录，每条管理命令均加 `--dest "$HOME/.agents/skills"`。同一技能只装一份。只要某一个技能时，可单独复制其整个文件夹到宿主已识别的技能目录，手工副本由自己维护。

新会话可直接用自然语言提问，也可以输入 `$research-planning` 明确指定。使用 `/skills` 或发现脚本检查是否加载。若列表滞后，重启对应客户端。开发时使用 `python tools/discover.py --codex <可执行文件路径>` 核对指定客户端。

自动选择取决于宿主和模型。支持 `omit_skill_descriptions` 的 CLI 可用 `codex --disable omit_skill_descriptions` 仅为本次交互显示描述。这个开关影响该会话全部技能。必须命中时显式点名。需要组合时可说“用 $academic-paper-writing 写结果段，再用 $experiment-design 只设计缺失的消融，已做与拟做分开”。

## 希望提高触发率时

桌面聊天可把[这句提示](../examples/research-session.txt)放在科研会话的第一条任务前。Windows 终端可从实际研究目录调用本仓库的脚本，当前目录仍是你的研究目录。

```powershell
& "路径替换为仓库目录/tools/start-research.ps1" -Task "帮我设计下一轮实验，只评估泄漏风险。"
```

脚本会在当前任务前加同一行提示，支持描述开关的客户端还会为这个会话显示技能描述。可选 `-Codex` 指定 .exe 或 .ps1，`-Preview` 只显示拟使用的选项与提示。使用时遵守现有客户端设置。它会把任务作为命令行参数传递，敏感材料请在会话打开后提供。实测情况见[验收记录](verification.md)。

## 如何维护

```powershell
python tools/manage.py check
git fetch --tags origin
git diff HEAD origin/main -- skills VERSION tools
git pull --ff-only
python -X utf8 -m unittest discover -s tests -v
python tools/manage.py update
```

上例适用已有可信 origin、跟踪 main 的工作副本。check 仅显示本地 HEAD 和 origin 默认分支 HEAD，差异需要审阅。固定版本建议审阅后检出相应标签。仅在手动请求时联系上游。临时回到上一次状态用 `python tools/manage.py rollback`，卸载用 `python tools/manage.py uninstall`，再次 rollback 可恢复最近卸载。

同名未受管目录、本地定制、缺件或链接会阻止覆盖。安装状态和备份保存在技能目录旁边的隐藏目录，例如 `.skills-research-state/toolkit`。备份会保留，避免把它们提交到仓库。更多恢复细节见[维护说明](maintenance.md)。

## 可选配合

[reader-first-writing](../skills/reader-first-writing) 独立安装，负责读者视角与局部语言修订。一般段落润色无需整套论文流程。证明核验、数学排版和数学英文润色只在对应需求下使用各自专用技能。Office 文件制作由目标格式的工具负责。详细内容按需读取，研究结论、署名、许可和支出仍由项目本身决定。


[Verification](verification.md) · [Maintenance](maintenance.md) · [MIT](../LICENSE)
