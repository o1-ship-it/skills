# Reader-First Writing

[中文](README.md) · [Skill](SKILL.md) · [Research guide](references/research.md) · [Worked edits](references/examples.md) · [Try six review cases](CHECKS.md)

A writing skill for reports, technical explanations, theses and research papers. It reads the draft in its own language, looking for the first place where the reader must supply a missing idea.

> “The interface improved learning by 12%.”

What was measured? If the study recorded task completion rates of 64% and 76%, the observed difference is 12 percentage points in completion. The reader still needs evidence about learning. [See the worked example](references/examples.md).

## Install

Clone the repository into your Codex skills directory or extract the downloaded folder there as `reader-first-writing`. Keep `SKILL.md` at the top of that folder. If you set `CODEX_HOME`, use its `skills` subdirectory.

```sh
git clone https://github.com/o1-ship-it/reader-first-writing.git ~/.codex/skills/reader-first-writing
```

The skill consists of text instructions and examples. It has no package dependencies. Start a session where the skill is available and supply a draft.

## Try it

**A report for a new reader**

> Use $reader-first-writing to revise the opening. The audience understands databases but hasn't seen this incident. Explain why we compared these two logs before describing the query.

**A paper for experts**

> Use $reader-first-writing to review the argument from the abstract to Table 2. Identify the strongest unsupported inference, suggest a repair and leave the manuscript unchanged.

**A revision with constraints**

> Use $reader-first-writing to edit this section in English. Preserve notation, citations and effect sizes. If the missing step needs a new experiment, flag it separately.

## Editorial standard

A detail supplied too late can move earlier. An implication supported by the premises can be made explicit. A missing observation stays missing. The skill distinguishes these cases so a smoother paragraph does not silently become a stronger scientific claim.

Review and revision are separate requests. Editing alone cannot verify datasets, external sources or proofs. The [review cases](CHECKS.md) include expected behavior for missing context, confounding, incompatible counts, clear prose, proxy outcomes and proof gaps.
