# Maintaining the collection · 维护集合

每个技能只在一个地方维护。独立项目是各自的源仓库，集合里有固定版本的可安装副本。新增的独立小技能可直接在此维护，无需单建仓库。原 Reader-First Writing 仓库及提交历史保留；本集合中的同作者版本随本集合按 MIT 分发。

## Refresh a snapshot

1. Review the upstream license, file list and diff. Update the full commit in sources.json. Keep local clones of the three projects under one parent directory.
2. Run `python tools/snapshot.py --repos ../upstreams --out ../preview` with a fresh output path. The exporter reads Git objects, never executes upstream scripts, and refuses unexpected files.
3. Diff the preview. Replace the affected directories and snapshots.json together. Leave native skills alone. Verify with `python tools/snapshot.py` and `python -X utf8 -m unittest discover -s tests -v`. The offline check compares normalized text to the recorded digests. To verify provenance, regenerate from Git and compare both directories.
4. Update VERSION, CHANGELOG and both READMEs. Review the tag and ZIP contents. Use semantic versioning. Keep user examples synthetic. Never include local journals, model logs, credentials or private workspace paths.

## Add a native skill

Create one self-contained folder under skills/. Keep the description specific, include trigger examples and a negative case, and attach evidence of an isolated functional check. Document only needed dependencies. Changes to scope or defaults need a compatibility note. Use MIT for original contributions and retain applicable third-party notices.

## Design references

[OpenAI plugins](https://github.com/openai/plugins) demonstrates the marketplace layout. [Codex skills](https://developers.openai.com/codex/skills/) describes discovery. This collection uses plain skill folders to support selective installation. [antfu/skills](https://github.com/antfu/skills) informed the separation between authored content and generated snapshots. [mattpocock/skills](https://github.com/mattpocock/skills) illustrates small composable tasks. These are design references. No source from those collections is bundled.
