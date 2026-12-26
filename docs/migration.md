# v0.3.0 · 统一维护与历史 / Migration

[Skills](../README.md) 是七项技能的唯一维护和发版入口。旧项目在合并时的提交以原 Git 对象保留，可用下面的链接追溯。旧版本标签和历史 Release 仍留在各自项目，避免同名标签互相覆盖。

| 原项目 / Original project | 合并基线 / Imported tip | 当前入口 / Current source |
|---|---|---|
| [Research Toolkit](https://github.com/o1-ship-it/research-toolkit) | [b8b2630](https://github.com/o1-ship-it/skills/commit/b8b2630d37101ca4160770d7bc1df0e2ce61f8cc) | [四个科研技能与插件](research.md) |
| [Context Handoff](https://github.com/o1-ship-it/context-handoff) | [ceee58c](https://github.com/o1-ship-it/skills/commit/ceee58c8b30c3efc9d14b4b2809bf20cb45cb8af) | [技能与本地记录工具](handoff.md) |
| [Reader-First Writing](https://github.com/o1-ship-it/reader-first-writing) | [b938ba0](https://github.com/o1-ship-it/skills/commit/b938ba0ef0467a2fbe7e94b2572186b3e4e6373d) | [技能、示例和检查题](../skills/reader-first-writing/README.md) |

原六项内容已经在 v0.2.0 的目录里。合并前逐文件比对正文，再将各项目的公开工具、测试和说明纳入同一棵目录树。Reader 的安装说明改用集合地址。私有工作区和本地实验记录不参与迁移。v0.3.0 起不再维护提交快照或同步脚本。

## 已安装的用户

- 原技能名称不变。先在 `/skills` 检查，不必重装。不要同时启用插件版和同名独立技能。
- 使用原研究管理器时，从新的源码目录运行 `python tools/manage.py status`，查看旧的四项状态。Reader 组加 `--reader`。审阅本地改动后使用 update；需要恢复时使用 rollback。[更新细节](maintenance.md)
- 手工安装、旧仓库克隆或 GitHub CLI 安装的副本应先备份。今后更新请使用集合中的对应子目录。不要把原单技能仓库直接拉取成整个集合。

## English

The imported commits are parents of the integration commit. Original releases remain accessible in the old repositories. You can check ancestry with `git merge-base --is-ancestor b8b2630 v0.3.0` in a full clone, repeating for the other two IDs.

Keep your current install if it works. The original management groups, backup directories and names are unchanged. Run `python tools/manage.py status` from the new checkout for the four research skills. Add `--reader` for the reader group. After reviewing local changes, use update or rollback as needed. Standalone handoff checks still work with `python tools/install.py --check`. For manual copies or repository-specific installs, preserve edits and switch to the matching folder from the collection on your next update.
