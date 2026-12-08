#!/usr/bin/env python3
"""判定表工具 —— 把语义判定表编译成判定器可读的 JSONL，并反查引文。

为什么分成两步：判定表的 `features` 是 Agent 的语义判断，不能由脚本生成；
但「判断是否自洽」「引文是否真在原文那一行」是纯机械工作，必须交给脚本。

用法：
    # 编译成 JSONL（补全全部特征，缺省 false）
    python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml --jsonl /tmp/ch01.jsonl

    # 反查引文：每条 evidence.quote 必须逐字出现在原文对应行区间内
    python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml --check-quotes 章节.md

    # 统计
    python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml --summary
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = ROOT / "01-domain"


def load(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def feature_keys() -> list[str]:
    tree = load(DOMAIN / "decision-tree.yml")
    return list(tree.get("features", {}))


def expand(vpath: Path) -> tuple[list[dict], list[str]]:
    """补全特征并拆出 expect，返回 (cases, problems)。"""
    data = load(vpath)
    keys = feature_keys()
    cases: list[dict] = []
    problems: list[str] = []

    for i, e in enumerate(data.get("entries", []), start=1):
        name = e.get("name")
        if not name:
            problems.append(f"第 {i} 条缺 name")
            continue

        feats = {k: False for k in keys}
        for k, v in (e.get("features") or {}).items():
            if k not in feats:
                problems.append(f"{name}：特征 {k!r} 不在判定树特征词典中")
                continue
            feats[k] = bool(v)

        case = {
            "name": name,
            "features": feats,
            "role": e.get("role"),
            "verdict": e.get("verdict"),
            "note": e.get("note", ""),
            "evidence": e.get("evidence", []),
        }
        expect = str(e.get("expect") or "")
        if expect.startswith("type:"):
            case["expected_type"] = expect.split(":", 1)[1]
        elif expect.startswith("gap:"):
            case["expected_gap"] = expect.split(":", 1)[1]
        elif expect:
            problems.append(f"{name}：expect={expect!r} 格式应为 type:X 或 gap:X")
        cases.append(case)

    return cases, problems


def check_quotes(vpath: Path, chapter: Path) -> list[str]:
    """逐字反查。行区间内找不到引文即报错 —— 这是防编造的主闸门。"""
    data = load(vpath)
    lines = chapter.read_text(encoding="utf-8").splitlines()
    problems: list[str] = []

    for e in data.get("entries", []):
        name = e.get("name")
        ev = e.get("evidence") or []
        if not ev:
            problems.append(f"{name}：无 evidence，任何断言都不成立")
            continue
        for j, item in enumerate(ev, start=1):
            q = (item or {}).get("quote") or ""
            s, t = item.get("line_start"), item.get("line_end")
            if not q:
                problems.append(f"{name} evidence[{j}]：缺 quote")
                continue
            if not isinstance(s, int) or not isinstance(t, int) or s > t:
                problems.append(f"{name} evidence[{j}]：行区间非法（{s}-{t}）")
                continue
            if t > len(lines):
                problems.append(f"{name} evidence[{j}]：line_end={t} 超出原文 {len(lines)} 行")
                continue
            window = "\n".join(lines[s - 1:t])
            if q not in window:
                problems.append(
                    f"{name} evidence[{j}]：引文不在 L{s}-{t} 内 —— 「{q[:40]}」"
                )
    return problems


def summary(vpath: Path) -> dict:
    data = load(vpath)
    entries = data.get("entries", [])
    out = {
        "total": len(entries),
        "by_verdict": {},
        "by_role": {},
        "by_type": {},
        "by_gap": {},
    }
    for e in entries:
        out["by_verdict"][e.get("verdict")] = out["by_verdict"].get(e.get("verdict"), 0) + 1
        out["by_role"][e.get("role")] = out["by_role"].get(e.get("role"), 0) + 1
        exp = str(e.get("expect") or "")
        if exp.startswith("type:"):
            k = exp.split(":", 1)[1]
            out["by_type"][k] = out["by_type"].get(k, 0) + 1
        elif exp.startswith("gap:"):
            k = exp.split(":", 1)[1]
            out["by_gap"][k] = out["by_gap"].get(k, 0) + 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="判定表编译与引文反查")
    ap.add_argument("verdicts")
    ap.add_argument("--jsonl", help="写出 JSONL 路径")
    ap.add_argument("--check-quotes", metavar="CHAPTER", help="反查引文的原文文件")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    vpath = Path(args.verdicts)
    if not vpath.exists():
        sys.exit(f"找不到判定表：{vpath}")

    cases, problems = expand(vpath)
    bad = 0

    if problems:
        bad += len(problems)
        print(f"[编译] {len(problems)} 项问题")
        for p in problems:
            print("  -", p)
    else:
        print(f"[编译] {len(cases)} 条，特征已补全")

    if args.jsonl:
        p = Path(args.jsonl)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            "\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n",
            encoding="utf-8",
        )
        print(f"[编译] 已写出 {p}")

    if args.check_quotes:
        ch = Path(args.check_quotes)
        if not ch.exists():
            sys.exit(f"找不到原文：{ch}")
        qp = check_quotes(vpath, ch)
        if qp:
            bad += len(qp)
            print(f"[引文] {len(qp)} 项不通过")
            for p in qp:
                print("  -", p)
        else:
            n = sum(len(e.get("evidence") or []) for e in load(vpath).get("entries", []))
            print(f"[引文] {n} 条引文全部逐字命中原文")

    if args.summary:
        s = summary(vpath)
        if args.json:
            print(json.dumps(s, ensure_ascii=False, indent=2))
        else:
            print(f"[统计] 共 {s['total']} 项")
            print("  结论：" + "，".join(f"{k} {v}" for k, v in s["by_verdict"].items()))
            print("  角色：" + "，".join(f"{k} {v}" for k, v in s["by_role"].items()))
            print("  类型：" + "，".join(f"{k} {v}" for k, v in s["by_type"].items()))
            print("  缺口：" + "，".join(f"{k} {v}" for k, v in s["by_gap"].items()))

    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
