# 青囊（qingnang）剧情设计资料库

> 项目代号：`qingnang`

本仓库存放武侠 RPG《青囊》的剧情与世界观设计资料。所有内容以 Markdown + YAML 纯文本维护，便于用 Git 做版本管理、多人协作与跨设备同步。

## 快速开始

1. 克隆仓库后，先阅读 `docs/00-meta/CONTRIBUTING.md` 与 `docs/00-meta/STYLE_GUIDE.md`。
2. 从 `docs/00-meta/TEMPLATES/` 复制对应模板到目标目录，再开始写。
3. 编辑完成后运行校验：`python tools/validate.py`。
4. 提交前更新文档头部的 `status` 和 `last_reviewed` 字段。

若使用了 Git LFS，首次克隆后执行 `git lfs install && git lfs pull` 拉取 `assets/` 中的二进制资源。

## 目录导览

| 路径 | 用途 |
| --- | --- |
| `docs/00-meta/` | 协作规范、写作风格、模板、设计决策记录 |
| `docs/01-world/` | 世界观：地理、历史、势力、力量体系 |
| `docs/02-characters/` | 角色档案，一人一文件 |
| `docs/03-story/` | 主线/支线 → 章节 → 场景，一场景一文件 |
| `docs/04-quests/` | 任务：触发条件、流程、分支、奖励 |
| `docs/05-dialogue/` | 对白与对话树 |
| `docs/06-timeline/` | 大事年表 |
| `docs/07-codex/` | 术语表、物品、图鉴 |
| `data/` | 结构化数据：全局 flag 字典、角色关系网 |
| `assets/` | 图片、音频、地图等二进制资源（走 Git LFS） |
| `tools/` | 校验脚本等自动化工具 |

每个内容目录内都有 `README.md`，说明该目录的命名规则与写作要求。

## 文档状态

所有内容文档头部都有 `status` 字段，流转规则如下：

- `draft` — 草稿，可自由修改，不保证内容稳定。
- `review` — 待评审，请他人在 PR 中确认逻辑与设定一致性。
- `final` — 已定稿，修改需走 PR 并说明原因。

## 日常工作流

```bash
git switch -c story/ch02
# 编辑 docs/03-story/... ，运行 python tools/validate.py
git add . && git commit -m "feat(story): 新增第二章第三节"
git push -u origin story/ch02
# 在平台上发起 PR，评审通过后合并到 main
```

## 工具建议

- 编辑器：VS Code（Markdown + Mermaid 插件）或 Obsidian（Vault 直接指向本仓库）
- 关系图/流程图：Mermaid，直接嵌在 Markdown 中，Git 可 diff
- 可选：MkDocs 将 `docs/` 生成静态站点，便于分享给非技术协作者
