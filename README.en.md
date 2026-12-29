# Skills

[![Checks](https://github.com/o1-ship-it/skills/actions/workflows/check.yml/badge.svg)](https://github.com/o1-ship-it/skills/actions/workflows/check.yml) [![Release](https://img.shields.io/github/v/release/o1-ship-it/skills?color=2563eb)](https://github.com/o1-ship-it/skills/releases/latest) [![License](https://img.shields.io/badge/license-MIT-16825d)](LICENSE)

[中文](README.md) · [Installation](#installation) · [Maintenance](CONTRIBUTING.md)

**Choose the smallest skill that helps with the current task.** Each folder works independently. No background services or extra API keys. Some instructions are in Chinese. You can request output in either language.

| When you need to… | Choose | Try asking |
|---|---|---|
| Practice a step without help | [adaptive-tutor](skills/adaptive-tutor) | Change one condition and let me try first. Track which steps still need a hint. |
| Brief another agent in your own voice | [prompt-refiner](skills/prompt-refiner) | Make this ready to send. If it already works, keep my words. |
| Repair a missing link in a paragraph | [reader-first-writing](skills/reader-first-writing) | Where does a first-time reader lose the thread? Fix just that transition. |
| Decide whether a project is worth doing | [research-planning](skills/research-planning) | If every result holds, what do we learn beyond the closest study? |
| Design a fair comparison | [experiment-design](skills/experiment-design) | We tested each query five times. What is the independent unit? |
| Turn results into defensible prose | [academic-paper-writing](skills/academic-paper-writing) | Draft the results section. Separate measurements from explanations. |
| Decide which revisions matter | [research-review](skills/research-review) | Which objections could overturn the claim? What can wait? |
| Resume in a fresh chat | [context-handoff](skills/context-handoff) | Preserve revoked permissions, corrections and the last verified step. |

## Keep the user’s intent

> Use $prompt-refiner. I need a message for the project agent. It knows about the index fix already. The offline second page still repeats. Just find out why, no changes yet.

A short draft might read

> Find out why page two repeats in offline mode. Please leave the code unchanged for now.

Clear requests can pass through unchanged. Drafting a message does not authorize its execution. [Examples and evaluation](docs/prompt-refiner.md)

## What does the evidence support?

[v0.7.0](CHANGELOG.md) · Try “Use $academic-paper-writing to illustrate where two methods diverge on the same input. Check the rendered figure and caption without the paper.” [Scientific figures and blind review](docs/figures.md) · [Research examples](docs/research.en.md)

Use `$research-planning` to check whether a milestone advances the original question, `$experiment-design` to compare prior runs and spending, or `$research-review` to decide which new evidence a claim requires. [See a worked budget decision](docs/research.en.md).

## Combine only what you need

> Use $academic-paper-writing to report that A got 70 and B got 73 of the same 100 questions right. Use $experiment-design to identify the missing paired data. Keep proposed work separate.

You can report a 3 percentage point difference. The totals alone cannot tell you how many individual answers changed from right to wrong or vice versa.

> Use $context-handoff to prepare a neutral review packet with the question, current criteria, primary evidence and response limits.

Pass the reviewed packet to a clean chat and ask for `$research-review`. Keep old verdicts out of shared files and memory.

## Resume a lesson

> Use $adaptive-tutor for probability practice. I liked the tree diagram but needed a cue on the second draw. Give me a variation before explaining. Track my progress privately on this device.

Start in chat or reuse a Markdown profile. Learning records stay separate from the skill. [Usage, controls and rationale](docs/adaptive-tutor.en.md) · [Simulated checks](docs/tutor-checks.md)

## Installation

Inspect `/skills` first. Install each name once. Ask Codex to install one folder with its built-in installer.

> Use $skill-installer to install https://github.com/o1-ship-it/skills/tree/main/skills/context-handoff.

With a version of [GitHub CLI](https://cli.github.com/manual/gh_skill_install) supporting skills, choose one command.

```sh
gh skill install o1-ship-it/skills context-handoff --agent codex --scope user
gh skill install o1-ship-it/skills --all --agent codex --scope user
```

Or download the skills ZIP from [Releases](https://github.com/o1-ship-it/skills/releases/latest). Copy the desired directories to `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Some installers use `$CODEX_HOME/skills` or `~/.codex/skills`. Use one recognized location. Open a fresh session and verify via `/skills`. Explicitly name a skill when selection matters.

## Update

For gh-managed installs use `gh skill update --dry-run` then `gh skill update context-handoff`. For manual installs, preserve edits outside discovery directories, review changes and replace the desired folder. Move the folder out to uninstall or restore a backup to roll back. Existing installs keep working. Use this repository for future updates. For previous research-manager installs, run `python tools/manage.py status` here and review before updating. Add `--reader` for its separate writing group. For a single unmanaged skill, run `python tools/install.py prompt-refiner`. Existing edits are protected.

## Independent judgment

> Use $prompt-refiner to ask a reviewer if A is inherently faster. I lean toward A. It finished in eight minutes on two machines. B took ten minutes on one. No decision yet.

The reviewer can flag unequal resources, support a preference when warranted or explain why the evidence is inconclusive. Fixed constraints stay fixed. See the [worked examples](docs/independent-judgment.md).

## One repository, eight independent skills

[Research](docs/research.en.md) · [Handoff](docs/handoff.en.md) · [Writing](skills/reader-first-writing/README.en.md) · [Migration and history](docs/migration.md) · [MIT](LICENSE)

The only maintained source for each skill is its folder under skills/. All installers and release archives use those folders.
