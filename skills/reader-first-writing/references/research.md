# Research editing

A specialist reader should be able to reconstruct the argument without guessing which premises the authors used. Select the checks that fit the work. Keep the venue's structure.

## Read the claim in both directions

Start with the strongest sentence in the abstract or conclusion. Locate the result, comparison, definition or argument that supports it. Then read forward from the evidence. Would an independent reader reach a claim of the same scope?

For example, “reduced latency” could refer to a lower median on one dataset, the tail across deployments or the experience of every user. Keep the measured statistic and setting next to the claim. If they are unavailable, identify what is missing.

## Choose checks by contribution

| Work | Reader question | Editorial test |
| --- | --- | --- |
| Empirical study | What does this comparison identify? | Track the unit of analysis, sample selection, baseline, outcome, uncertainty and exclusions. Distinguish repeated observations from independent units. |
| Systems or methods paper | Where does the gain come from? | Separate the full pipeline from a component. Check hardware, workload, warm-up, tuning and resource budgets where relevant. A performance difference alone does not isolate a mechanism. |
| Theory or proof | Where is this implication justified? | Put definitions and hypotheses before use. Preserve quantifier order, domains, constants and exceptional cases. Name the applicable lemma and check its assumptions against the text. Flag an unproved step instead of silently inserting an assumption. |
| Qualitative study | Whose account supports this reading? | Distinguish participant quotations, coding decisions and author interpretations. Preserve contrary cases and the limits of the sampling frame. |
| Review or synthesis | What can be compared across sources? | Keep citations attached to specific claims. Identify incompatible definitions or study designs. Preserve disagreement where sources diverge. |
| Proposal | Which steps have actually happened? | Distinguish prior work, preliminary evidence, planned tests and expected outcomes. Use future or conditional language for unperformed work. |

## Repair common handoffs

- **Introduction to contribution.** State what existing evidence leaves unresolved and why the contribution addresses that particular gap. Avoid priority claims such as “the first” unless substantiated.
- **Question to method.** Explain what the intervention, counterexample or control would distinguish. Do not infer that an analysis was preplanned or that a control was performed.
- **Methods to results.** Follow the same outcome and comparison. Check table and figure captions, axes, denominators, uncertainty measures and sample counts. If prose and table disagree, report the conflict without choosing a winner.
- **Results to discussion.** Separate measured patterns from mechanisms. A correlation alone cannot establish a causal effect. An inconclusive test does not establish equivalence. An example illustrates a theorem only within its assumptions.
- **Discussion to abstract.** Check whether a condition disappeared on the way to the headline. Preserve scope in the abstract even if it appears again in the paper.

## When an edit would change the science

A wording edit can expose an unsupported scientific claim. Explain why it is unsupported by the supplied material and offer a narrower alternative. Do not silently change the hypothesis, resolve conflicting data, introduce a new method or turn a conjecture into a result. If the author requests a faithful copyedit, keep substantive concerns in a separate note.

If only an excerpt is available, say “the excerpt does not specify the baseline” rather than declaring that the study omitted one. An editorial pass alone cannot certify a proof, validate raw data or establish that a cited source supports a claim.
