# 03-story — 剧情

按 `章节/场景` 两级组织，目录名即章节，文件名即场景：

```text
03-story/
├── ch01/
│   ├── sc01.md
│   └── sc02.md
└── ch02/
    └── sc01.md
```

## 要求

- 使用 `00-meta/TEMPLATES/scene.md` 模板。
- `id` 格式为 `story/chNN/scNN`，与路径对应。
- 一场景一文件；场景内的分支用表格或 Mermaid 表达。
- 场景引用的 flag 必须在 `data/flags.yaml` 中定义。
- 主线与支线用 `tags` 区分（如 `主线`、`支线`）。
