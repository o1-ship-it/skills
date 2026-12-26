# Context Handoff

[中文](handoff.md) · [Skills](../README.md) · [Design](handoff-design.md) · [History](handoff-history.md) · [MIT](../LICENSE)

**Pick up the right next step in a fresh chat.** Keep corrections, verified checkpoints and expired permissions. Give independent reviewers only the evidence they need.

> A cached sheet gives 6 kg. The current one gives 7 kg. The user corrected the limit from “at most 7” to “strictly below 7”. Mark the cache as stale and verify the current sheet before deciding. The batch fails.

## Use

1. In the original conversation, ask “Use $context-handoff to prepare a minimal checkpoint for a fresh chat. Keep corrections, expired permissions and a verifiable next action. Return only the packet.”
2. Paste the packet into a new chat or point to an approved local copy. Say “Use $context-handoff to resume. Check the live artifacts first. For now, only propose the next change.”
3. For a successor, distinguish duties from authority. For a branch, include only applicable constraints and shared evidence. For blind review, transmit only a neutral question, current criteria, necessary raw observations and output limits. Open a clean chat with restricted materials. Check shared files and memory settings. Never give a blind reviewer the source journal or prior verdicts.

The skill cannot read unavailable history, grant permission, erase prior knowledge, validate a human identity or guarantee isolation. No global hooks, automatic storage or network dependency.

## Local setup

Clone this repository and enter its root. Run `python tools/install.py context-handoff` then `python tools/install.py context-handoff --check` with Python 3.10+. The default is the installer's Codex home skills directory. Add `--dest "$HOME/.agents/skills"` to both commands for clients using that location. Alternatively copy only the skills/context-handoff directory. Enable one copy. Refresh your client and check /skills.

The installer refuses differing copies. Before updating, review differences and move the current folder outside discovery paths. Install the new folder and verify it. Move the new version out and restore the old one for rollback. Uninstall by moving the folder outside discovery paths.

## Optional journal

For repeated transfers, keep the private journal with the source owner. Store active and cancelled permissions separately by subject and action. An explicit replacement only affects the same area and kind. Use `python skills/context-handoff/scripts/packet.py examples/journal.json blind --area review --ids q1 c1 e1 o1` to project a selected subset. Review every exported text field. The tool checks structure, not truth, audience safety or elapsed time.

## Verification

Run `python -X utf8 -m unittest discover -s tests -v`. The checks exercise expired grants, explicit renewals, blind exports and local installation. [MIT license](../LICENSE).
