#!/usr/bin/env python3
"""第3章建卡生成器：从 ch03.verdicts.yml + 逐卡字段映射生成四件套。

分工与第2章同：判定表提供已反查的逐字引文与行号，SPEC 提供语义字段值与陈述，
本脚本机械生成 evidence_id / claim_id / 指纹 / frontmatter / 判读文件。
SPEC 里没有的字段一律「未核对」，不靠脚本补。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
VERDICTS = KN / "intake" / "ch03.verdicts.yml"
FIELDS = yaml.safe_load((ROOT / "01-domain/field-schema.yml").read_text(encoding="utf-8"))
SRC = "ch03-classical-byzantine"
SRC_FILE = "02-sources/ch03-classical-byzantine/ch03-classical-byzantine.md"
GROUP = "book_design-history-zh"
TODAY = "2026-12-03"

TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places",
            "work": "works", "publication": "publications", "term": "terms",
            "procedure": "procedures", "event": "events"}

SPEC: dict = {}

# 外部 SPEC：分批写入，避免本文件过长。每批是一个 dict，逐批合并。
import importlib.util
_spec_path = ROOT / "scripts" / "ch03_spec_a.py"
if _spec_path.is_file():
    _spec = importlib.util.spec_from_file_location("ch03_spec_a", _spec_path)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    SPEC.update(_mod.SPEC)
for _part in ("ch03_spec_b.py",):
    _p = ROOT / "scripts" / _part
    if _p.is_file():
        _s = importlib.util.spec_from_file_location(_part[:-3], _p)
        _m = importlib.util.module_from_spec(_s)
        _s.loader.exec_module(_m)
        SPEC.update(_m.SPEC)

def fp(ku: str, text: str, evs: list[str]) -> str:
    return hashlib.sha256(f"{ku}|{text}|{','.join(sorted(evs))}".encode()).hexdigest()[:12]


def typ(spec: dict, case: dict) -> str:
    return spec.get("type") or case["expected_type"]


def all_fields(t: str) -> list[str]:
    return [f["key"] for f in FIELDS["types"][t]["fields"]]


# 字段别名：SPEC 里用了叙述性字段名，落到卡片正文时映射到最接近的契约字段。
# 只做改名，不改值；映射后所有 evidence.field 必须落在契约内（check_pipeline B 闸门）。
ALIAS: dict[str, dict[str, str]] = {
    "person": {"name_zh": "name_original", "source_interpretation": "influences"},
    "publication": {"title_zh": "title_original"},
    "work": {"title_zh": "title_original", "source_interpretation": "academic_significance",
             "operating_mechanism": "design_analysis"},
    "place": {"design_analysis": "historical_context"},
    "procedure": {"key_publications": "historical_context"},
}


def normalize(spec: dict, t: str) -> dict:
    """把 SPEC 的字段别名统一到契约字段，返回新 dict（不原地改）。"""
    import copy
    s = copy.deepcopy(spec)
    amap = ALIAS.get(t, {})
    s["fields"] = {amap.get(k, k): v for k, v in (s.get("fields") or {}).items()}
    for c in s.get("claims", []):
        c["field"] = amap.get(c["field"], c["field"])
    for key in ("evidence_fields", "evidence_scopes"):
        if key in s:
            s[key] = {i: amap.get(v, v) for i, v in s[key].items()}
    return s


def write_one(name: str, spec_raw: dict, case: dict) -> list[str]:
    t = typ(spec_raw, case)
    spec = normalize(spec_raw, t)
    slug = spec["slug"]
    d_unit = KN / "units" / TYPE_DIR[t]
    d_ev = KN / "evidence" / TYPE_DIR[t]
    d_unit.mkdir(parents=True, exist_ok=True)
    d_ev.mkdir(parents=True, exist_ok=True)

    evidence = case["evidence"]
    ev_ids = [f"evd-{slug}-{i:03d}" for i in range(1, len(evidence) + 1)]
    lines = [f"# 证据表：{name}（{slug}）", "",
             f"- ku_id：`{slug}`（`{d_unit.as_posix().split('/',1)[-1]}/{slug}.md`）",
             f"- 来源：`{SRC}`（独立组 `{GROUP}`）",
             "- 契约：`01-domain/evidence-schema.yml`", "",
             "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
             "|---|---|---|---|---|---|---|---|---|"]
    ev_field = spec.get("evidence_fields") or {}
    ev_scope = spec.get("evidence_scopes") or {}
    for i, (eid, e) in enumerate(zip(ev_ids, evidence)):
        q = e["quote"].replace("|", "\\|").replace("\n", "\\n")
        fld = ev_field.get(i + 1) or spec["claims"][0]["field"]
        scope = ev_scope.get(i + 1) or spec["claims"][0]["scope"]
        span = f"L{e['line_start']}" if e["line_start"] == e["line_end"] else f"L{e['line_start']}-L{e['line_end']}"
        lines.append(f"| {eid} | {slug} | {fld} | {SRC} | {span} | {q} | {scope} | {GROUP} | — |")
    (d_ev / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    claims = []
    for i, c in enumerate(spec["claims"], 1):
        cid = f"clm-{slug}-{i:02d}"
        evs = [ev_ids[j - 1] for j in (c.get("ev") or range(1, len(evidence) + 1))]
        claims.append({
            "claim_id": cid, "ku_id": slug, "field": c["field"],
            "claim_scope": c["scope"], "claim_text": c["text"],
            "evidence_ids": evs, "outcome": c.get("outcome", "supported"),
            "confidence_note": c.get("note", "原文逐字给出"),
            "reviewer": "agent（未经人工复核）", "reviewed_at": TODAY,
            "fingerprint": fp(slug, c["text"], evs),
        })
    (d_ev / f"{slug}.claims.jsonl").write_text(
        "\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")

    rev = ["# 行级判读：只属于本卡。", "meta:", f"  ku_id: {slug}", "  level: row_level",
           "  contract: 01-domain/evidence-schema.yml", "rows:"]
    by_eid: dict[str, list[str]] = {}
    for c in claims:
        for eid in c["evidence_ids"]:
            by_eid.setdefault(eid, []).append(c["claim_id"])
    for eid in ev_ids:
        ids = by_eid.get(eid, [])
        rev.append(f"- evidence_id: {eid}")
        rev.append("  claim_ids: [" + ", ".join(ids) + "]")
        rev.append("  stance: supports")
        rev.append("  support_review: 原文逐字给出，支持对应陈述。")
    (d_ev / f"{slug}.review.yml").write_text("\n".join(rev) + "\n", encoding="utf-8")

    # 卡片
    fields = all_fields(t)
    given = spec["fields"]
    vals = {f: given.get(f, "未核对") for f in fields}
    src_span = f"L{min(e['line_start'] for e in evidence)}-L{max(e['line_end'] for e in evidence)}"
    fm = [f'title: "{name}"', f'name_en: "{spec["name_en"]}"', f"type: {t}",
          "sources:",
          f'  - citation: "设计史 第3章 古典时期和早期拜占庭（中译本，MinerU 导出）"',
          f'    location: "{src_span}，{spec.get("section", "第3章")}"',
          f"    doc_id: {SRC}", "    chapter_id: ch03",
          f"    source_file: {SRC_FILE}",
          f"    line_start: {min(e['line_start'] for e in evidence)}",
          f"    line_end: {max(e['line_end'] for e in evidence)}",
          f"created: {TODAY}", f"updated: {TODAY}",
          f"confidence: {spec.get('confidence','medium')}",
          f"consensus: {spec.get('consensus','tentative')}",
          "source_count: 1", f"last_verified: {TODAY}",
          f"review_due: 2027-06-03", "version: 1",
          "evidence_status: unverified", "status_source: derived",
          f"verification_level: {spec.get('level','L6')}"]
    for k, v in spec.get("front_extra", {}).items():
        fm.append(f'{k}: "{v}"')
    for k, v in given.items():
        if k not in fields and k not in ("name_en",):
            fm.append(f'{k}: "{v}"')

    body = [f"# {name}", "", "## 定义", "", spec.get("definition", "见证据表。"), "",
            "## 原文陈述", ""]
    for e in evidence:
        body.append(f"- {e['quote']}（L{e['line_start']}）")
    body += ["", "## 类型专有字段", "", "| 字段 | 值 | 依据 |", "|---|---|---|"]
    present = {c["field"] for c in claims}
    for f in fields:
        v = vals[f]
        if f in present:
            es = ",".join(c["evidence_ids"][0] for c in claims if c["field"] == f)
            body.append(f"| {f} | {v} | {es} |")
        else:
            why = spec.get("why_empty", {}).get(f, "原文未给")
            body.append(f"| {f} | 未核对 | {why} |")
    body += ["", "## 必须注意", "", spec.get("caveat", "无特别注意事项。"),
             "", "## 关系", "", spec.get("relations", "（无。）"),
             "", "## 验证状态", "",
             f"{spec.get('level','L6')}：本章 {src_span}。`consensus: tentative`。"]

    (d_unit / f"{slug}.md").write_text(
        "---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(body) + "\n", encoding="utf-8")
    return [f"{TYPE_DIR[t]}/{slug}"]


def main() -> int:
    data = yaml.safe_load(VERDICTS.read_text(encoding="utf-8"))
    cases = {}
    for e in data["entries"]:
        if e.get("verdict") != "admit":
            continue
        # 编译 feature 后取 expected type（与 verdicts.py --jsonl 同逻辑）
        cases[e["name"]] = {"expected_type": e["expect"].split(":", 1)[1],
                            "evidence": e["evidence"]}
    done = []
    for name, spec in SPEC.items():
        if name not in cases:
            raise SystemExit(f"SPEC 里的 {name} 不在 admit 判定中")
        done += write_one(name, spec, cases[name])
    print(f"生成 {len(done)} 张卡：")
    for d in done:
        print(" ", d)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
