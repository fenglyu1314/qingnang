#!/usr/bin/env python3
"""校验剧情资料库的一致性。不依赖第三方库。

检查项：frontmatter 完整性、status 合法性、id 唯一且与路径对应、
depends_on 引用的 flag 是否已定义、相对链接目标是否存在。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
FLAGS_FILE = ROOT / "data" / "flags.yaml"

VALID_STATUS = {"draft", "review", "final"}
REQUIRED_FIELDS = ("id", "title", "status", "owner", "last_reviewed")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
LIST_RE = re.compile(r"^\[(.*)\]$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def parse_scalar(value: str):
    value = value.strip()
    if not value:
        return ""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    match = LIST_RE.match(value)
    if match:
        inner = match.group(1).strip()
        return [item.strip().strip("\"'") for item in inner.split(",")] if inner else []
    return value


def parse_frontmatter(text: str) -> dict:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data = {}
    for line in match.group(1).splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = parse_scalar(value)
    return data


def load_flags() -> set[str]:
    if not FLAGS_FILE.exists():
        return set()
    flags: set[str] = set()
    in_flags = False
    for line in FLAGS_FILE.read_text(encoding="utf-8").splitlines():
        if re.match(r"^flags:\s*", line):
            in_flags = True
            continue
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^  ([a-z][a-z0-9_]*):\s*", line)
        if in_flags and match:
            flags.add(match.group(1))
        elif line and not line.startswith(" "):
            in_flags = False
    return flags


def expected_id(path: Path) -> str | None:
    parts = path.relative_to(DOCS).parts
    if parts[0] == "03-story" and len(parts) >= 3:
        return f"story/{parts[1]}/{path.stem}"
    if parts[0] == "02-characters":
        return f"char/{path.stem}"
    if parts[0] == "04-quests":
        return f"quest/{path.stem}"
    if parts[0] == "05-dialogue":
        return f"dialogue/{path.stem}"
    return None


def main() -> int:
    flags = load_flags()
    problems: list[str] = []
    seen_ids: dict[str, str] = {}

    files = sorted(p for p in DOCS.rglob("*.md") if "TEMPLATES" not in p.parts)
    checked = 0
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        is_readme = path.name == "README.md"
        is_decision = "DECISIONS" in path.parts and not is_readme
        parts = path.relative_to(DOCS).parts
        is_meta_doc = parts[0] == "00-meta" and "TEMPLATES" not in parts and "DECISIONS" not in parts
        if is_readme or is_decision or is_meta_doc:
            continue

        checked += 1
        text = path.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(text)
        if not frontmatter:
            problems.append(f"{rel}: 缺少 YAML frontmatter")
            continue

        for field in REQUIRED_FIELDS:
            if not frontmatter.get(field):
                problems.append(f"{rel}: 缺少字段 {field}")

        status = frontmatter.get("status")
        if status and status not in VALID_STATUS:
            problems.append(f"{rel}: status 非法（{status}），应为 {sorted(VALID_STATUS)}")

        doc_id = frontmatter.get("id")
        if doc_id:
            if doc_id in seen_ids:
                problems.append(f"{rel}: id 重复，首次出现于 {seen_ids[doc_id]}")
            else:
                seen_ids[doc_id] = rel
            expected = expected_id(path)
            if expected and doc_id != expected:
                problems.append(f"{rel}: id 应为 {expected}，实际为 {doc_id}")

        depends = frontmatter.get("depends_on", [])
        if isinstance(depends, str):
            depends = [depends]
        for flag in depends:
            if flag and flag not in flags:
                problems.append(f"{rel}: depends_on 引用了未定义的 flag `{flag}`")

        for target in LINK_RE.findall(text):
            clean = target.split("#", 1)[0].split("?", 1)[0].strip()
            if not clean or re.match(r"^[a-z]+:", clean):
                continue
            if not (path.parent / clean).resolve().exists():
                problems.append(f"{rel}: 链接目标不存在 `{target}`")

    if problems:
        print(f"校验失败，共 {len(problems)} 个问题：")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(f"校验通过：扫描 {len(files)} 个 Markdown，校验 {checked} 个内容文档，定义了 {len(flags)} 个 flag。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
