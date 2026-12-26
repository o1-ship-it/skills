# 统一安装、更新与发布

从 v0.3.0 起，所有命令在 o1-ship-it/skills 源码根目录运行。新用户优先按[首页](../README.md)安装所需技能。原有安装无需迁移目录。请先确认安装来源，不要同时使用不同工具管理同一份副本。

| 已有安装 | 如何继续维护 |
|---|---|
| Research Toolkit 管理器 | 仍用 `python tools/manage.py status`、`update`、`rollback`。只处理原四项，保留原状态目录和回滚链。 |
| Reader 通过管理器单独安装 | 在相同命令后加 `--reader`，默认读取集合内的目录，仍可用 `--source` 指向旧副本。 |
| 从旧仓库直接克隆、手工复制或用旧版 install.py 安装 | 先备份定制和旧克隆到技能目录外。只复制新版目标技能子目录。不要把旧仓库的 remote 直接改成整个集合。 |
| 从其他仓库用 gh skill 安装 | 旧来源不会自动改到本集合。先备份，按原安装器移出旧副本，再从 o1-ship-it/skills 选择同名技能。 |
| 本地市场插件 | 使用新版 research-toolkit-marketplace 压缩包，保留插件名与市场名。不要与同名独立技能同时启用。 |

单项安装可用 `python tools/install.py prompt-refiner`，追加 `--check` 只做检查。不传名称仍按旧版行为选择 context-handoff。工具默认用 Codex home 下的 skills；可传 `--dest` 指定既有路径。检查全套发现用 `python tools/discover.py --all`。核对选定标签、变更和本地编辑后再更新。

## 可选的研究插件

`python tools/package_release.py` 从同一份源码生成完整集合、各单项和本地市场 ZIP。插件只含四个科研技能。两种插件清单随打包生成。市场包包含[市场清单](../examples/marketplace.json)、MIT 许可和插件。解压后在含隐藏目录 .agents 和 plugins 的目录中运行以下命令。

```powershell
codex plugin marketplace add .
codex plugin add research-toolkit@research-local
```

试装后用源码中的 tools/discover.py 核对四个带 `research-toolkit:` 前缀的名称。显式指定时以客户端显示名为准，例如 `$research-toolkit:research-review`。市场源目录需保留。升级本地源时替换成审阅过的新版本，再运行 plugin add 并检查缓存路径。Git 市场的 `codex plugin marketplace upgrade <市场名>` 刷新 Git 快照，不能代替核对安装缓存。回退时换回旧版源并重新安装。移除这个独立的测试市场前确认没有依赖它的其他插件。

```powershell
codex plugin remove research-toolkit@research-local
codex plugin marketplace remove research-local
```

本轮只在隔离目录进行了市场试装。[官方插件指南](https://developers.openai.com/codex/plugins/build/)

## 独立安装与定制

默认管理四个技能的整体版本。安装前校验同名目录，部署时先在同卷暂存并写入恢复记录，再逐目录替换。失败会尝试原地恢复，崩溃后下一次运行检查未完成事务。维护时避免同时运行多个管理命令或编辑安装目录。若进程意外退出留下 busy 空目录，确认没有维护进程后只移除报错所指的那个空目录，再运行 status。恢复遇到意外文件会停止并保留备份。状态目录在技能根目录旁，含文件摘要和旧版内容，适合保存在本机。

已定制时先把本地技能和状态目录备份到发现范围之外，审阅差异，保留原改动。把已管理副本恢复到原安装基线，在自己的工作副本合并定制、验证后再更新。无记录但与可信源完全一致可用 `adopt` 纳入管理。有任何文件差异时 adopt 会拒绝。若想长期保留个性化分支，可在自己的 Git 分支合并上游。请勿把个人偏好或私有数据写入公开分支。


## 版本

发布时改 VERSION、CHANGELOG 和双语说明。源码由 GitHub 从标签提供，ZIP 从同一提交构建。详见[维护指南](../CONTRIBUTING.md)。
