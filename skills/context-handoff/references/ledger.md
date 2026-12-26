# 多轮交接和选择性导出

普通交接直接用短文。只有用户要求保存或跨轮核对时才建立本地 UTF-8 JSON 记录，放在授权的非共享位置，原件与接手包分开。不要自动把记录加入 Git。保留上一份，在副本末尾增补，核对新旧差异再用。脚本只读显式指定文件，结果打印到标准输出。

```json
{"v":1,"records":[
 {"id":"u1","area":"north","kind":"goal","src":"U1","text":"按日核对入库数量"},
 {"id":"u2","area":"north","kind":"permission","src":"U2","text":"当班员可更新本地表","right":"clerk.edit","state":"temporary","until":"本班结束"},
 {"id":"u4","area":"north","kind":"permission","src":"U4","text":"用户取消当班员改表许可","right":"clerk.edit","state":"revoked","replaces":"u2"},
 {"id":"t5","area":"north","kind":"result","src":"核对表 v3","text":"已核周一，余周二"},
 {"id":"u6","area":"north","kind":"next","src":"U6","text":"只复核周二，输出差额后停"}
]}
```

在技能目录使用 Python 3.10+，无需额外依赖。由当前用户或可信账本核对最后一条 ID，已知时加 --expect 防止误用旧副本。

```text
python -X utf8 scripts/packet.py journal.json check --expect u6
python -X utf8 scripts/packet.py journal.json resume --area north --max-chars 1500
```

每条只放一个意思。id 全局唯一，area 标明接收范围。二者及 right 使用字母、数字、点、下划线或短横线，首位字母或数字。src 记录真实出处，text 保留必要精度，字段为非空单行字符串。replaces 指向同类同范围尚有效的旧 ID。只撤换受影响一条，部分更正须保留未变部分。更新 goal 时另用 correction 说明取消了什么。类别还可用 limit、pending、question、criterion、evidence、output。opinion 和 private 默认不导出，敏感信息仍应在入账前删除。

权限写明主体、对象、动作，固定同一 right。state 可取 standing、temporary（附 until）、expired、spent、revoked、unknown。跨轮前人工核对到期、消耗、主体变化，追加替代记录。失效后重新记为有效还要给 renewal 字段，写明新授权出处。脚本不解释日期、验证身份、检测伪造或授予权限。新账本可能缺撤销记录，不能凭包执行有风险动作。

resume、lead、branch 只输出指定 area 的当前记录。交出者须先把适用的共用限制及核实后的基线明确列入该范围，不能默认跨分支复制权限。换届只交岗位所需材料。目录、来源、ID 也可能泄密。

独立评审必须单独选条目。例如 `python -X utf8 scripts/packet.py journal.json blind --area review --ids q1 c1 e1 o1`。仅允许 question、criterion、evidence、output，前三者必须齐全。仅输出类别和文本。交付前逐条核查文本、反例、图注、文件元信息和来源线索，确认无偏向、无身份且无必要材料缺失。只给评审导出包，不提供账本目录、旧包、评语或可回查入口。共享工作区不能保证隔离。

--max-chars 超出时整体拒绝，绝不截断。需压缩时优先删过程叙述，保留限制、纠正、撤销、证据和断点。导出包不能当原始账本重新导入。
