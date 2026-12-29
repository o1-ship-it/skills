# Research Toolkit

[中文](research.md) · [Skills](../README.md) · [Design](design.md) · [History](research-history.md) · [MIT](../LICENSE)

**If every experiment succeeds, is the contribution worth publishing?** Test the idea before committing resources. Design a fair comparison, write from evidence and decide which review concerns could change the conclusion.

> On the same 100 questions, A answered 70 correctly and B answered 73. Report a 3 percentage point difference. Estimating uncertainty for a paired comparison needs item-level outcomes. Ask for that analysis separately and keep the observed result intact.

| Skill | Example request |
|---|---|
| research-planning | If everything works, what new knowledge would the proposed study contribute to this journal? |
| experiment-design | Design a paired comparison. Check for leakage and specify the analysis unit. |
| academic-paper-writing | Turn these observations into a results section without inventing missing controls. |
| research-review | Assess whether the evidence supports the main claim and what would justify stopping. |

For local writing edits, optionally install [reader-first-writing](../skills/reader-first-writing) separately. Leave routine progress questions, unrelated fixes and casual ideas outside these workflows.

## What can we say from one result?

Imagine ten day-shift batches. Median processing time was ten minutes under the old process and seven under the new one. The target median is at most eight minutes.

- **Explore.** Use existing timestamps to separate waiting from processing. Total duration alone cannot identify the source of the difference.
- **Confirm.** For a claim about new shifts, specify independent units and decision criteria before evaluating fresh data. Keep batches used for selection separate.
- **Write.** “Across the day-shift batches tested, the new process took a median of seven minutes, three minutes less than the old process and within the eight-minute target.” A deadline for every order would need different evidence.
- **Review.** Night shifts extend the descriptive claim. An all-shifts claim needs evidence from those shifts or a narrower scope.

Use `$reader-first-writing` for a local edit and `$academic-paper-writing` for a section. Hide the appendix and check whether the main text still explains the method, evidence and scope. [Version comparison](calibration.md)

## Decide whether to continue

Choose the question that matters. In a new session, point to the current goal, prior evidence or ledger. These examples use synthetic data.

- **Planning.** Ask $research-planning if two simulator speedups justify another when the objective is fewer sorting errors in production. Identify the missing link between speed and errors. A cheaper measurement process may still be useful.
- **Funding.** Ask $experiment-design whether to buy weekend observations when only weekday logs exist. Spending of 30 already includes this month's 8. With a cap of 36 and no other commitments, one batch at 4 takes the total to 34. Two cost 38 cumulatively. Explain what one batch can establish before requesting it. For a new median of existing observations, reuse the logs.
- **Review.** Ask $research-review whether a new city is essential. It may extend a single-city claim. A claim about unseen cities needs independent evidence if retained.

The skills do not maintain a background ledger, authorize payment or execute studies. Name the skill when routing matters. See [verification notes and an optional session preface](research-decisions.md).

For a pilot, try “Use $experiment-design to check whether the logs can answer this question. Give one cheap check and a stopping rule.” One frame per minute cannot exclude a brief event. Check whether the instrument can capture a known event first. Interpret a negative observation within the valid window. For confirmation, specify independent units, criteria and fresh evidence.

## Install on Windows

Start in the parent directory with Python 3.11+ and Codex CLI. The skills themselves have no runtime dependencies.

```powershell
git clone https://github.com/o1-ship-it/skills.git
cd skills
python tools/manage.py install
python tools/manage.py status
python tools/discover.py
```

The manager defaults to the installer-compatible `$CODEX_HOME/skills` or `~/.codex/skills`. For a host using the documented `~/.agents/skills` path, add `--dest "$HOME/.agents/skills"` to each management command. Use one location. For a single unmanaged skill, copy only its directory under skills. Use a fresh session or restart the client if needed.

Implicit selection is model-dependent. On supporting CLIs, run `codex --disable omit_skill_descriptions` to include descriptions for just that session. Explicitly use `$experiment-design` to request the protocol skill. Pair it with `$academic-paper-writing` only when drafting and designing new experiments are both in scope.

For optional guidance in a single session, prepend the [routing hint](../examples/research-session.txt) to the first request, or invoke `tools/start-research.ps1 -Task "Design the next experiment"` from the active research directory. The launcher uses the description flag when supported. Use `-Preview` to inspect its options. Pass sensitive content inside the conversation rather than on the command line.

## Update and recover

Run `python tools/manage.py check` manually to compare local and remote HEADs. For a trusted Git checkout tracking main, fetch tags, inspect upstream changes, fast-forward with `git pull --ff-only`, run `python -X utf8 -m unittest discover -s tests -v`, then run `python tools/manage.py update`. The manager refuses to overwrite untracked or modified skill folders. Use `rollback` for the previous state, or `uninstall` to remove managed skills and keep a recoverable backup next to the skills directory.

The release builder generates an optional plugin containing only the four research skills. Use either direct skills or a plugin. The standalone install requires no marketplace, hooks or global instructions. The package does not grant authority to spend, share, submit a paper or change the research question.

Run `python tools/package_release.py` to build local source and marketplace ZIPs. To try the plugin in an isolated Codex home, extract the marketplace ZIP, run `codex plugin marketplace add .` from its root, then `codex plugin add research-toolkit@research-local`. Verify the four names prefixed with `research-toolkit:`. Remove with `codex plugin remove research-toolkit@research-local` and `codex plugin marketplace remove research-local`. Keep only one active installation.


[Verification](verification.md) · [Maintenance](maintenance.md) · [MIT](../LICENSE)
