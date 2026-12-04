# 05-dialogue — 对白

存放需要单独维护的对话树、重要对白段落。场景内的简短对白可直接写在场景文档中，复杂的多分支对话单独成文件。

## 要求

- 对白格式遵循 `00-meta/STYLE_GUIDE.md`。
- 选项引用的 flag 必须先在 `data/flags.yaml` 中定义。
- 复杂分支用 Mermaid `flowchart` 表达，保证 Git 可 diff。
- 文件头部同样需要 frontmatter，`id` 格式为 `dialogue/<slug>`。
