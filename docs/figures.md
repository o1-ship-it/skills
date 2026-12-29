# 科研插图 · Scientific figures

[技能入口](../skills/academic-paper-writing/SKILL.md) · [按需指南](../skills/academic-paper-writing/references/figures.md) · [Research Toolkit](research.en.md)

写整稿时，先检查最重要的贡献能否从一幅图读懂。若已有统计图把发现讲清，就保留它。若读者只能看到结果数字，可以追踪一个输入在哪一步改变了输出。只要文字时仍只交付文字。

> 用 $academic-paper-writing 审查现有图。遮住正文，指出读者能看出什么、哪项关键推理还要猜。只改影响理解的部分，交付可编辑源图、渲染预览和图注。

> Use $academic-paper-writing to illustrate a mechanism. Hold the input and viewpoint constant. Show the decisive change and identify which parts are observed, derived or hypothetical. Inspect the exported image at its intended size.

## 边界和反例 · A counterexample

![Three collinear points with a gap increasing from r to 1.1r](figures/threshold.svg)

距离不超过 r 时连边。上图两个端点相距 2r，仍有两条边相连。中间点右移 0.1r，左边断开。虚线标记原位置。这个构造区分了连通与两两相邻，也显示了长度界取等的情形。

Connect two points when their distance is at most r. The upper path attains the bound for two edges. Shifting the middle point by 0.1r breaks the left edge. These are mathematical constructions.

## 分组与总体 · A reversal

![Unequal task mixes and aligned accuracy differences show a reversal](figures/reversal.svg)

合成数据。A 在两个难度组内各领先 10 个百分点，汇总却落后 14 个百分点。上图分别标明两组的构成，下图把分母、正确率和差值逐行对齐。不能由此证明系统选择的因果效应。

Constructed counts. A leads by ten percentage points within each difficulty level but trails by fourteen overall. The task mix changes the weights. These observations do not identify a causal effect.

## 如何选择工具 · Tool choice

可直接按定义绘制的关系、数据和几何图形适合可编辑矢量或代码。物体、剖面或场景可用获准的原图或生成式草图辅助。需要生图时，先交代视角、不变量、变化动作与留白，再按证据校准标注。不可用生成内容替代真实观测。使用前核对材料权限、费用和目标刊会规则。

Use data or geometry directly where precision matters. A generative tool can explore a scene or viewpoint when authorized. Keep critical annotations and connections independently verifiable. No image service, additional skill, palette, panel count or drawing package is required.

## 验证 · Evaluation

[合成题与逐票记录 · Tasks and votes](../tests/figures.json)

每题的两个符号表示两次独立评判。+ 选候选版，- 选 v0.6.1，= 平。两次展示顺序相反。每组只画一次，不能把两票当成两份独立生成的图片。

| Dimension | Candidate | Tie | v0.6.1 |
| --- | ---: | ---: | ---: |
| 理解 Comprehension | 8 | 0 | 4 |
| 准确 Accuracy | 0 | 12 | 0 |
| 视觉 Visual | 6 | 0 | 6 |
| 综合 Overall | 8 | 0 | 4 |

前四题使用初版插图指南。后两题增加生图与矢量分工建议，仍统一交付 SVG。图像用同一渲染器输出，各有一次看图校样机会。独立会话先看 890 像素宽的图和图注复述，再收到题面查错。配对评委也看到了实际渲染图。评判时没有版本标签。入口与相关资料显式提供。同一模型的有限案例，无法推出真实读者收益、自然触发率或生图模型的优劣。

旧版在支撑轮题上两票都赢。俯视图和侧视图互补，比只给侧视图更能说明行程。发布稿因此增加视角不足时补充定位参照的建议，后续修改不计入上述成绩。另测四个显式调用请求，整稿规划和机理图方案读取插图指南，改错与只写一句结论跳过指南。

Six synthetic prompts produced twelve original SVGs. Both versions received the same brief, renderer and one visual proofing pass. Individual readers and two order-reversed judges per case saw actual images and captions before receiving the source facts. Signs in the vote file mean candidate (+), baseline (-) and tie (=). All sessions used the same model family. Each version produced one figure per task. Human comprehension remains untested.

The first four cases preceded the optional image-generation guidance. Two spatial cases followed it. The baseline won both comparisons on the support-wheel case because its plan view complemented the side view. The release adds guidance on locating details in context. Revisions after judging are excluded. No raster image generator or third-party API was benchmarked.

## 参考 · Design references

- [Feature Pyramid Networks, Fig. 1](https://arxiv.org/pdf/1612.03144#page=1) and [U-Net, Fig. 1](https://arxiv.org/pdf/1505.04597#page=2) show how consistent geometry helps compare paths and scales.
- [Deep Double Descent, Fig. 1](https://arxiv.org/pdf/1912.02292#page=1) and [Ten Simple Rules for Better Figures](https://doi.org/10.1371/journal.pcbi.1003833) informed the emphasis on revealing the phenomenon and reviewing the delivered figure.
- [Scientific Visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md), [Scientific Figure Design](https://github.com/qhy991/Scientific-Figure-Design/blob/main/SKILL.md) and [PaperBanana](https://github.com/dwzhu-pku/PaperBanana/blob/main/skill/SKILL.md) informed the evidence, layout and revision checks. The [community critic implementation](https://github.com/llmsresearch/paperbanana/blob/main/paperbanana/agents/critic.py) illustrates checking a rendered image against its source.
- [OpenAI imagegen](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md), [paper-figure-archi](https://github.com/moonlarry/codex-paper-skills/blob/main/paper_skills/paper-figure-archi/SKILL.md) and [codex-paper-figure-skill](https://github.com/pengqianhan/codex-paper-figure-skill) informed the distinction between generated references and editable technical artwork.

These links document design influences. Both SVGs are original synthetic examples. No third-party figure, prompt template, code or backend is bundled.
