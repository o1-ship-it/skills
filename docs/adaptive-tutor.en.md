# Adaptive Tutor · What can the learner do without a cue?

[中文](adaptive-tutor.md) · [Skill](../skills/adaptive-tutor/SKILL.md) · [Checks and limitations](tutor-checks.md)

Install from the [collection](../README.en.md) or run `python tools/install.py adaptive-tutor` in a source checkout. Open a fresh conversation and name the skill. No questionnaire, database or extra API key is required.

> Use $adaptive-tutor to help me practise English. Play a museum visitor. Ask one question and wait for my response. Don't keep notes today.

> Use $adaptive-tutor for probability. I like diagrams. Last time someone had to remind me to change the denominator. Track my progress on this device. Let me try a variation before showing the tree.

> Use $adaptive-tutor to resume physics. Check the last pending exercise. I have ten minutes. Give the whole solution if I ask.

Repeated questions can be attempts to find a counterexample. Test the specific distinction before inferring a gap. A pleasant explanation is useful feedback. If a learner still needs the setup supplied, try presenting the diagram after the first attempt next time.

## Private records

Adaptation works in chat without saving. Ask the teaching agent to maintain private notes across lessons. It creates files only as needed under `~/.adaptive-tutor/` or a private directory you choose. Separate learners on shared devices. Keep records outside the installation and public repositories.

- `profile.md` keeps confirmed preferences or a permitted pointer to your existing Markdown guide. Say whether the original can be edited. No conversion needed.
- `courses/<course>/state.md` keeps this course's goal, demonstrated skills and next check. An unfinished problem needs enough information for another session to resume.
- `courses/<course>/evidence.md` captures short episodes with teaching moves, initial performance, support, changed conditions, timing when known, feedback and the next adjustment.

Try “Use the same preferences for history, start a separate course”, “Show what supports that judgment”, “Update my preference”, “Stop saving” or “Export or delete just this course”. When write access fails, the tutor can offer a pending update. Carry records and any referenced guide to another machine yourself. Local files are not a promise of offline inference. Removing notes does not delete chat history.

## Interpreting results

Check comparable fresh tasks before review when useful. Distinguish a learner's own report from work observed in chat. A recall check is different from a new application. A better answer can reflect difficulty or practice. The skill neither proctors tests nor estimates causal effects. No background scheduling.

## Design sources

Original instructions under the repository license. No third-party code, learner histories or weights are included. These designs informed the decisions.

- [Claude Tutor](https://github.com/kirilxd/claude-tutor/blob/ce194694eca994a50a2dbbd9233c71ec0eee8e85/skills/learn/SKILL.md) and [Agent Tutor Skill](https://github.com/Bhala-Srinivash/agent-tutor-skill/blob/e273585b542d1d77b72c87eaa605d384ea4479f1/SKILL.md) (MIT) separate profiles from topic practice. Here preferences remain revisable.
- [DeepTutor](https://github.com/HKUDS/DeepTutor/blob/37d9d984683e014a17c01751baf391dbe2933eec/deeptutor/learning/mastery.py) (Apache-2.0) illustrates restraint with sparse evidence. This skill avoids numerical mastery claims.
- The [A3 tutoring branch](https://github.com/whopqo/a3-learning-system/blob/e4586fc482134e54513a419aa2c2ee16c3e09132/handler.py#L439-L452) illustrates the risks of counting questions as difficulty. Reviewed for comparison only.

Research on [modality matching](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1428732/full), [self-explanation](https://eric.ed.gov/?id=EJ1186664), [retrieval](https://pubmed.ncbi.nlm.nih.gov/33683913/), [transfer](https://pubmed.ncbi.nlm.nih.gov/29733621/) and [unaided performance after AI assistance](https://pubmed.ncbi.nlm.nih.gov/40560616/) motivates these checks. It does not establish the effectiveness of this skill.
