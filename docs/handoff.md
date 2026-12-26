# Context Handoff

[English](handoff.en.md) · [Skills](../README.md) · [Design](handoff-design.md) · [History](handoff-history.md) · [MIT](../LICENSE)

**换一个新会话，继续做对下一步。** 保留最新纠正、工作断点和权限期限。给独立评审时，只选入问题、标准和原始证据。

> 旧表给出的最大净重是 6 kg，新表是 7 kg。规则从“不超过 7”改为“严格小于 7”。交接时把旧表标成缓存，要求接手者先读当前版本。按新表和新规则，这一批不通过。

## 两句话接续工作

在原会话里说

> 用 $context-handoff 为新会话生成最小交接包。保留当前目标、我的纠正、权限时限与撤销、核实过的成果和下一步。只给可转交正文。

把正文交给新会话，加上这次的动作和权限。例如

> 用 $context-handoff 接手下面的交接包。先核对工作区当前版本，按我现在的要求继续。只读所列文件，在聊天里给出修改建议。

如果只想恢复，明确写“只恢复状态，不执行下一步”。只有看到上文的会话才能从中提取信息。新会话要粘贴、附上或指明可读的交接包。技能不会自动抓取历史。

## 按接手人选择内容

| 目的 | 可以直接说 |
|---|---|
| 压缩前保存 | 用 $context-handoff 保存当前断点到聊天，标出原话、已执行操作和暂未验证的部分。 |
| 主管换届 | 用 $context-handoff 交给下一任主管。留下职责、决定、依赖和待决项。逐条注明哪些授权只属于前任。 |
| 科研分支 | 用 $context-handoff 只交给 B 分支。保留共同基线、适用约束和 B 要解决的问题，排除 A 的评价及写权限。 |
| 独立审稿 | 用 $context-handoff 准备盲评材料，只含中性问题、判据、必要原始证据和输出要求，别替评审下结论。 |
| 多轮接续 | 用 $context-handoff 核对现有交接包，按最新纠正更新。没有变化的条目原样保留，撤销记录不要丢。 |

独立审稿要另开无共享历史的会话，限制可见材料，必要时使用只含脱敏副本的工作区并核对记忆设置。不要把完整记录、旧版评语或载有答案的路径一起传给评审。已经看过旧意见的会话不能靠一句“请忘掉”恢复盲态。

## 安装

首次安装需要 Git。已有源码可跳过前两行。安装脚本用 Python 3.10+ 标准库。默认使用 `$CODEX_HOME/skills` 或 `~/.codex/skills`。若客户端只扫描官方用户目录，两条命令都加 `--dest "$HOME/.agents/skills"`。同一技能只安装一次。

```powershell
git clone https://github.com/o1-ship-it/skills.git
cd skills
python -X utf8 tools/install.py context-handoff
python -X utf8 tools/install.py context-handoff --check
```

也可手动复制整个 [context-handoff](../skills/context-handoff) 文件夹到用户技能目录。新会话通过 /skills 检查，必要时重启客户端。日常用自然语言即可，关键交接建议显式点名。无需为所有项目添加 AGENTS.md、插件或全局钩子。

更新前备份现有技能到发现范围以外，手动对比本地定制。确认后移出旧目录，安装已审阅的新版。回滚时把新版移出再放回备份。卸载只需移出该技能目录。安装器遇到差异拒绝覆盖，技能本身不联网检查更新。

## 需要多次复用时

普通交接只用聊天。需要逐条追溯时，在受控位置手动维护一份原始记录，只交付筛选后的副本。[示例数据](../examples/journal.json) 和 [记录说明](../skills/context-handoff/references/ledger.md) 展示了更正、撤销和不同接收范围。

```powershell
python -X utf8 skills/context-handoff/scripts/packet.py examples/journal.json check --expect o1
python -X utf8 skills/context-handoff/scripts/packet.py examples/journal.json lead --area west
python -X utf8 skills/context-handoff/scripts/packet.py examples/journal.json blind --area review --ids q1 c1 e1 o1
```

输出先在本地复查。脚本只检查结构、替换关系和筛选逻辑。无法识别伪造的授权、遗漏的撤销、伪装成事实的评价或文本中的身份线索。压缩已丢失且无原始证据的事实无法复原。身份、费用、写操作与外发均按实际授权判定。

## 离线验证

在源码根目录运行 `python -X utf8 -m unittest discover -s tests -v`。检查覆盖权限替换、盲审筛选、长度限制与安装保护。详见[设计依据](handoff-design.md)和 [MIT 许可证](../LICENSE)。
