#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""引文回查：证据表里的每一句，是否真在原文那一行里。

这是全库唯一能自动发现「编造引文」的检查。其余脚本只看结构，看不到字。
它也供外部复核方独立使用：不依赖任何人的口头结论，直接对磁盘算。

校验项（逐行）
--------------
1. 列数必须是 9（evidence_id / ku_id / field / source_id / source_span /
   original_quote / claim_scope / independence_group / accessed_date）
2. evidence_id 必须是 evd-<ku_id>-
3. ku_id 必须有对应的卡：units/<类型复数>/<ku_id>.md
4. source_id 必须在 02-sources/registry.yml 里登记
5. source_span 必须是 L<数字>，且该行在原文中存在
6. **original_quote 必须是该行的逐字子串**（核心）
7. independence_group 必须与 registry 的登记一致
8. claim_scope 必须是契约 claim_scope 段所列之一（含 bibliographic_fact，不含 ceiling）

用法
----
  python scripts/check_quotes.py              # 全库体检
  python scripts/check_quotes.py --dir places # 只查 places
  python scripts/check_quotes.py --ku sahara  # 只查一张卡
  python scripts/check_quotes.py --strict     # 有问题即非零退出（门禁用）
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EVID = ROOT / "03-knowledge" / "evidence"
UNITS = ROOT / "03-knowledge" / "units"
REGISTRY = ROOT / "02-sources" / "registry.yml"
SCHEMA_PATH = ROOT / "01-domain" / "evidence-schema.yml"


def _load_scopes() -> set:
    """合法 claim_scope 只从契约读，不在此处另立一份。

    这里原先硬编码了四级，契约后来加了 bibliographic_fact，脚本就把它当成非法值报出来——
    规则两处实现，必然有一处先过期。改为单读契约（去掉元数据项 ceiling）。
    """
    data = yaml.safe_load(SCHEMA_PATH.read_text(encoding="utf-8")) or {}
    return set(data.get("claim_scope") or {}) - {"ceiling"}


SCOPES = _load_scopes()
COLUMNS = 9


def load_registry() -> dict:
    data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8")) or {}
    out = {}
    for sid, meta in (data.get("sources") or {}).items():
        path = ROOT / (meta.get("path") or "")
        lines = []
        if path.is_file():
            lines = path.read_text(encoding="utf-8").split("\n")
        out[sid] = {
            "group": (meta.get("independence_group") or "").strip(),
            "lines": lines,
            "path": path,
        }
    return out


def evidence_files(only_dir: str | None) -> list[Path]:
    if not EVID.exists():
        return []
    dirs = [EVID / only_dir] if only_dir else sorted(p for p in EVID.iterdir() if p.is_dir())
    files = []
    for d in dirs:
        if d.is_dir():
            files.extend(sorted(p for p in d.glob("*.md") if p.is_file()))
    return files


def check_file(path: Path, registry: dict, only_ku: str | None) -> tuple[int, list[str]]:
    type_plural = path.parent.name
    problems: list[str] = []
    total = 0

    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = raw.strip()
        if not s.startswith("| evd-"):
            continue
        total += 1
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) != COLUMNS:
            problems.append(f"{path.name}:{lineno} 列数 {len(cells)}≠{COLUMNS}")
            continue
        eid, ku, field, sid, span, quote, scope, group, _ = cells

        if only_ku and ku != only_ku:
            total -= 1
            continue

        if not eid.startswith(f"evd-{ku}-"):
            problems.append(f"{eid} 前缀与 ku_id「{ku}」不符")

        card = UNITS / type_plural / f"{ku}.md"
        if not card.exists():
            problems.append(f"{eid} 找不到卡片 units/{type_plural}/{ku}.md")

        src = registry.get(sid)
        if src is None:
            problems.append(f"{eid} source_id「{sid}」未在 registry.yml 登记")
            continue

        m = re.fullmatch(r"L(\d+)", span)
        if not m:
            problems.append(f"{eid} source_span「{span}」不是 L<数字>")
            continue
        ln = int(m.group(1))
        lines = src["lines"]
        if ln < 1 or ln > len(lines):
            problems.append(f"{eid} 行号 {ln} 超出原文范围（1–{len(lines)}）")
            continue

        if quote not in lines[ln - 1]:
            problems.append(f"{eid} 引文不在 {span}：{quote[:44]}…")
            elsewhere = [i + 1 for i, l in enumerate(lines) if quote in l]
            if elsewhere:
                problems.append(f"    └ 实际出现在 {elsewhere}")
            else:
                problems.append("    └ 原文中查无此串（引文被改过）")

        if group != src["group"]:
            problems.append(f"{eid} independence_group「{group}」与 registry「{src['group']}」不符")

        if scope not in SCOPES:
            problems.append(f"{eid} claim_scope「{scope}」不是五级之一")

    return total, problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="证据表引文逐字回查")
    ap.add_argument("--dir", help="只查某个证据子目录，如 places")
    ap.add_argument("--ku", help="只查某张卡")
    ap.add_argument("--strict", action="store_true", help="有问题即非零退出")
    a = ap.parse_args(argv)

    registry = load_registry()
    files = evidence_files(a.dir)
    if not files:
        print("没有找到证据表")
        return 2

    grand_total = 0
    all_problems: list[str] = []
    print(f"{'证据表':40}{'行数':>5}{'问题':>5}")
    for p in files:
        total, problems = check_file(p, registry, a.ku)
        if a.ku and total == 0:
            continue
        grand_total += total
        all_problems.extend(problems)
        print(f"{p.parent.name + '/' + p.name:40}{total:>5}{len(problems):>5}")

    print()
    if all_problems:
        print(f"问题 {len(all_problems)} 项：")
        for line in all_problems:
            print("  " + line)
    else:
        print("全部引文逐字命中，列数与组名一致。")

    print(f"\n合计 {grand_total} 行证据，{len(all_problems)} 个问题。")
    if a.strict and all_problems:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
