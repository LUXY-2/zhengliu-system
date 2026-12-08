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
    parts = text.split("---", 2)
    try:
        return yaml.safe_load(parts[1]) or {}, parts[2]
    except Exception as exc:  # noqa: BLE001
        # 反例来自实际踩过的坑：`name_en: The Visual Arts: A History` 漏引号，
        # 抛的是 ScannerError，且信息里没有文件名，看起来像整库坏掉。
        raise ValueError(
            f"frontmatter 无法解析（{type(exc).__name__}: {str(exc).splitlines()[0]}）；"
            f"常见原因是值里含英文冒号却没加引号"
        ) from exc


def count_evidence(ku: str, type_dir: str) -> int:
    p = KN / "evidence" / type_dir / f"{ku}.md"
    if not p.is_file():
        return 0
    return sum(1 for l in p.read_text(encoding="utf-8").splitlines() if l.strip().startswith("| evd-"))


def load_cards() -> list[dict]:
    out = []
    for p in sorted((KN / "units").glob("*/*.md")):
        try:
            fm, _ = split_fm(p.read_text(encoding="utf-8"))
        except ValueError as exc:
            raise SystemExit(f"✗ {p.relative_to(ROOT)}: {exc}") from exc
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
                   "status": c["status"], "path": c["path"]} for c in cards],
        "links": [{"source": e["subject"], "target": e["object"], "predicate": e["predicate"],
                   "verdict": e["verdict"]} for e in edges.values()],
    }
    return {"index": index, "relations": relations, "graph": graph, "cards": cards}


def render_html(graph: dict) -> str:
    nodes = graph["nodes"]
    links = graph["links"]
    data = json.dumps({"nodes": nodes, "links": links}, ensure_ascii=False)

    type_zh = {"person": "人物", "institution": "机构", "place": "地点", "work": "作品",
               "publication": "出版物", "term": "术语", "procedure": "工序", "event": "事件"}
    counts: dict[str, int] = {}
    for n in nodes:
        counts[n["type"]] = counts.get(n["type"], 0) + 1
    legend = "".join(
        f'<span class="lg"><i class="dot" style="--c:var(--{t})"></i>{type_zh.get(t, t)}'
        f'<em>{counts[t]}</em></span>'
        for t in ("person", "institution", "place", "work", "publication", "term", "procedure", "event")
        if t in counts
    )

    tbl = "".join(
        f'<tr><td>{l["source"]}</td><td class="p">{l["predicate"]}</td>'
        f'<td>{l["target"]}</td><td class="v {l["verdict"]}">{l["verdict"]}</td></tr>'
        for l in sorted(links, key=lambda x: (x["verdict"] != "supported", x["source"]))
    )

    css = """
:root{color-scheme:light;--surface:#fff;--page:#f9f9f9;--ink:#191919;--ink2:#666;
 --grid:#e7e7e7;--border:rgba(11,11,11,.10);
 --person:#257de0;--institution:#f47230;--place:#00b894;--work:#f2a600;
 --publication:#ee7fac;--term:#008a17;--procedure:#6a4ce2;--event:#ec4647;
 --good:#0aac23;--warning:#b07d18;--critical:#dc3c3d;--unreviewed:#9c9c9c}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--surface:#191919;--page:#0b0b0b;
 --ink:#efefef;--ink2:#9c9c9c;--grid:#303030;--border:rgba(255,255,255,.10);
 --person:#338ced;--institution:#e76624;--place:#00a888;--work:#d28e05;
 --publication:#e24d8b;--term:#0aac23;--procedure:#9887ef;--event:#eb6263;
 --good:#0aac23;--warning:#fbb315;--critical:#eb6263;--unreviewed:#9c9c9c}}
*{box-sizing:border-box}
body{font:14px/1.6 system-ui,-apple-system,"Segoe UI","Microsoft YaHei",sans-serif;
 color:var(--ink);background:var(--page);margin:0;padding:28px 24px 48px}
.wrap{max-width:1040px;margin:0 auto}
h1{font-size:20px;font-weight:650;margin:0 0 4px}
.meta{color:var(--ink2);font-size:13px;margin-bottom:18px}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;margin-bottom:14px;font-size:13px}
.lg{display:inline-flex;align-items:center;gap:6px;color:var(--ink)}
.lg em{font-style:normal;color:var(--ink2);font-size:12px}
.dot{width:11px;height:11px;border-radius:50%;background:var(--c);display:inline-block}
svg{width:100%;aspect-ratio:960/620;height:auto;background:var(--surface);border:1px solid var(--grid);
 border-radius:8px;display:block}
svg{cursor:grab}
svg:active{cursor:grabbing}
svg .edge{fill:none;stroke-opacity:.6;stroke-width:1.6;transition:opacity .15s}
svg .edge.pending{stroke-dasharray:5 4}
svg .edge-label{fill:var(--ink2);font-size:11px;paint-order:stroke;stroke:var(--surface);stroke-width:3px}
svg .node{stroke:var(--surface);stroke-width:1.5;cursor:pointer;transition:opacity .15s}
svg .node.isolated{stroke-opacity:.4}
svg .label{fill:var(--ink);font-size:11px;pointer-events:none;paint-order:stroke;stroke:var(--surface);stroke-width:3px}
svg .dim{opacity:.13}
svg .hl{stroke-width:3.5}
svg .tree{fill:none;stroke:var(--ink2);stroke-opacity:.35;stroke-width:1.3}
svg .rel{fill:none;stroke-width:1.8;stroke-opacity:.7}
svg .rel.pending{stroke-dasharray:5 4}
svg .node.root{stroke:var(--surface);stroke-width:2}
svg .rootl{fill:var(--surface);font-weight:600}
.tip{position:fixed;z-index:9;max-width:280px;background:var(--surface);border:1px solid var(--border);
 border-radius:8px;padding:8px 10px;font-size:12.5px;box-shadow:0 4px 16px rgba(0,0,0,.12);
 pointer-events:none}
.tip b{font-size:13px}
.tip .t{color:var(--ink2);font-size:11.5px}
.tbl{margin-top:26px}
.tbl h2{font-size:15px;font-weight:600;margin:0 0 8px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--grid)}
th{color:var(--ink2);font-weight:600;font-size:12.5px}
td.p{color:#1a5c8a;font-family:ui-monospace,Consolas,monospace}
td.v.supported{color:var(--good);font-weight:600}
td.v.pending{color:var(--warning);font-weight:600}
td.v.rejected{color:var(--critical);font-weight:600}
td.v.unreviewed{color:var(--unreviewed)}
.note{margin-top:12px;font-size:12px;color:var(--ink2)}
"""

    js = """
const NS = 'http://www.w3.org/2000/svg';
const G = GRAPH_DATA, W = 1000, H = 720, CX = W/2, CY = H/2;
const byId = {}; G.nodes.forEach(n => byId[n.id] = n);
const es = G.links.map(l => ({...l, source: byId[l.source], target: byId[l.target]}));
const TYPE = {person:'--person',institution:'--institution',place:'--place',work:'--work',
 publication:'--publication',term:'--term',procedure:'--procedure',event:'--event'};
const V = {supported:'--good',pending:'--warning',rejected:'--critical',unreviewed:'--unreviewed'};
const TZH = {person:'人物',institution:'机构',place:'地点',work:'作品',publication:'出版物',term:'术语',procedure:'工序'};
const ORDER = ['person','institution','place','work','publication','term','procedure'];
const byType = {}; G.nodes.forEach(n => (byType[n.type] = byType[n.type] || []).push(n));
const pos = {}, typeA = {};
ORDER.forEach((t, i) => typeA[t] = -Math.PI/2 + (i + .5) * (2*Math.PI/ORDER.length));
ORDER.forEach(t => {
  const a = typeA[t];
  pos['type:'+t] = {x: CX + Math.cos(a)*120, y: CY + Math.sin(a)*120};
  const cards = byType[t] || [], spread = (2*Math.PI/ORDER.length)*.94, per = 11;
  cards.forEach((c, j) => {
    const ring = Math.floor(j/per), idx = j%per;
    const nIn = Math.min(cards.length - ring*per, per);
    const aa = a + (nIn === 1 ? 0 : (idx/(nIn-1) - .5) * spread);
    const r = 235 + ring*105;
    pos[c.id] = {x: CX + Math.cos(aa)*r, y: CY + Math.sin(aa)*r};
  });
});
function curv(x1,y1,x2,y2){
  const mx=(x1+x2)/2, my=(y1+y2)/2, dx=x2-x1, dy=y2-y1, d=Math.sqrt(dx*dx+dy*dy)||1;
  const nx=-dy/d, ny=dx/d, cv=Math.min(24, d*.12);
  return {cx:mx+nx*cv, cy:my+ny*cv};
}
const svg = document.getElementById('g');
svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
const defs = document.createElementNS(NS, 'defs');
['supported','pending','rejected','unreviewed'].forEach(v => {
  const m = document.createElementNS(NS, 'marker');
  m.setAttribute('id','arr-'+v); m.setAttribute('viewBox','0 0 10 10');
  m.setAttribute('refX','9'); m.setAttribute('refY','5');
  m.setAttribute('markerWidth','5'); m.setAttribute('markerHeight','5');
  m.setAttribute('orient','auto');
  const p = document.createElementNS(NS,'path');
  p.setAttribute('d','M0,0 L10,5 L0,10 z');
  p.setAttribute('fill', `var(${V[v]||'--unreviewed'})`);
  m.appendChild(p); defs.appendChild(m);
});
svg.appendChild(defs);
const tip = document.getElementById('tip');
ORDER.forEach(t => {
  const tp = pos['type:'+t];
  const k = curv(CX, CY, tp.x, tp.y);
  const p = document.createElementNS(NS,'path');
  p.setAttribute('class','tree');
  p.setAttribute('d', `M${CX},${CY} Q${k.cx},${k.cy} ${tp.x},${tp.y}`);
  svg.appendChild(p);
  (byType[t]||[]).forEach(c => {
    const cp = pos[c.id];
    const k2 = curv(tp.x, tp.y, cp.x, cp.y);
    const p2 = document.createElementNS(NS,'path');
    p2.setAttribute('class','tree');
    p2.setAttribute('d', `M${tp.x},${tp.y} Q${k2.cx},${k2.cy} ${cp.x},${cp.y}`);
    svg.appendChild(p2);
  });
});
es.forEach(l => {
  const a = pos[l.source.id], b = pos[l.target.id]; if(!a||!b) return;
  const k = curv(a.x, a.y, b.x, b.y);
  const p = document.createElementNS(NS,'path');
  p.setAttribute('class','rel '+l.verdict);
  p.setAttribute('d', `M${a.x},${a.y} Q${k.cx},${k.cy} ${b.x},${b.y}`);
  p.setAttribute('stroke', `var(${V[l.verdict]||'--unreviewed'})`);
  p.setAttribute('marker-end', `url(#arr-${l.verdict})`);
  svg.appendChild(p);
  const t = document.createElementNS(NS,'text');
  t.setAttribute('class','edge-label');
  t.setAttribute('x', k.cx); t.setAttribute('y', k.cy);
  t.setAttribute('text-anchor','middle'); t.textContent = l.predicate;
  svg.appendChild(t);
});
const rg = document.createElementNS(NS,'g'); rg.setAttribute('transform',`translate(${CX},${CY})`);
const rc = document.createElementNS(NS,'circle'); rc.setAttribute('r',22); rc.setAttribute('class','node root'); rc.setAttribute('fill','var(--ink)'); rg.appendChild(rc);
const rt = document.createElementNS(NS,'text'); rt.setAttribute('class','label rootl'); rt.setAttribute('y',5); rt.setAttribute('text-anchor','middle'); rt.textContent = '第1章·史前时代'; rg.appendChild(rt);
svg.appendChild(rg);
ORDER.forEach(t => {
  const p = pos['type:'+t];
  const g = document.createElementNS(NS,'g'); g.setAttribute('transform',`translate(${p.x},${p.y})`);
  const c = document.createElementNS(NS,'circle'); c.setAttribute('r',11); c.setAttribute('fill',`var(${TYPE[t]||'--event'})`); g.appendChild(c);
  const tx = document.createElementNS(NS,'text'); tx.setAttribute('class','label'); tx.setAttribute('x',16); tx.setAttribute('y',4); tx.textContent = TZH[t]; g.appendChild(tx);
  svg.appendChild(g);
});
G.nodes.forEach(n => {
  const p = pos[n.id];
  const g = document.createElementNS(NS,'g'); g.setAttribute('transform',`translate(${p.x},${p.y})`);
  const c = document.createElementNS(NS,'circle'); c.setAttribute('r',5); c.setAttribute('class','node'); c.setAttribute('fill',`var(${TYPE[n.type]||'--event'})`);
  c.addEventListener('mousemove', e => {
    tip.hidden = false;
    tip.innerHTML = `<b>${n.title}</b><br><span class="t">${n.type} · ${n.status}</span>`;
    tip.style.left = (e.clientX + 14) + 'px'; tip.style.top = (e.clientY + 14) + 'px';
  });
  c.addEventListener('mouseleave', () => tip.hidden = true);
  c.addEventListener('click', () => { if(n.path) window.open(n.path,'_blank'); });
  g.appendChild(c);
  const tx = document.createElementNS(NS,'text'); tx.setAttribute('class','label'); tx.setAttribute('x',9); tx.setAttribute('y',4); tx.textContent = n.title; g.appendChild(tx);
  svg.appendChild(g);
});
"""

    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>知识图谱（{len(nodes)} 卡 / {len(links)} 边）</title>
<style>{css}</style></head><body><div class="wrap">
<h1>知识图谱</h1>
<div class="meta">生成于 {graph['generated']}　节点 {len(nodes)}　边 {len(links)}
由 <code>scripts/index.py</code> 派生，勿手改</div>
<div class="legend">{legend}</div>
<svg id="g" role="img" aria-label="知识图谱网络图"></svg>
<div id="tip" class="tip" hidden></div>
<div class="tbl"><h2>边表（可访问视图）</h2>
<table><thead><tr><th>主体</th><th>谓词</th><th>客体</th><th>判读</th></tr></thead>
<tbody>{tbl}</tbody></table></div>
<div class="note">思维导图：中心「第1章·史前时代」，7 个类型分支，叶子为知识元卡（按类型着色）。
虚线带箭头为正式关系边（supported=绿 / pending=黄 / rejected=红）。悬停看详情，点击节点打开卡片。</div>
</div>
<script>const GRAPH_DATA = {data};{js}</script>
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
