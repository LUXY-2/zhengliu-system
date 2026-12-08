#!/usr/bin/env python3
"""按结构层契约为新章自动铺 provisional 主题：有 ≥2 卡的正文节立主题，其余入待定池。

自动生成的是「编目骨架」——research question 与 basis 仍需 Agent 审阅改写；
归属本身严格按证据行号落节，不做语义涌现。
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
TOPICS = KN / "structure" / "topics"


def section_of(line: int, secs: list[dict]) -> str | None:
    hit = None
    for s in secs:
        if s["start"] <= line <= s["end"]:
            hit = s["title"]
    return hit


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("用法：python scripts/auto_topics.py <source-key> [topic-id-prefix]")
    key = sys.argv[1]
    prefix = sys.argv[2] if len(sys.argv) > 2 else key.replace("-", "-").split("-")[0]
    secs = json.loads((KN / "intake" / f"{key}.sections.json").read_text(encoding="utf-8"))
    reg = yaml.safe_load((ROOT / "02-sources/registry.yml").read_text(encoding="utf-8"))
    title = reg["sources"][key].get("note", "").strip().splitlines()[0]
    per: dict[str, list[int]] = defaultdict(list)
    for p in (KN / "units").glob("*/*.md"):
        txt = p.read_text(encoding="utf-8")
        if "---" not in txt:
            continue
        fm = txt.split("---", 2)[1]
        if f"doc_id: {key}" not in fm:
            continue
        m = re.search(r"^    line_start:\s*(\d+)", fm, re.M)
        if m:
            per[p.stem].append(int(m.group(1)))
    by_sec: dict[str, list[str]] = defaultdict(list)
    for ku, lines in per.items():
        sec = section_of(min(lines), secs)
        if sec:
            by_sec[sec].append(ku)
    # 已存在的主题按 section 判重，不再用「已生成数」当编号：
    # 旧写法在补铺新节时会因编号撞上老文件而静默跳过。
    covered: set[str] = set()
    seq = 0
    for p in sorted(TOPICS.glob(f"{prefix}-*.md")):
        fm = p.read_text(encoding="utf-8").split("---", 2)[1]
        m = re.search(r"^section:\s*(.+)$", fm, re.M)
        if m:
            covered.add(m.group(1).strip())
        n = re.search(rf"^{re.escape(prefix)}-(\d+)$", p.stem)
        if n:
            seq = max(seq, int(n.group(1)))
    made = []
    for s in secs:
        raw = s["title"]
        sec = raw.lstrip("· ").strip()
        kus = by_sec.get(raw, [])
        if not kus:
            continue
        # 跳过文首、阿拉伯文图注、纯 OCR 垃圾节
        if not re.search(r"[\u4e00-\u9fff]", sec) or len(sec) > 30:
            continue
        # 同一 section 名可能在原文出现两次（正文 + 参考文献分节），
        # 建过就记入 covered，否则一次运行会为同名节铺出两个主题、成员互相重复。
        if sec in covered or len(kus) < 2:
            continue
        covered.add(sec)
        seq += 1
        tid = f"{prefix}-{seq:02d}"
        p = TOPICS / f"{tid}.md"
        if p.exists():
            print("skip existing", p.name)
            continue
        q = f"本章「{sec}」一节中的 {len(kus)} 张卡各自回答了什么？"
        basis = f"证据行落 L{s['start']}–L{s['end']}（{sec}），共 {len(kus)} 张卡；编目归属，非语义涌现。"
        p.write_text(f'''---
topic_id: {tid}
chapter: {key}
question: {q}
section: {sec}
status: provisional
basis: {basis}
---

# {q}

{basis}

成员表在 `members:auto` 区间内由 `scripts/structure.py` 重算，手改会被 `--check` 拦下。

## 成员

<!-- members:auto -->

<!-- /members:auto -->
''', encoding="utf-8")
        made.append((tid, sec, len(kus)))
    print(f"已铺 {len(made)} 个主题：")
    for t, s, n in made:
        print(f"  {t}  {s}  {n} 卡")
    print("未归属卡片请跑 structure.py 后按提示补 _pending.yml")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
