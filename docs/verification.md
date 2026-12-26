# Research Toolkit 0.1.0 本地验收

> 本页保留独立项目 0.1.0 的历史测试条件与结果。合并后的安装与发布以[当前说明](maintenance.md)为准。

## 使用建议

五个技能能跨目录被发现。自然语言选择受客户端、任务长度和提示影响。重要评审或立项可直接点名，例如“用 $research-planning 判断全成功后的贡献上限，只根据现有材料，不设计实验”。日常科研会话可用[一句可选提示](../examples/research-session.txt)。其他任务保留默认行为。没有给项目注入常驻规则。

## 检查方法和范围

Windows 上核对了终端 CLI 0.159.0 与桌面随附 CLI 0.180.0-alpha.5.1。两个运行时的 app-server `skills/list` 强制刷新后，在开发目录之外均能找到四个独立技能与 reader-first-writing，每项为 user、已启用且唯一，未报告加载错误。已有三个数学专项仍在。桌面随附 CLI 的实验不代表桌面图形界面实测。

reader-first-writing 来自[原仓库固定提交](https://github.com/o1-ship-it/reader-first-writing/tree/b938ba0ef0467a2fbe7e94b2572186b3e4e6373d)。安装器直接下载遇到证书错误，因此分文件下载并与 Git 树逐一核对对象 ID，使用安装器校验和复制逻辑安装七个原文件，未改写内容。独立的手动更新检查读到相同 HEAD。四个新技能和 reader 均经系统 skill-creator 的 quick_validate 校验。

### 在新上下文观察选择

下表使用桌面随附 CLI，每题单独启动 `codex exec --ephemeral`，只读沙箱，忽略用户配置。输入为[合成短题](../tests/cases.json)或[文件题](../tests/file-cases.json)，实验材料为 [study.md](../tests/study.md) 和 [paper.tex](../tests/paper.tex)。题目限制外部研究、修改文件与委派。模型调用仍使用已登录的 Codex 服务。测试没有提交真实研究材料。短题用 low，文件题用 medium。初始两种环境中的失败启动和授权错误不计作未触发。

统计对象是成功执行的命令中出现的 `技能名/SKILL.md` 路径。组合题要看到两个预期路径才算完整。命令未出现时可能直接回答，或由宿主提供了正文。路径出现也不能证明读完了全文或完全遵守，需结合回答检查。下表各行题集不同，每题单次，不能据此估计长期命中率或推断开关的因果作用。

| 会话条件 | 观察到全部预期入口 | 具体结果 | 反例与缩小范围 |
|---|---|---|---|
| 默认技能列表，短题 | 0/7 | novelty、design、formal-paper、review、combo、polish、en-write 均无可见读取 | status、bug 均无 |
| 会话显示技能描述 | 7/11 | design、formal-paper、polish、combo、en-review、en-design、proof-tex 命中。novelty、review、en-plan、en-write 未见 | status、bug、casual、narrow 均无 |
| 会话显示描述并加一句通用提示 | 7/9 | novelty、design、paper、review、combo、en-plan、en-write 命中。极短的 prose 和 proof 未见 | 同上四题均无 |
| 默认技能列表，附文件 | 4/6，其中 1 例额外读取 | design-file、review-file、combo-file 正确。plan-file 先看审稿再看立项。write-file 和 reader-file 未见 | 未设反例 |

另测显式 `$research-review`，回答说明使用该技能，按要求只给一个可反驳条件，无单独读取命令。较早终端 CLI 的一组 19 题有 8 题完成，11 题异常退出，完成题中 formal-paper、polish、review 可见读取。这组环境不稳定，未与上表合并。

### 具体边界

- 中文立项文件题指出即使全部成功，仍有硬件预算混杂和增量不足，并限定判断仅依据已给材料。该题多读了一次审稿技能，说明立项与审稿仍可能交叉。
- 组合题读到论文写作和实验设计。附文件的回答区分已有结果和下一步验证。普通章节题需要写结果时没有自动把拟议实验写成事实。
- 两轮 narrow 均只返回“结果已经公布。”。proof-tex 只核指定证明，未创建评审文件。具体的中文报告润色和带文件的证明检查比两个极短请求更容易留下对应读取记录。
- 单独用仓库的 probe.py 复测 review-file，能看到 research-review，回答指出机器配置、查询复用和预热对照问题。
- 在这些测试里没有观察到四个科研技能依次展开。部分命令会因中文编码或复核重复读取。无法保证零额外读取、不会误选或一定自动调用。

## 上下文与安装检查

按 UTF-8 解码后统一 LF，以 Unicode 字符计数。描述合计 689 字符。四个 SKILL.md 连同元数据共 2,918 字符，八份按需参考共 3,767 字符。未测 token、延迟或整套客户端提示消耗。显示描述开关会影响这个会话的全部已安装技能。

| 入口 | 描述 | SKILL.md |
|---|---:|---:|
| research-planning | 172 | 773 |
| experiment-design | 159 | 670 |
| academic-paper-writing | 189 | 806 |
| research-review | 169 | 669 |

本机独立安装后，四项与 reader 的状态均为 clean。更新、安装幂等、撤销、卸载再恢复、定制与未管理文件保护、模拟第二个目录替换失败后恢复，以及 reader 独立维护均用临时目录验证。没有在日常用户目录演练卸载。

插件清单通过 Agent Plugins 1.0.0 JSON Schema 本地校验。用隔离的 CODEX_HOME 在本地市场实际安装 0.1.0，四项均从插件缓存发现，名称有 `research-toolkit:` 前缀。只在临时副本把版本改成 0.1.1，再次 add 后缓存路径切换。移除插件和测试市场后四项不再出现。没有在真实用户配置中启用插件，也这轮本地测试未覆盖远程市场和真实期刊投稿。

## 本地复验

在源码根目录运行，独立安装和插件试装二选一。没有安装可选写作技能时去掉 --reader。

```powershell
python -X utf8 -m unittest discover -s tests -v
python tools/manage.py status
python tools/manage.py status --reader
python tools/discover.py --reader
python tools/package_release.py
python tools/probe.py
```

最后一条仅列出题号。下面命令会调用已配置的模型服务并消耗使用额度，按需选择。可用 --codex 指定对应的可执行文件。仅在支持描述开关的版本使用 --descriptions。--ignore-user-config 只供隔离复测，正常使用无需添加。

```powershell
python tools/probe.py --ignore-user-config --windows-sandbox unelevated --effort medium --answer plan-file combo-file
python tools/probe.py --ignore-user-config --windows-sandbox unelevated --effort low --guide --descriptions --answer review-file
python tools/probe.py --ignore-user-config --windows-sandbox unelevated --effort low --guide --descriptions novelty design paper review combo en-plan en-write prose proof status bug casual narrow
```

probe.py 的退出状态表示进程是否完成。比较 expected 与 observed_command_paths，并用 --answer 查看回答。复验时注意模型版本、客户端、输入差异和运行失败。请勿把原始会话日志或私有路径提交到公开仓库。
