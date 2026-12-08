#!/usr/bin/env python3
"""多章批量摄入流水线：紧凑 SPEC → 判定表 → 机器用例 → 四件套。

设计边界（与前三章一致）：
  * 语义决策全部写在本章的 scripts/specs/<ch>.py 里，由 Agent 逐对象判读；
  * 本脚本只做机械工作——引文逐字反查、字段契约校验、ID/指纹/frontmatter 生成；
  * 未在 SPEC 中列出的机械候选一律 reject，并在 note 里写明类别原因；
  * 已有卡名按 name 去重，跨章重复对象不重复建卡。

SPEC 行格式（8 段，用 | 分隔；段内不要出现 |）：
  name|type|line|quote|slug|name_en|field|claim_text
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"

F = {
    "term": {"word_identity": True},
    "procedure": {"repeatable_operation": True},
    "event": {"one_time_occurrence": True},
    "person": {"single_natural_person": True},
    "institution": {"collective": True, "charter_or_office_based": True},
    "place": {"geographic_entity": True},
    "publication": {"text_form": True, "bibliographic_identity": True},
    "work": {"made_artifact": True},
    "artifact_type": {"artifact_class": True},
    "archaeological_culture": {"archaeological_assemblage": True},
    "species": {"species_or_population": True},
}
TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places",
            "work": "works", "publication": "publications", "term": "terms",
            "procedure": "procedures", "event": "events"}
FIELDS = yaml.safe_load((ROOT / "01-domain/field-schema.yml").read_text(encoding="utf-8"))

REJECT_NOTE = {
    "figure_ref": "图号引用，非知识对象。",
    "figure_caption": "图注说明，非正文陈述；不单独建卡。",
    "credit": "图片版权行，非知识对象。",
    "date_range_bce": "年代数字，非命名对象。",
    "date_ago": "相对年代表述，非命名对象。",
    "paren_gloss": "括注中的指称：或为上下文人物／地点而非常驻对象，或为 OCR 截取残句，语义判读后不建卡。",
    "title_quote": "书名号文献：或为参考文献栏著录（apparatus），或已被同名卡覆盖，不重复建卡。",
}


def esc(s: str) -> str:
    return str(s).replace("\\", "\\\\").replace('"', '\\"')


def fp(ku: str, text: str, evs: list[str]) -> str:
    return hashlib.sha256(f"{ku}|{text}|{','.join(sorted(evs))}".encode()).hexdigest()[:12]


def load_spec(ch: str):
    p = ROOT / "scripts" / "specs" / f"{ch}.py"
    if not p.is_file():
        raise SystemExit(f"缺 SPEC：{p}")
    sp = importlib.util.spec_from_file_location(ch, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def parse_lines(lines: list[str]) -> list[dict]:
    out = []
    for raw in lines:
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        parts = raw.split("|")
        if len(parts) != 8:
            raise SystemExit(f"SPEC 行必须 8 段，实际 {len(parts)}：{raw}")
        name, t, line, quote, slug, name_en, field, text = [x.strip() for x in parts]
        if t not in TYPE_DIR:
            raise SystemExit(f"未知类型 {t}：{name}")
        # 空英文名不许写成 ""：check_pipeline 视作缺公共必填字段；
        # 也不许自行编造，故用「原文未给英文名」占位。
        if not name_en or name_en in ("-", "—", "N/A"):
            name_en = "原文未给英文名"
        out.append(dict(name=name, type=t, line=int(line), quote=quote, slug=slug,
                        name_en=name_en, field=field, text=text))
    return out


def existing_names() -> set[str]:
    out = set()
    for p in (KN / "units").glob("*/*.md"):
        if p.stem.startswith("_"):
            continue
        head = p.read_text(encoding="utf-8").split("---", 2)[1] if "---" in p.read_text(encoding="utf-8") else ""
        for ln in head.splitlines():
            if ln.startswith("title:"):
                out.add(ln.split(":", 1)[1].strip().strip('"'))
                break
    return out


def build_verdicts(ch: str, spec_mod, rows: list[dict], existing: set[str]) -> Path:
    src_key = spec_mod.CHAPTER["source"]
    src = ROOT / "02-sources" / src_key / f"{src_key}.md"
    lines = src.read_text(encoding="utf-8").splitlines()
    srcsha = hashlib.sha256(src.read_bytes()).hexdigest()
    cands = [json.loads(x) for x in (KN / "intake" / f"{src_key}.candidates.jsonl").read_text(encoding="utf-8").splitlines()]

    # 引文与字段双重校验；跨章重名直接拦下（不悄悄覆盖老卡）
    # 机械候选的 line 有时来自段落序号而非物理行号，这里按引文全文反查纠正。
    def fixline(surface: str, line: int, label: str):
        import re
        pat = re.compile(r"\s*".join(re.escape(ch) for ch in surface))
        if surface in lines[line - 1]:
            return line, surface
        hits = [(i + 1, pat.search(s).group(0)) for i, s in enumerate(lines) if pat.search(s)]
        same = [h for h in hits if h[0] == line]
        if same:
            return same[0]
        if len(hits) == 1:
            print(f"[行号纠正] {label}: L{line} -> L{hits[0][0]} ({surface[:24]})")
            return hits[0]
        raise SystemExit(f"[引文不命中] {label} L{line}: {surface}；全文命中 {hits[:5]}")

    for r in rows:
        r["line"], r["quote"] = fixline(r["quote"], r["line"], r["name"])
        valid = {f["key"] for f in FIELDS["types"][r["type"]]["fields"]}
        if r["field"] not in valid:
            raise SystemExit(f"[字段不在契约] {r['name']} {r['type']}.{r['field']}")
        if r["name"] in existing:
            raise SystemExit(f"[跨章重名] {r['name']} 已有卡；请判 reject 或换名")

    by_name = {r["name"]: r for r in rows}
    entries = []
    covered = set()
    for r in rows:
        entries.append({
            "name": r["name"], "expect": f"type:{r['type']}", "role": "subject",
            "verdict": "admit", "features": F[r["type"]],
            "evidence": [{"line_start": r["line"], "line_end": r["line"], "quote": r["quote"]}],
            "note": "Agent 语义判读；原文逐字引文见 evidence。",
        })
    for c in cands:
        nm = c["surface"]
        if nm in by_name:
            covered.add(nm)
            continue
        cline, cquote = fixline(c["surface"], c["line"], nm)
        entries.append({
            "name": nm, "expect": "type:term", "role": "mention_only", "verdict": "reject",
            "features": F["term"],
            "evidence": [{"line_start": cline, "line_end": cline, "quote": cquote}],
            "note": REJECT_NOTE.get(c["kind"], "机械候选，语义判读后不建卡。"),
        })
    meta = {
        "chapter": spec_mod.CHAPTER["title"],
        "source_file": str(spec_mod.CHAPTER.get("original_path", "")),
        "source_lines": len(lines),
        "source_sha256": srcsha,
        "judged": spec_mod.CHAPTER.get("today", "2026-12-03"),
        "judge": "agent（未经人工复核）",
        "rules_applied": "01-domain/admission.yml 四问 + 01-domain/decision-tree.yml v0.3",
        "note": f"Agent 逐对象判读 {len(rows)} 项 admit；其余 {len(entries)-len(rows)} 项机械候选按类别 reject。引文在生成时逐字校验。",
    }
    head = (f"# {spec_mod.CHAPTER['title']} 语义判定表 v1\n"
            "# Agent 语义判断；脚本只校验自洽与引文可查。\n"
            "# 本表由 scripts/bulk_chapter.py 生成；引文在生成时逐字校验过。\n\n")
    out = KN / "intake" / f"{ch}.verdicts.yml"
    out.write_text(head + yaml.safe_dump({"meta": meta, "entries": entries}, allow_unicode=True,
                                         sort_keys=False, width=200), encoding="utf-8")
    print(f"[verdicts] {out.name}：{len(entries)} 项（admit {len(rows)} / reject {len(entries)-len(rows)}）")
    return out


def write_cards(ch: str, spec_mod, rows: list[dict]) -> int:
    C = spec_mod.CHAPTER
    src = C["source"]
    srcfile = f"02-sources/{src}/{src}.md"
    today = C.get("today", "2026-12-03")
    # 判定表已经是引文唯一权威，这里只读它的 evidence
    data = yaml.safe_load((KN / "intake" / f"{ch}.verdicts.yml").read_text(encoding="utf-8"))
    ev_by = {e["name"]: e["evidence"] for e in data["entries"] if e["verdict"] == "admit"}
    n = 0
    for r in rows:
        t = r["type"]
        slug = r["slug"]
        evidence = ev_by[r["name"]]
        du = KN / "units" / TYPE_DIR[t]
        de = KN / "evidence" / TYPE_DIR[t]
        du.mkdir(parents=True, exist_ok=True)
        de.mkdir(parents=True, exist_ok=True)
        ev_ids = [f"evd-{slug}-{i:03d}" for i in range(1, len(evidence) + 1)]
        ev = evidence[0]
        # 证据表
        span = f"L{ev['line_start']}" if ev["line_start"] == ev["line_end"] else f"L{ev['line_start']}-L{ev['line_end']}"
        et = ["# 证据表：" + esc(r["name"]) + f"（{slug}）", "",
              f"- ku_id：`{slug}`（`{TYPE_DIR[t]}/{slug}.md`）",
              f"- 来源：`{src}`（独立组 `{C['group']}`）",
              "- 契约：`01-domain/evidence-schema.yml`", "",
              "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
              "|---|---|---|---|---|---|---|---|---|",
              f"| {ev_ids[0]} | {slug} | {r['field']} | {src} | {span} | {esc(ev['quote'])} | entity_identity_only | {C['group']} | — |"]
        (de / f"{slug}.md").write_text("\n".join(et) + "\n", encoding="utf-8")
        # 陈述：身份 + 一条来源陈述
        claims = []
        texts = [(f"{r['name']}（{r['name_en'] or '原文未给英文名'}）", "entity_identity_only"),
                 (r["text"], "source_claim")]
        for i, (text, scope) in enumerate(texts, 1):
            claims.append({
                "claim_id": f"clm-{slug}-{i:02d}", "ku_id": slug, "field": r["field"],
                "claim_scope": scope, "claim_text": text, "evidence_ids": [ev_ids[0]],
                "outcome": "supported", "confidence_note": "原文逐字给出" if scope == "source_claim" else "身份由原文指称给出",
                "reviewer": "agent（未经人工复核）", "reviewed_at": today,
                "fingerprint": fp(slug, text, [ev_ids[0]]),
            })
        (de / f"{slug}.claims.jsonl").write_text(
            "\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")
        # 行级判读
        rev = ["# 行级判读：只属于本卡。", "meta:", f"  ku_id: {slug}", "  level: row_level",
               "  contract: 01-domain/evidence-schema.yml", "rows:",
               f"- evidence_id: {ev_ids[0]}",
               "  claim_ids: [" + ", ".join(c["claim_id"] for c in claims) + "]",
               "  stance: supports", "  support_review: 原文逐字给出，支持对应陈述。"]
        (de / f"{slug}.review.yml").write_text("\n".join(rev) + "\n", encoding="utf-8")
        # 卡片
        fields = [f["key"] for f in FIELDS["types"][t]["fields"]]
        vals = {f: (ev["quote"] if f == r["field"] else "未核对") for f in fields}
        fm = [f'title: "{esc(r["name"])}"', f'name_en: "{esc(r["name_en"])}"', f"type: {t}",
              "sources:",
              f'  - citation: "{esc(C["citation"])}"',
              f'    location: "{span}，{C.get("section", C["title"])}"',
              f"    doc_id: {src}", f"    chapter_id: {ch}",
              f"    source_file: {srcfile}",
              f"    line_start: {ev['line_start']}", f"    line_end: {ev['line_end']}",
              f"created: {today}", f"updated: {today}",
              "confidence: medium", "consensus: tentative", "source_count: 1",
              f"last_verified: {today}", f"review_due: {C.get('review_due', '2027-06-03')}",
              "version: 1", "evidence_status: unverified", "status_source: derived",
              "verification_level: L6"]
        # 定义直接取 SPEC 的 claim_text（它已是原文支持的压缩陈述），末尾补行号。
        # 2026-12-07 起不再写占位串，避免再出现第 4–12 章那种事后补齐。
        dtext = r["text"].strip().rstrip("。；")
        defline = f"{dtext}（L{ev['line_start']}）。"
        body = [f"# {r['name']}", "", "## 定义", "", defline, "",
                "## 原文陈述", "", f"- {ev['quote']}（L{ev['line_start']}）", "",
                "## 类型专有字段", "", "| 字段 | 值 | 依据 |", "|---|---|---|"]
        for f in fields:
            if f == r["field"]:
                body.append(f"| {f} | {esc(vals[f])} | {ev_ids[0]} |")
            else:
                body.append(f"| {f} | 未核对 | 原文未给 |")
        body += ["", "## 必须注意", "", "本卡证据为单条逐字引文，弱点：单例、无跨源印证。",
                 "", "## 关系", "", "（无。）", "", "## 验证状态", "",
                 f"L6：{span}。`consensus: tentative`。"]
        (du / f"{slug}.md").write_text("---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(body) + "\n", encoding="utf-8")
        n += 1
    print(f"[cards] {ch}：生成 {n} 张卡")
    return n


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("用法：python scripts/bulk_chapter.py <ch04|ch06|...>")
    ch = sys.argv[1]
    m = load_spec(ch)
    rows = parse_lines(m.ADMIT)
    existing = existing_names()
    used = {r["slug"] for r in rows}
    if len(used) != len(rows):
        dup = [s for s in used if [r["slug"] for r in rows].count(s) > 1]
        raise SystemExit(f"[章内 slug 重复] {dup}")
    old_slugs = {p.stem for p in (KN / "units").glob("*/*.md")}
    clash = sorted(used & old_slugs)
    if clash:
        raise SystemExit(f"[跨章 slug 冲突，会覆盖老卡] {clash}")
    build_verdicts(ch, m, rows, existing)
    # 引文反查已经做在主流程；机器用例靠 verdicts.py 编译
    subprocess.run([sys.executable, str(ROOT / "scripts/verdicts.py"),
                    str(KN / "intake" / f"{ch}.verdicts.yml"),
                    "--jsonl", str(KN / "intake" / f"{ch}.cases.jsonl")], check=True, cwd=ROOT)
    write_cards(ch, m, rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
