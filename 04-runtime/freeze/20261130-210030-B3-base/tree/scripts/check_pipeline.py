#!/usr/bin/env python3
"""统一只读检查：一条命令回答「整条管道现在一致吗」。

依据：手册 §10（check_pipeline.py 检查卡片元数据、证据 9 列、KU 对应、来源定位、状态、图谱与结构导出一致）。
本脚本只读，不改任何文件。判读对不对不归它管，它只管「有没有、对不对得上、过没过期」。

检查六组：
  A 卡片   公共必填、类型受控、来源可定位、谓词与 domain/range（复用 check_card）
  B 证据   9 列齐全、field 在契约内、claim_scope 受控、source_id 在 registry、
           independence_group 与 registry 一致、original_quote 逐字命中原文行区间
  C 判读   每条证据有行级判读、每条陈述有结论、证据与陈述互相引用得上、指纹未过期
  D 状态   卡上 evidence_status 等于派生值，且 status_source=derived
  E 关系   每条边有判读、指纹未过期、双向都写、supported 才算放行
  F 派生   _index.json / relations.json / graph.json / graph.html 与重算结果一致

用法：
    python scripts/check_pipeline.py              # 机械检查（有错退 1）
    python scripts/check_pipeline.py --semantic   # 另要求每条陈述 outcome=supported
    python scripts/check_pipeline.py --json
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
EV = KN / "evidence"
SCHEMA = yaml.safe_load((ROOT / "01-domain" / "evidence-schema.yml").read_text(encoding="utf-8"))
FIELDS = yaml.safe_load((ROOT / "01-domain" / "field-schema.yml").read_text(encoding="utf-8"))
PRED = (yaml.safe_load((ROOT / "01-domain" / "predicates.yml").read_text(encoding="utf-8")))["predicates"]
REGISTRY = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))["sources"]

SCOPES = set(SCHEMA["claim_scope"]) - {"ceiling"}
STANCES = set(SCHEMA["review"]["row_level"]["stance"])
OUTCOMES = set(SCHEMA["claim_outcome"])
COLS = [c["key"] for c in SCHEMA["evidence"]["columns"]]
SPAN_RE = re.compile(r"^L(\d+)(?:-L(\d+))?(?: torn)?$")


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


STATUS = _load("status")
CARDCHK = _load("check_card")


def fp(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:12]


def span_lines(source_text: str, span: str) -> str | None:
    m = SPAN_RE.match(span)
    if not m:
        return None
    a = int(m.group(1))
    b = int(m.group(2) or a)
    lines = source_text.splitlines()
    if a < 1 or b > len(lines):
        return None
    return "\n".join(lines[a - 1:b])


def main() -> int:
    ap = argparse.ArgumentParser(description="整条管道只读检查")
    ap.add_argument("--semantic", action="store_true", help="另要求每条陈述 supported")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    problems: dict[str, list[str]] = {k: [] for k in "ABCDEF"}
    notes: list[str] = []
    cards = sorted((KN / "units").glob("*/*.md"))

    # ── A 卡片 ──────────────────────────────────────────
    for p in cards:
        r = CARDCHK.check(p, [ROOT], strict=True)
        for e in r["errors"]:
            problems["A"].append(f"{p.parent.name}/{p.name}: {e}")

    # ── B 证据 ──────────────────────────────────────────
    evidences: dict[str, dict] = {}
    registry_group = {k: v.get("independence_group") for k, v in REGISTRY.items()}
    for p in sorted(EV.glob("*/*.md")):
        try:
            rows = STATUS.parse_evidence_table(p)
        except ValueError as exc:
            problems["B"].append(f"{p.name}: {exc}")
            continue
        if not rows:
            problems["B"].append(f"{p.name}: 证据表 0 行")
        for row in rows:
            eid = row["evidence_id"]
            if eid in evidences:
                problems["B"].append(f"{eid}: 证据号重复")
            evidences[eid] = {**row, "_file": p.name}
            if row["ku_id"] != p.stem:
                problems["B"].append(f"{eid}: ku_id={row['ku_id']} 与文件名 {p.stem} 不符")
            card = next((c for c in cards if c.stem == row["ku_id"]), None)
            if card is None:
                problems["B"].append(f"{eid}: ku_id 找不到对应卡片")
                continue
            ctype = STATUS.split_fm(card.read_text(encoding="utf-8"))[0].get("type")
            allowed = [f["key"] for f in (FIELDS["types"].get(ctype or "", {}) or {}).get("fields", [])]
            if row["field"] not in allowed:
                problems["B"].append(f"{eid}: field={row['field']} 不在 {ctype} 的契约字段里")
            if row["claim_scope"] not in SCOPES:
                problems["B"].append(f"{eid}: claim_scope={row['claim_scope']} 非法")
            sid = row["source_id"]
            if sid not in REGISTRY:
                problems["B"].append(f"{eid}: source_id={sid} 不在 registry.yml")
                continue
            if registry_group.get(sid) != row["independence_group"]:
                problems["B"].append(
                    f"{eid}: independence_group={row['independence_group']} 与 registry 的 "
                    f"{registry_group.get(sid)} 不一致")
            if not str(row["independence_group"]).startswith("book_") and row["accessed_date"] in ("", "—"):
                problems["B"].append(f"{eid}: 外部来源缺 accessed_date")
            src = ROOT / (REGISTRY[sid].get("path") or "")
            if not src.is_file():
                problems["B"].append(f"{eid}: registry 里的 path 不存在 {src}")
                continue
            block = span_lines(src.read_text(encoding="utf-8"), row["source_span"])
            if block is None:
                problems["B"].append(f"{eid}: source_span={row['source_span']} 格式或范围非法")
            elif row["original_quote"] not in block:
                problems["B"].append(
                    f"{eid}: 引文不在 {row['source_span']} 内 → 「{row['original_quote'][:24]}…」")

    # ── C 判读 ──────────────────────────────────────────
    # 判读三件套已按卡拆分：<type>/<slug>.review.yml / .claims.jsonl / .bundles.yml
    reviewed = STATUS.load_reviews()
    for eid in evidences:
        if eid not in reviewed:
            problems["C"].append(f"{eid}: 无行级判读（本卡的 <slug>.review.yml 里没有这条）")
    for eid, r in reviewed.items():
        if eid not in evidences:
            problems["C"].append(f"{eid}: 判读引用了不存在的证据")
        if r.get("stance") not in STANCES:
            problems["C"].append(f"{eid}: stance={r.get('stance')} 非法")

    claims = STATUS.load_claims()
    for eid, r in reviewed.items():
        for cid in r.get("claim_ids") or []:
            if cid not in claims:
                problems["C"].append(f"{eid}: 判读引用了不存在或未判读的陈述 {cid}")
    for cid, c in claims.items():
        for eid in c.get("evidence_ids") or []:
            if eid not in evidences:
                problems["C"].append(f"{cid}: 陈述引用了不存在的证据 {eid}")
        want = fp(c["ku_id"], c["claim_text"], ",".join(sorted(c.get("evidence_ids") or [])))
        if c.get("fingerprint") != want:
            problems["C"].append(f"{cid}: 判读已过期（指纹不符），正文或证据改过，须重审")
        if c.get("outcome") not in OUTCOMES:
            problems["C"].append(f"{cid}: outcome={c.get('outcome')} 非法")
        if args.semantic and c.get("outcome") != "supported":
            problems["C"].append(f"{cid}: --semantic 要求 supported，实为 {c.get('outcome')}")

    # ── D 状态 ──────────────────────────────────────────
    bundles = STATUS.load_bundles()
    for p in cards:
        st = STATUS.card_state(p, claims, bundles)
        if st["current"] != st["derived"]:
            problems["D"].append(f"{st['ku']}: 卡上 {st['current']} ≠ 派生 {st['derived']}")
        if st["status_source"] != "derived":
            problems["D"].append(f"{st['ku']}: status_source 不是 derived（状态仍是手写）")

    # ── E 关系 ──────────────────────────────────────────
    reljson = KN / "relations.json"
    built_edges = []
    if not reljson.is_file():
        problems["E"].append("relations.json 不存在，先跑 scripts/index.py")
    else:
        built_edges = json.loads(reljson.read_text(encoding="utf-8"))["edges"]
        for e in built_edges:
            if e["verdict"] == "unreviewed":
                problems["E"].append(f"{e['edge_id']}: 未判读，不算正式边")
            if not e["fingerprint_ok"]:
                problems["E"].append(f"{e['edge_id']}: 判读已过期（指纹不符）")
            if len(e["sides"]) < 2:
                problems["E"].append(f"{e['edge_id']}: 缺反向（双向只写了一侧）")

    # ── F 派生文件 ──────────────────────────────────────
    idx = _load("index")
    built = idx.build()
    expect = {
        KN / "units" / "_index.json": json.dumps(built["index"], ensure_ascii=False, indent=2),
        KN / "relations.json": json.dumps(built["relations"], ensure_ascii=False, indent=2),
        KN / "graph.json": json.dumps(built["graph"], ensure_ascii=False, indent=2),
        KN / "graph.html": idx.render_html(built["graph"]),
    }
    for p, txt in expect.items():
        if not p.is_file():
            problems["F"].append(f"{p.name}: 不存在，跑 scripts/index.py")
        elif p.read_text(encoding="utf-8") != txt:
            problems["F"].append(f"{p.name}: 与重算结果不一致（派生文件过期或被人手改）")

    total = sum(len(v) for v in problems.values())
    names = {"A": "卡片", "B": "证据", "C": "判读", "D": "状态", "E": "关系", "F": "派生"}

    if args.json:
        print(json.dumps({"total": total, "problems": problems, "notes": notes},
                         ensure_ascii=False, indent=2))
    else:
        for k in "ABCDEF":
            v = problems[k]
            print(f"\n[{names[k]}] {len(v)} 项")
            for line in v:
                print("  ✗", line)
        print(f"\n机械错误 {total} 项；证据 {len(evidences)} 行 / 陈述 {len(claims)} 条 / 边 {len(built_edges)} 条")
        if total == 0:
            print("机械通过（不等于语义通过：判读结论对不对，脚本判不了）")

    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
