---
id: story/chNN/scNN
title: <场景名>
status: draft
owner: <你的名字>
last_reviewed: YYYY-MM-DD
tags: [主线]
depends_on: []
---

# <场景名>

## 场景信息

| 字段 | 内容 |
| --- | --- |
| 章节 | <第 N 章> |
| 地点 | [<地点名>](../../07-codex/locations.md) |
| 涉及角色 | [<角色名>](../../02-characters/liya.md) |
| 前置 flag | <如 `met_mentor`，须在 `data/flags.yaml` 定义> |

## 剧情梗概

<一两句话说明本场景的作用与冲突>

## 正文

**旁白**：<叙述>

**<角色名>**：<对白>

## 分支

| 条件 | 结果 | 设置 flag |
| --- | --- | --- |
| <flag 或条件> | <走向> | <新 flag，须已定义> |

```mermaid
flowchart TD
    A[场景开始] --> B{<条件>}
    B -->|满足| C[分支一]
    B -->|不满足| D[分支二]
```

## 后续场景

- [<场景名>](scNN.md)
