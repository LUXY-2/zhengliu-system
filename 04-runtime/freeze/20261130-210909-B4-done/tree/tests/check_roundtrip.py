#!/usr/bin/env python3
"""适配回环校验 —— 证明「搬键不丢值」。

做法：把原卡与草稿都拍平成 (路径, 值) 对，逐对比值。原卡有、草稿无的，即为丢失。
不做任何语义判断：只比字符串化的值是否还在。

用法：
    python tests/check_roundtrip.py --src <原始语料目录> --draft <草稿目录>
    python tests/check_roundtrip.py --src "/d/知识库/知识元分析(2)" --draft 03-knowledge/drafts

退出码：0 无丢失 / 1 有丢失
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml")

ROOT = Path(__file__).resolve().parent.parent


def split_doc(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    return (yaml.safe_load(parts[1]) or {}), parts[2]


def flatten(obj, prefix="") -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out += flatten(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += flatten(v, f"{prefix}[{i}]")
    else:
        # 值只除空白差异，不做语义归一：换行折叠是 YAML 块标量的正常行为
        out.append((prefix, " ".join(str(obj).split())))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", action="append", required=True, help="原始语料目录，可重复")
    ap.add_argument("--draft", required=True)
    args = ap.parse_args()

    drafts = list(Path(args.draft).rglob("*.md"))
    by_name = {p.name: p for p in drafts}
    total_lost = 0
    checked = 0

    for src_dir in args.src:
        for p in sorted(Path(src_dir).rglob("*.md")):
            if p.name not in by_name:
                continue
            checked += 1
            ofm, obody = split_doc(p.read_text(encoding="utf-8"))
            dfm, dbody = split_doc(by_name[p.name].read_text(encoding="utf-8"))

            opairs = flatten(ofm)
            dpairs = flatten(dfm)
            dvals = {v for _, v in dpairs}

            lost = [(k, v) for k, v in opairs if v not in dvals]
            # 正文原样附着：核对正文是否逐字保留（去首尾空白后）
            body_kept = obody.strip() in dbody

            status = "OK" if not lost and body_kept else "LOST"
            if lost or not body_kept:
                total_lost += len(lost) + (0 if body_kept else 1)
            print(
                f"[{status}] {p.name:<52} 字段值 {len(opairs) - len(lost)}/{len(opairs)}  "
                f"正文{'保留' if body_kept else '丢失'}"
            )
            for k, v in lost[:5]:
                print(f"        缺 {k} = {v[:70]}")

    print(f"\n核对 {checked} 张，丢失项 {total_lost} 项")
    return 0 if total_lost == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
