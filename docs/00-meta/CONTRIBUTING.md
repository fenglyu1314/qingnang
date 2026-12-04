# 协作规范

## 分支

- `main`：只放已定稿（`status: final`）的内容，不直接提交。
- 功能分支从 `main` 切出，命名格式：`<类型>/<简述>`。
  - 例：`story/ch02`、`character/liya`、`world/faction-north`、`quest/q001`
- 一个分支只做一件事，便于评审和回滚。

## 提交信息

格式：`<类型>(<范围>): <简述>`

- 类型：`feat`（新增）、`fix`（修正）、`docs`（文档性调整）、`refactor`（结构调整）、`chore`（杂项）
- 范围：`story` / `world` / `character` / `quest` / `data` / `meta` 等

示例：

```text
feat(story): 新增第二章第三节
fix(world): 修正北方势力时间线矛盾
docs(meta): 补充对白格式约定
```

## PR 与评审

1. 提交前运行 `python tools/validate.py`，确保校验通过。
2. PR 描述中写明：改了哪些文档、是否影响已有 flag、是否需要他人确认设定。
3. 至少一人评审后合并；涉及 `final` 文档的修改必须在 PR 中说明理由。
4. 合并后删除功能分支，保持仓库整洁。

## 避免冲突

- 一人一文件：角色、场景、任务各自独立成文件，不要多人编辑同一文件。
- 开始前先拉取最新 `main`，长分支定期 `git merge main` 同步。
- 若两人确实要改同一文件，先口头约定分工，或在 PR 中说明合并方式。

## 设计决策

剧情设定发生"为什么改成这样"的取舍时，在 `docs/00-meta/DECISIONS/` 下新增一条记录，使用 `TEMPLATES/decision.md` 模板。目的是半年后仍能追溯当时的判断依据。

## 命名约定速查

| 对象 | 格式 | 示例 |
| --- | --- | --- |
| 场景 ID | `story/chNN/scNN` | `story/ch01/sc03` |
| 角色 ID | `char/<slug>` | `char/liya` |
| 任务 ID | `quest/qNNN` | `quest/q001` |
| Flag | 小写蛇形 | `met_mentor`、`q001_done` |

详细规则见 `STYLE_GUIDE.md`。
