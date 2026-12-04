# 04-quests — 任务设计

一任务一文件，文件名用任务 ID，例如 `q001.md`。

## 要求

- 使用 `00-meta/TEMPLATES/quest.md` 模板。
- `id` 格式为 `quest/qNNN`。
- 明确写出触发条件、完成条件、分支、奖励，以及所依赖的 flag。
- 任务涉及的场景用相对链接指向 `03-story/`。
- 任务完成设置的 flag 必须先在 `data/flags.yaml` 中定义。
