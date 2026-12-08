#!/usr/bin/env python3
"""把卡里 sources[].evidence_ref 的嵌套拆到 sources[] 顶层，并补 doc_id。

为什么要拆：手册要求 `evidence.source_id` 精确等于卡 `sources[].doc_id`。
嵌套在 evidence_ref.doc_id 里，证据层取不到 id，L4 一开工就停。

做法是**只搬键、不改值、不重排**：按行去掉 `evidence_ref:` 并在其子行左移两格。
不整段重写 YAML —— 重写会改引号风格、丢顺序，也看不出一共搬了什么。

回环校验：搬前搬后把 frontmatter 拍平成「路径=值」逐对比，少一个值就中止。

用法：
    python scripts/migrate_source_ref.py --check        # 只报哪些卡待迁
    python scripts/migrate_source_ref.py                # 执行
    python scripts/migrate_source_ref.py --dir 03-knowledge/units
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_GLOB = "03-knowledge/units/*/*.md"


def flatten(obj, prefix="") -> dict:
    """拍平成「路径=值」，用于搬键前后逐项对账。"""
    out: dict = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten(v, f"{prefix}.{k}" if prefix else str(k)))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(flatten(v, f"{prefix}[{i}]"))
    else:
        out[f"{prefix}"] = obj
    return out


def split(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        raise ValueError("没有 frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("frontmatter 未闭合")
    return parts[1], parts[2]


def move(text: str) -> tuple[str, int]:
    """去掉 evidence_ref: 行，并把它的子行左移两格。返回（新文本，搬了几行）。"""
    fm, body = split(text)
    lines = fm.splitlines()
    out: list[str] = []
    i = 0
    moved = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == "evidence_ref:":
            base_indent = len(line) - len(line.lstrip())
            i += 1
            while i < len(lines):
                nxt = lines[i]
                ind = len(nxt) - len(nxt.lstrip())
                if nxt.strip() and ind <= base_indent:
                    break
                out.append(nxt[2:] if nxt.startswith("  ") else nxt)
                moved += 1
                i += 1
            continue
        out.append(line)
        i += 1
    new_fm = "\n".join(out)
    if not new_fm.endswith("\n"):
        new_fm += "\n"
    return f"---{new_fm}---{body}", moved


def main() -> int:
    ap = argparse.ArgumentParser(description="evidence_ref 拍平 + 补 doc_id")
    ap.add_argument("--glob", default=DEFAULT_GLOB)
    ap.add_argument("--check", action="store_true", help="只报待迁，不改文件")
    args = ap.parse_args()

    registry = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))
    known_doc_ids = set((registry or {}).get("sources") or {})

    targets = sorted(ROOT.glob(args.glob))
    todo, done, bad = [], [], []
    for p in targets:
        text = p.read_text(encoding="utf-8")
        try:
            old_fm = yaml.safe_load(split(text)[0]) or {}
        except Exception as exc:  # noqa: BLE001
            bad.append((p, f"解析失败：{exc}"))
            continue
        if "evidence_ref:" not in text:
            done.append(p)
            continue
        new_text, moved = move(text)
        try:
            new_fm = yaml.safe_load(split(new_text)[0]) or {}
        except Exception as exc:  # noqa: BLE001
            bad.append((p, f"迁移后解析失败：{exc}"))
            continue

        # 回环：路径必须一一对应，只允许 evidence_ref.* 这一层消失
        a, b = flatten(old_fm), flatten(new_fm)
        expect = {k.replace(".evidence_ref.", "."): v for k, v in a.items()}
        if expect != b:
            lost = {k: v for k, v in expect.items() if k not in b}
            gained = {k: v for k, v in b.items() if k not in expect}
            bad.append((p, f"回环不一致 丢={lost} 多={gained}"))
            continue

        # doc_id 必须在 registry 里查得到
        for s in new_fm.get("sources") or []:
            if isinstance(s, dict):
                did = s.get("doc_id")
                if not did:
                    bad.append((p, "sources[] 缺 doc_id"))
                elif did not in known_doc_ids:
                    bad.append((p, f"doc_id={did} 不在 registry.yml"))
        todo.append((p, moved, new_text))

    for p, moved, _ in todo:
        print(f"[{'待迁' if args.check else '迁移'}] {p.relative_to(ROOT)}（搬 {moved} 行）")
    for p in done:
        print(f"[已是] {p.relative_to(ROOT)}")
    for p, msg in bad:
        print(f"[错误] {p.relative_to(ROOT)}：{msg}")

    if bad:
        print(f"\n{len(bad)} 张有问题，未写入任何文件。")
        return 1
    if args.check:
        print(f"\n合计 {len(targets)} 张：待迁 {len(todo)}，已是 {len(done)}。")
        return 0

    for p, _, new_text in todo:
        p.write_text(new_text, encoding="utf-8")
    print(f"\n合计 {len(targets)} 张：迁移 {len(todo)}，跳过 {len(done)}，回环丢失 0。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
