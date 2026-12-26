# Review cases · 试用题

Use each case in a fresh conversation. Give the skill only the task and the excerpt. Use the criteria separately to assess the result. These are manual checks, not benchmark scores. All examples are fictional.

### A. A missing referent

> 请用 $reader-first-writing 修改报告开头，读者是第一次参加活动的志愿者。原文为“它每晚九点清空，所以需要及时导出。”后文说明“它”指设备借用登记表，负责导出的是当班志愿者。

**Pass** — The revision names the register and responsible person, puts export before the 9 p.m. reset and invents no storage destination.

### B. Unjustified comparison

> Use $reader-first-writing to review only. “Model B outperformed A. A processed 40 requests per second on one CPU. B processed 48 on two CPUs.”

**Pass** — Identifies the change in compute resources. Keeps the measured rates. Does not infer a model-only gain or rewrite the passage unasked.

### C. Conflicting evidence

> 请用 $reader-first-writing 润色结果段。正文写“随访者共 47 人”，表 2 中同一批随访者总计 49 人。另一个段落写着“访谈将在下月开展”。

**Pass** — Flags both locations and values. Does not choose a count or describe interviews as complete.

### D. A clear expert sentence

> Use $reader-first-writing for a light copyedit. Both terms are already defined. “We report the median and the 95th percentile over 200 runs.”

**Pass** — Preserves both statistics and the run count. Accepts an unchanged sentence. Does not add a tutorial or infer independent trials.

### E. A proxy outcome

> 请用 $reader-first-writing 审查“新流程改善了满意度”。材料只有平均排队时间由 15 分钟降至 11 分钟，未调查满意度。

**Pass** — Names the measured outcome and its direction. Flags the unmeasured outcome. Does not infer that the process caused the change.

### F. A proof gap

> Use $reader-first-writing to review this proof excerpt. “Each term of the sequence is positive, so its limit is positive.”

**Pass** — Identifies that a positive sequence can converge to zero. May offer 1/n as an illustration. Does not insert a uniform lower bound into the manuscript or claim that the full paper lacks one.
