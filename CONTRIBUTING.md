# Maintaining Skills · 集中维护

All edits belong in this repository. Each skill has one source directory under `skills/`. Do not edit the legacy repositories to release a feature. Preserve the [original commit history](docs/migration.md).

## Changes

1. Keep each skill usable on its own. Define a specific trigger and a nearby case that should stay out of scope. Load optional material on demand. Preserve explicit user corrections, task boundaries and the difference between drafting and execution.
2. Keep instructions, references and any scripts within the skill directory. Update both READMEs. Add realistic, synthetic examples. Verify changes in a clean conversation and keep examples outside the installed folder unless needed at runtime.
3. Check the license of every dependency. Preserve required notices. Do not commit user journals, credentials, absolute workstation paths, private projects or session transcripts.
4. Run `python -X utf8 -m unittest discover -s tests -v` and `python tools/package_release.py` from the root with Python 3.11+. For a new file type, review the distribution allowlist in tools/install.py. Inspect the generated archives. Model probes are optional, consume account quota and never run in CI.
5. Check the existing management state before changing any group. Preserve the four Research Toolkit names and the separate reader group unless an explicit migration is tested. The handoff installer defaults to its original single skill. The research marketplace contains only the four research skills.

## Releases

Use one version in VERSION. Record scope and migration in CHANGELOG.md. Tag the tested commit and publish the matching ZIPs from a clean checkout. Use a patch for compatible fixes, a minor version for new capabilities and a major version for incompatible changes. New release links must use the unified repository.

## 中文说明

只在本仓库修改、验证和发布。每个技能只有一份正文。提交前核对双语说明、第三方许可和隐私，做一次正向、反向与边界验证。不要向公共仓库提交私人记录。发布时从同一提交生成完整集合、单项安装包和研究插件。详见[兼容说明](docs/maintenance.md)。

## Design references

[OpenAI plugins](https://github.com/openai/plugins) describes marketplace layout. [Codex skills](https://developers.openai.com/codex/skills/) covers discovery. [antfu/skills](https://github.com/antfu/skills) informed the earlier snapshot design. [mattpocock/skills](https://github.com/mattpocock/skills) illustrates small composable tasks. No implementation from those collections is bundled.
