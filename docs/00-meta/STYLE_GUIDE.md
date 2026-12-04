# 写作风格指南

## 语言与叙述

- 正文使用简体中文，专有名词（角色名、地名、组织名）首次出现时给出原文/英文对照。
- 场景正文使用第三人称、过去时态叙述；对白使用现在时。
- 同一角色在所有文档中使用同一称呼，不得混用昵称、代号与真名。别名统一写在角色档案的"别称"字段中。

## 文件与 ID

- 文件名使用小写字母、数字和连字符，不使用空格与中文，例如 `liya.md`、`sc03.md`。
- `id` 字段与文件路径对应：`docs/03-story/ch01/sc03.md` → `story/ch01/sc03`。
- 角色 ID 用 `char/<slug>`，任务 ID 用 `quest/qNNN`， flag 用小写蛇形命名。

## Flag 与条件

- 所有剧情 flag 必须先在 `data/flags.yaml` 中定义，场景/任务文档只能引用，不得就地新造。
- 引用格式统一为反引号包裹：`met_mentor`、`q001_done`。
- 分支条件写成表格或 Mermaid 流程图，避免散落在段落文字里。

## 对白格式

```markdown
**旁白**：雨下了一整夜。

**莉娅**：你真的要走？

- [留下来] → 设置 `stay_in_village`
- [继续执行任务] → 检查 `q001_done`
```

选项中的 flag 必须已在 `data/flags.yaml` 定义。

## 图示

- 关系图、流程图、时间线使用 Mermaid，直接写在 Markdown 代码块中。
- 不要提交只存在于脑图软件中的图；图所表达的信息必须在文本中有对应描述。

## 状态字段

每篇内容文档头部必须包含以下 frontmatter 字段：

```yaml
---
id: story/ch01/sc03
title: 雨夜的告别
status: draft        # draft | review | final
owner: alice
last_reviewed: 2026-12-01
tags: [主线, 第一章, 转折]
depends_on: [met_mentor]
---
```

`status` 取 `draft`、`review`、`final` 三者之一；`depends_on` 列出本场景依赖的 flag。
