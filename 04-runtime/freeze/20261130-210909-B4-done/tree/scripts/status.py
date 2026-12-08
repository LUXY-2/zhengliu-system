#!/usr/bin/env python3
"""状态派生：把 evidence_status 从「人写的一句话」变成「算出来的结论」。

依据：手册 §6.4（逐陈述 → 证据 → 字段 → 整卡取最低）+ 01-domain/evidence-schema.yml。
只算 evidence_status，不写 confidence（field-schema 规定 confidence 不由来源数派生，脚本只给建议值，不落盘）。

派生范围（写在 evidence-schema 里，不写死在脚本里）：
  只覆盖类型专有字段。公共元数据是记录属性，不是原书陈述；
  契约外字段（如 movability）不参与，避免用未批准的字段把状态拖下水。

用法：
    python scripts/status.py                 # 报差异（有差异退 1）
    python scripts/status.py --write         # 回写 evidence_status + status_source: derived
    python scripts/status.py --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = yaml.safe_load((ROOT / "01-domain" / "evidence-schema.yml").read_text(encoding="utf-8"))
FIELDS = yaml.safe_load((ROOT / "01-domain" / "field-schema.yml").read_text(encoding="utf-8"))
EV_DIR = ROOT / "03-knowledge" / "evidence"

ORDER = {s: i for i, s in enumerate(SCHEMA["status"]["order"])}
EMPTY = set(SCHEMA["status"]["field_state"]["empty_markers"])
DERIVED = SCHEMA["status"]["derived_fields"] or {}


def lower(a: str, b: str) -> str:
    return a if ORDER.get(a, 0) <= ORDER.get(b, 0) else b


def load_reviews(ev_dir: Path = EV_DIR) -> dict[str, dict]:
    """行级判读：每卡一个 <slug>.review.yml。返回 evidence_id → 行。"""
    out: dict[str, dict] = {}
    for p in sorted(ev_dir.glob("*/*.review.yml")):
        for r in (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("rows") or []:
            out[r["evidence_id"]] = r
    return out


def load_claims(ev_dir: Path = EV_DIR) -> dict[str, dict]:
    """陈述级判读：每卡一个 <slug>.claims.jsonl。返回 claim_id → 记录。"""
    out: dict[str, dict] = {}
    for p in sorted(ev_dir.glob("*/*.claims.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                c = json.loads(line)
                out[c["claim_id"]] = c
    return out


def load_bundles(ev_dir: Path = EV_DIR) -> dict[str, dict]:
    """组合支持：每卡一个 <slug>.bundles.yml。返回 claim_id → 组合（扁平，不再套一层）。"""
    out: dict[str, dict] = {}
    for p in sorted(ev_dir.glob("*/*.bundles.yml")):
        for b in (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("bundles") or []:
            out[b["claim_id"]] = b
    return out


def split_fm(text: str) -> tuple[dict, str, str]:
    parts = text.split("---", 2)
    return yaml.safe_load(parts[1]) or {}, parts[1], parts[2]


def parse_evidence_table(path: Path) -> list[dict]:
    """读 9 列表。表头之外的 `| evd-` 行才收，避免把说明表当证据。"""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("| evd-"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) != 9:
            raise ValueError(f"{path.name}: 证据行列数 {len(cells)} ≠ 9 → {s[:60]}")
        rows.append(dict(zip([c["key"] for c in SCHEMA["evidence"]["columns"]], cells)))
    return rows


def body_value(body: str, field: str):
    """正文表里 `| field | value | ... |` 的第二格；没有就返回 None。"""
    for line in body.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) >= 2 and cells[0] == field:
            return cells[1]
    return None


def card_state(card_path: Path, claims: dict, bundles: dict) -> dict:
    fm, _raw, body = split_fm(card_path.read_text(encoding="utf-8"))
    ku = card_path.stem
    t = fm.get("type")

    ev_path = EV_DIR / card_path.parent.name / card_path.name
    evidences = parse_evidence_table(ev_path) if ev_path.is_file() else []
    ev_group = {e["evidence_id"]: e["independence_group"] for e in evidences}

    my_claims = {cid: c for cid, c in claims.items() if c.get("ku_id") == ku}
    bm = bundles or {}
    by_field: dict[str, list[dict]] = {}
    for c in my_claims.values():
        by_field.setdefault(c["field"], []).append(c)

    spec_fields = [f["key"] for f in (FIELDS["types"].get(t or "", {}) or {}).get("fields", [])]
    field_states: dict[str, str] = {}
    reasons: dict[str, str] = {}

    for f in spec_fields:
        cs = by_field.get(f) or []
        val = fm.get(f) if fm.get(f) not in (None, "") else body_value(body, f)
        has_value = val is not None and str(val).strip() not in EMPTY

        if not cs:
            if has_value:
                field_states[f] = "unverified"
                reasons[f] = "有值无据：卡上写了值，证据表里没有对应行"
            continue

        bad = [c for c in cs if c.get("outcome") != "supported"]
        if bad:
            field_states[f] = "unverified"
            reasons[f] = "陈述未获支持：" + "、".join(f"{c['claim_id']}={c['outcome']}" for c in bad)
            continue

        bad_bundle = [
            c["claim_id"] for c in cs
            if (bm.get(c["claim_id"]) or {}).get("verdict") not in (None, "supported")
        ]
        if bad_bundle:
            field_states[f] = "unverified"
            reasons[f] = "组合判读未通过：" + "、".join(bad_bundle)
            continue

        groups = set()
        for c in cs:
            for eid in c.get("evidence_ids") or []:
                if eid in ev_group:
                    groups.add(ev_group[eid])
        if not groups:
            field_states[f] = "unverified"
            reasons[f] = "陈述未挂到任何证据行"
        elif len(groups) == 1:
            field_states[f] = "source_backed"
            reasons[f] = f"单一独立组 {sorted(groups)[0]}，封顶 source_backed"
        else:
            field_states[f] = "partially_verified"
            reasons[f] = f"{len(groups)} 个独立组合证，未人工核实"

    # 派生字段随源字段
    for dst, src in DERIVED.items():
        if dst in spec_fields and src in field_states and dst not in by_field:
            field_states[dst] = field_states[src]
            reasons[dst] = f"由 {src} 派生，不单独取证"

    if field_states:
        # 从最高档往下取最低：整卡取最低，不是取某个代表字段
        card = SCHEMA["status"]["order"][-1]
        for st in field_states.values():
            card = lower(card, st)
    else:
        reasons["_card"] = "无证据表或无可派生字段"

    outside = [k for k in ("movability", "site_ref") if fm.get(k) is not None]

    return {
        "ku": ku,
        "type": t,
        "fields_total": len(spec_fields),
        "fields_with_evidence": len([f for f in field_states if by_field.get(f)]),
        "field_states": field_states,
        "reasons": reasons,
        "derived": card,
        "current": fm.get("evidence_status"),
        "status_source": fm.get("status_source"),
        "outside_contract": outside,
        "diff": (fm.get("evidence_status") != card) or (fm.get("status_source") != "derived"),
    }


def write_back(card_path: Path, value: str) -> None:
    text = card_path.read_text(encoding="utf-8")
    fm, raw, body = split_fm(text)
    lines = raw.splitlines()
    out, seen_status, seen_source = [], False, False
    for line in lines:
        if line.startswith("evidence_status:"):
            out.append(f"evidence_status: {value}")
            seen_status = True
        elif line.startswith("status_source:"):
            out.append("status_source: derived")
            seen_source = True
        else:
            out.append(line)
    if not seen_status:
        out.append(f"evidence_status: {value}")
    if not seen_source:
        # 紧跟在 evidence_status 之后，保持可读
        for i, line in enumerate(out):
            if line.startswith("evidence_status:"):
                out.insert(i + 1, "status_source: derived")
                break
    card_path.write_text(f"---{chr(10).join(out)}{chr(10)}---{body}", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="evidence_status 派生")
    ap.add_argument("--write", action="store_true", help="回写状态（改的是派生值，不是判断）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    claims = load_claims()
    bundles = load_bundles()

    cards = sorted((ROOT / "03-knowledge" / "units").glob("*/*.md"))
    results = [card_state(p, claims, bundles) for p in cards]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(f"{'卡片':38} {'字段(有据/总)':>12} {'派生':18} {'卡上':18} 差异")
        for r in results:
            flag = "≠" if r["diff"] else "="
            print(f"{r['ku']:38} {r['fields_with_evidence']:>5}/{r['fields_total']:<6} "
                  f"{r['derived']:18} {str(r['current']):18} {flag}")
            if r["outside_contract"]:
                print(f"{'':38} 契约外字段（不参与派生）：{', '.join(r['outside_contract'])}")
        diff = [r for r in results if r["diff"]]
        print(f"\n合计 {len(results)} 张：一致 {len(results) - len(diff)}，差异 {len(diff)}")

    if args.write:
        by_name = {p.stem: p for p in cards}
        for r in results:
            if r["diff"]:
                write_back(by_name[r["ku"]], r["derived"])
        print("已回写 evidence_status 与 status_source: derived")
        return 0

    return 1 if any(r["diff"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
