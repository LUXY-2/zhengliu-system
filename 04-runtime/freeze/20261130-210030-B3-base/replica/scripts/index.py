#!/usr/bin/env python3
"""派生索引：单元索引、关系边集、图谱、图谱页。全部由卡片与判读文件算出，不许手改。

依据：手册 §9（索引与图谱是派生文件）+ §7.2（双向都写、机器去重存一条边）。

去重规则：谓词表里 direction=inverse 的边，换算成正向后再比。
  louis-leakey --discovered_at--> olduvai-gorge
  olduvai-gorge --discovery_site_of--> louis-leakey
  这两条是同一条边，机器只存一条，但两侧都必须写（缺一侧报「缺反向」）。

产物：
  03-knowledge/units/_index.json   卡片索引（类型、状态、证据行数、出边数）
  03-knowledge/relations.json      去重后的边集 + 判读结论
  03-knowledge/graph.json          节点与边，给可视化和下游读
  03-knowledge/graph.html          图谱页（离线可开）

用法：
    python scripts/index.py            # 重建
    python scripts/index.py --check    # 只比对是否过期（退 1 表示过期）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
PRED = (yaml.safe_load((ROOT / "01-domain" / "predicates.yml").read_text(encoding="utf-8")) or {})[
    "predicates"
]


def split_fm(text: str) -> tuple[dict, str]:
    return yaml.safe_load(text.split("---", 2)[1]) or {}, text.split("---", 2)[2]


def count_evidence(ku: str, type_dir: str) -> int:
    p = KN / "evidence" / type_dir / f"{ku}.md"
    if not p.is_file():
        return 0
    return sum(1 for l in p.read_text(encoding="utf-8").splitlines() if l.strip().startswith("| evd-"))


def load_cards() -> list[dict]:
    out = []
    for p in sorted((KN / "units").glob("*/*.md")):
        fm, _ = split_fm(p.read_text(encoding="utf-8"))
        out.append({
            "ku": p.stem,
            "type": fm.get("type"),
            "type_dir": p.parent.name,
            "title": fm.get("title"),
            "sub_type": fm.get("sub_type"),
            "path": str(p.relative_to(ROOT)).replace("\\", "/"),
            "status": fm.get("evidence_status"),
            "status_source": fm.get("status_source"),
            "evidence_rows": count_evidence(p.stem, p.parent.name),
            "relations": fm.get("relations") or [],
        })
    return out


def build() -> dict:
    cards = load_cards()
    reviews = {}
    dup_reviews: list[str] = []
    rp = KN / "evidence" / "_relation_reviews.jsonl"
    if rp.is_file():
        for line in rp.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                # 关系判读是全局文件（边天然跨卡）。全局就必须防重复写：同一 edge_id 两条记录
                # 谁在后面谁生效，另一条静默消失 —— 这与「整文件重写抹掉别卡判读」是同一类事故。
                if r["edge_id"] in reviews:
                    dup_reviews.append(r["edge_id"])
                reviews[r["edge_id"]] = r

    edges: dict[str, dict] = {}
    missing_back: list[str] = []

    for c in cards:
        for rel in c["relations"]:
            pred = rel.get("relation_type")
            spec = PRED.get(pred) or {}
            subj, obj = c["ku"], Path(str(rel.get("target"))).stem
            if spec.get("direction") == "inverse":
                fwd = spec.get("inverse")
                key_subj, key_obj, key_pred = obj, subj, fwd
            else:
                key_subj, key_obj, key_pred = subj, obj, pred
            edge_id = f"{key_subj}--{key_pred}--{key_obj}"
            e = edges.setdefault(edge_id, {
                "edge_id": edge_id,
                "subject": key_subj,
                "predicate": key_pred,
                "object": key_obj,
                "sides": [],
            })
            e["sides"].append({"ku": subj, "predicate": pred})
            note = rel.get("note")
            # 断言指纹只取正向那一侧的 note：反向卡的措辞是回边说明，改它不该让判读失效
            if spec.get("direction") != "inverse":
                e["note"] = note
                e["fingerprint"] = hashlib.sha256(
                    f"{key_subj}|{key_pred}|{key_obj}|{note}".encode()).hexdigest()[:12]
            else:
                e["back_note"] = note

    for eid, e in edges.items():
        r = reviews.get(eid)
        if not r:
            e["verdict"] = "unreviewed"
            e["fingerprint_ok"] = False
        else:
            e["verdict"] = r.get("verdict")
            e["reviewed"] = bool(r.get("reviewed"))
            e["fingerprint_ok"] = r.get("fingerprint") == e["fingerprint"]
            e["basis"] = r.get("basis")
            if r.get("reason"):
                e["reason"] = r["reason"]
        if len(e["sides"]) < 2:
            missing_back.append(eid)

    types: dict[str, int] = {}
    for c in cards:
        types[c["type"]] = types.get(c["type"], 0) + 1

    index = {
        "generated": date.today().isoformat(),
        "count": len(cards),
        "by_type": types,
        "units": [{k: v for k, v in c.items() if k != "relations"} | {"out_edges": len(c["relations"])}
                  for c in cards],
    }
    relations = {
        "generated": date.today().isoformat(),
        "count": len(edges),
        "by_verdict": {
            v: len([e for e in edges.values() if e["verdict"] == v])
            for v in ("supported", "pending", "rejected", "unreviewed")
        },
        "missing_reverse": missing_back,
        "duplicate_reviews": dup_reviews,
        "edges": sorted(edges.values(), key=lambda e: e["edge_id"]),
    }
    graph = {
        "generated": date.today().isoformat(),
        "nodes": [{"id": c["ku"], "type": c["type"], "title": c["title"],
                   "status": c["status"]} for c in cards],
        "links": [{"source": e["subject"], "target": e["object"], "predicate": e["predicate"],
                   "verdict": e["verdict"]} for e in edges.values()],
    }
    return {"index": index, "relations": relations, "graph": graph, "cards": cards}


def render_html(graph: dict) -> str:
    nodes = graph["nodes"]
    links = graph["links"]
    color = {"supported": "#b4232c", "pending": "#b07d18", "rejected": "#666",
             "unreviewed": "#999"}
    rows = []
    for l in sorted(links, key=lambda x: (x["verdict"] != "supported", x["source"])):
        rows.append(
            f'<tr><td>{l["source"]}</td><td class="p">{l["predicate"]}</td>'
            f'<td>{l["target"]}</td><td style="color:{color.get(l["verdict"], "#333")}">'
            f'{l["verdict"]}</td></tr>'
        )
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>知识图谱（{len(nodes)} 卡 / {len(links)} 边）</title>
<style>
 body{{font:15px/1.7 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:#222;background:#fff;
      max-width:900px;margin:40px auto;padding:0 24px}}
 h1{{font-size:20px;font-weight:600;margin:0 0 4px}}
 .meta{{color:#666;font-size:13px;margin-bottom:24px}}
 table{{border-collapse:collapse;width:100%;font-size:14px}}
 th,td{{text-align:left;padding:7px 10px;border-bottom:1px solid #eee}}
 th{{font-weight:600;color:#555;font-size:13px;border-bottom:1px solid #ddd}}
 td.p{{color:#1a5c8a;font-family:ui-monospace,Consolas,monospace;font-size:13px}}
 .note{{margin-top:20px;font-size:12.5px;color:#777}}
</style></head><body>
<h1>知识图谱</h1>
<div class="meta">生成于 {graph['generated']}　节点 {len(nodes)}　边 {len(links)}　
由 <code>scripts/index.py</code> 派生，勿手改</div>
<table><thead><tr><th>主体</th><th>谓词</th><th>客体</th><th>判读</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<div class="note">判读颜色：supported=放行（红，符合中文语境的强调色）／pending=证据不足待决／
rejected=否决／unreviewed=未经判读。未判读的边不算正式边。</div>
</body></html>
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="派生索引与图谱")
    ap.add_argument("--check", action="store_true", help="只比对是否过期")
    args = ap.parse_args()

    built = build()
    files = {
        KN / "units" / "_index.json": json.dumps(built["index"], ensure_ascii=False, indent=2),
        KN / "relations.json": json.dumps(built["relations"], ensure_ascii=False, indent=2),
        KN / "graph.json": json.dumps(built["graph"], ensure_ascii=False, indent=2),
        KN / "graph.html": render_html(built["graph"]),
    }

    if args.check:
        stale = [p for p, txt in files.items()
                 if not p.is_file() or p.read_text(encoding="utf-8") != txt]
        for p in stale:
            print(f"[过期] {p.relative_to(ROOT)}")
        dup = built["relations"]["duplicate_reviews"]
        if dup:
            print(f"[重复] 关系判读里同一 edge_id 写了多条：{dup}")
        print(f"\n{len(files)} 个派生文件：最新 {len(files) - len(stale)}，过期 {len(stale)}")
        return 1 if (stale or dup) else 0

    for p, txt in files.items():
        p.write_text(txt, encoding="utf-8")
        print(f"[写出] {p.relative_to(ROOT)}")

    r = built["relations"]
    print(f"\n卡片 {built['index']['count']} 张（{built['index']['by_type']}）")
    print(f"边 {r['count']} 条：{r['by_verdict']}")
    if r["missing_reverse"]:
        print(f"缺反向（双向只写了一侧）：{r['missing_reverse']}")
    bad = [e["edge_id"] for e in r["edges"] if not e["fingerprint_ok"]]
    if bad:
        print(f"指纹不匹配（判读已过期）：{bad}")
    if r["duplicate_reviews"]:
        print(f"关系判读重复（同一 edge_id 多条，只留了最后一条）：{r['duplicate_reviews']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
