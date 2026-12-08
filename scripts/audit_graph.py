#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""独立核对知识图谱页的内容是否与知识库一致。

不看 build_explorer.py 的实现，直接从源文件重算一遍，再与页面内联数据逐项比对。
任何一项对不上就退 1。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
TOPICS = KN / "structure" / "topics"
UNITS = KN / "units"
HTML = ROOT / "06-viz" / "knowledge-graph.html"
DATA = ROOT / "06-viz" / "_graph_data.json"

ok: list[str] = []
bad: list[str] = []
info: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if cond:
        ok.append(name)
    else:
        bad.append(f"{name} — {detail}" if detail else name)


def split_fm(text: str):
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    return yaml.safe_load(parts[1]) or {}, parts[2]


# ── 源侧重算 ────────────────────────────────────────────────
cards = {}
for p in sorted(UNITS.rglob("*.md")):
    if p.name.startswith("_"):
        continue
    fm, _ = split_fm(p.read_text(encoding="utf-8"))
    if not fm.get("type"):
        continue
    srcs = fm.get("sources") or []
    s0 = srcs[0] if srcs and isinstance(srcs[0], dict) else {}
    cards[p.stem] = {
        "title": str(fm.get("title") or p.stem),
        "type": str(fm.get("type")),
        "chapter": str(s0.get("chapter_id") or fm.get("chapter") or "")[:4],
    }

topics = {}
members = {}
for p in sorted(TOPICS.glob("*.md")):
    fm, body = split_fm(p.read_text(encoding="utf-8"))
    if not fm.get("topic_id"):
        continue
    tid = fm["topic_id"]
    block = re.search(r"<!--\s*members:auto\s*-->(.*?)<!--\s*/members:auto\s*-->", body, re.S)
    kus = []
    if block:
        for line in block.group(1).splitlines():
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if not cells or cells[0] in ("ku", "") or set(cells[0]) <= set("-: "):
                continue
            kus.append(cells[0])
    topics[tid] = {
        "chapter": str(fm.get("chapter") or ""),
        "section": str(fm.get("section") or ""),
        "question": str(fm.get("question") or tid),
    }
    members[tid] = kus

pending_yml = yaml.safe_load((TOPICS / "_pending.yml").read_text(encoding="utf-8")) or {}
pending = []
for pool, spec in (pending_yml.get("pools") or {}).items():
    for it in (spec or {}).get("items") or []:
        pending.append((it.get("ku"), pool))

rel = json.loads((KN / "relations.json").read_text(encoding="utf-8"))
rel_edges = [
    e
    for e in (rel.get("edges") or [])
    if e.get("verdict") != "rejected"
    and e.get("subject") in cards
    and e.get("object") in cards
]

# 主题归属：只留库里真有的卡
own_pairs = {(tid, ku) for tid, kus in members.items() for ku in kus if ku in cards}
# 主题章：frontmatter 优先，缺则按成员卡众数
card_ch = {k: v["chapter"] for k, v in cards.items()}
topic_ch = {}
for tid, t in topics.items():
    ch = t["chapter"][:4] if t["chapter"][:2] == "ch" else ""
    if not ch:
        cnt = {}
        for ku in members[tid]:
            c = card_ch.get(ku, "")
            if c:
                cnt[c] = cnt.get(c, 0) + 1
        ch = max(cnt, key=cnt.get) if cnt else ""
    topic_ch[tid] = ch

# ── 页面侧 ──────────────────────────────────────────────────
html = HTML.read_text(encoding="utf-8")
m = re.search(r"const D = (\{.*?\});\n\s*const ", html, re.S)
check("页面内联 JSON 可解析", bool(m), "找不到 const D = {...}")
D = json.loads(m.group(1)) if m else {}
snapshot = json.loads(DATA.read_text(encoding="utf-8"))
check("_graph_data.json 与页面内联数据一致", D == snapshot, "快照与页面不同步")

nodes = D.get("nodes", [])
by_id = {}
dups = []
for n in nodes:
    if n["id"] in by_id:
        dups.append(n["id"])
    by_id[n["id"]] = n

g_topics = {n["id"]: n for n in nodes if n.get("type") == "topic"}
g_cards = {n["id"]: n for n in nodes if n.get("type") != "topic"}

check("节点 ID 无重复", not dups, "重复：" + ", ".join(dups[:5]))

check(
    "卡片数与库一致",
    len(g_cards) == len(cards),
    f"页面 {len(g_cards)} / 库 {len(cards)}",
)
check(
    "卡片集合与库一致",
    set(g_cards) == set(cards),
    "多：" + ", ".join(sorted(set(g_cards) - set(cards))[:4])
    + " 少：" + ", ".join(sorted(set(cards) - set(g_cards))[:4]),
)
check(
    "主题数与库一致",
    len(g_topics) == len(topics),
    f"页面 {len(g_topics)} / 库 {len(topics)}",
)
check(
    "主题集合与库一致",
    set(g_topics) == set(topics),
    "多：" + ", ".join(sorted(set(g_topics) - set(topics))[:4])
    + " 少：" + ", ".join(sorted(set(topics) - set(g_topics))[:4]),
)

# 卡片标题、类型、章
t_bad = [k for k in set(g_cards) & set(cards) if g_cards[k].get("title") != cards[k]["title"]]
check("卡片标题与源文件一致", not t_bad, "不一致：" + ", ".join(t_bad[:5]))
y_bad = [k for k in set(g_cards) & set(cards) if g_cards[k].get("type") != cards[k]["type"]]
check("卡片类型与源文件一致", not y_bad, "不一致：" + ", ".join(y_bad[:5]))
c_bad = [
    k for k in set(g_cards) & set(cards) if (g_cards[k].get("chapter") or "")[:4] != cards[k]["chapter"]
]
check("卡片章号与源文件一致", not c_bad, "不一致：" + ", ".join(c_bad[:5]))

# 主题标题、分节名、章
q_bad = [k for k in set(g_topics) & set(topics) if g_topics[k].get("title") != topics[k]["question"]]
check("主题研究问题与源文件一致", not q_bad, "不一致：" + ", ".join(q_bad[:5]))
s_bad = [
    k
    for k in set(g_topics) & set(topics)
    if (g_topics[k].get("section") or "") != topics[k]["section"]
]
check("主题分节名与源文件一致", not s_bad, "不一致：" + ", ".join(s_bad[:5]))
tc_bad = [k for k in set(g_topics) & set(topics) if g_topics[k].get("chapter") != topic_ch[k]]
check("主题所属章与库一致", not tc_bad, "不一致：" + ", ".join(tc_bad[:5]))

# 边
edges = D.get("edges", [])
g_struct = {(e["source"], e["target"]) for e in edges if e.get("kind") == "structure"}
g_sem = [(e["source"], e["target"], e.get("predicate")) for e in edges if e.get("kind") == "semantic"]
check(
    "归属边与成员表一致",
    g_struct == own_pairs,
    f"页面 {len(g_struct)} / 库 {len(own_pairs)}；"
    + "多：" + str(len(g_struct - own_pairs)) + " 少：" + str(len(own_pairs - g_struct)),
)
check("语义边数与 relations.json 一致", len(g_sem) == len(rel_edges), f"页面 {len(g_sem)} / 库 {len(rel_edges)}")
check(
    "语义边集合与 relations.json 一致",
    set(g_sem) == {(e["subject"], e["object"], e["predicate"]) for e in rel_edges},
    "存在对不上的边",
)

dangling = [
    (e["source"], e["target"])
    for e in edges
    if e["source"] not in by_id or e["target"] not in by_id
]
check("边的两端都存在", not dangling, "悬空边：" + str(dangling[:5]))

# 主题成员
mem_bad = []
for tid, n in g_topics.items():
    want = [k for k in members.get(tid, []) if k in cards]
    if list(n.get("members") or []) != want:
        mem_bad.append(tid)
check("主题成员列表与成员表一致", not mem_bad, "不一致：" + ", ".join(mem_bad[:5]))

# 待定池
g_pend = [p.get("ku") for p in D.get("pending", [])]
check("待定池条目数一致", len(g_pend) == len(pending), f"页面 {len(g_pend)} / 库 {len(pending)}")
check("待定池条目一致", set(g_pend) == {k for k, _ in pending}, "成员不同")
card_topics = {}
for tid, kus in members.items():
    for ku in kus:
        if ku in cards:
            card_topics.setdefault(ku, []).append(tid)
conflict = [k for k in g_pend if card_topics.get(k)]
check("待定卡确实没有挂主题", not conflict, "既在池又有主题：" + ", ".join(conflict[:5]))
mark_bad = [k for k in g_pend if not g_cards.get(k, {}).get("pending")]
check("待定卡在节点上已标记", not mark_bad, "未标记：" + ", ".join(mark_bad[:5]))
untopiced = [k for k in cards if not card_topics.get(k)]
check(
    "未挂主题的卡就等于待定池",
    set(untopiced) == set(g_pend),
    f"未挂 {len(untopiced)} / 池 {len(g_pend)}；差集：{sorted(set(untopiced) ^ set(g_pend))[:5]}",
)

# 章汇总
g_ch = {c["id"]: c for c in D.get("chapters", [])}
# 期望章数取自卡片的 chapter_id，不用写死的数字：每进一章都要改常量，
# 常量就会变成过期断言（第13章起一直是 12，拦不住真问题）。
want_ch = {c["chapter"] for c in cards.values() if c["chapter"].startswith("ch")}
check("章数与卡内 chapter_id 一致", set(g_ch) == want_ch,
      f"页 {len(g_ch)} / 卡 {len(want_ch)}" + (f"，差 {sorted(want_ch - set(g_ch))[:4]}" if want_ch - set(g_ch) else ""))
ch_bad_cards = [
    cid for cid in g_ch if g_ch[cid]["cards"] != sum(1 for v in cards.values() if v["chapter"] == cid)
]
check("各章卡片数与库一致", not ch_bad_cards, "不一致：" + ", ".join(ch_bad_cards[:5]))
ch_bad_topics = [
    cid
    for cid in g_ch
    if set(g_ch[cid]["topics"]) != {t for t in topics if topic_ch[t] == cid}
]
check("各章主题归属与库一致", not ch_bad_topics, "不一致：" + ", ".join(ch_bad_topics[:5]))
check(
    "章主题数合计=主题总数",
    sum(len(c["topics"]) for c in g_ch.values()) == len(topics),
    f"{sum(len(c['topics']) for c in g_ch.values())} / {len(topics)}",
)

# 统计口径
st = D.get("stats", {})
want = {
    "cards": len(cards),
    "topics": len(topics),
    "chapters": len(want_ch),
    "semantic_edges": len(rel_edges),
    "structure_edges": len(own_pairs),
    "pending": len(pending),
}
diff = {k: (st.get(k), v) for k, v in want.items() if st.get(k) != v}
check("stats 各项与库一致", not diff, str(diff))

# 页头统计：必须来自 stats，不能写死
meta_tpl = re.search(r"metaEl\.innerHTML\s*=\s*(`[^`]*`)", html)
tpl = meta_tpl.group(1) if meta_tpl else ""
need = ["s.cards", "s.topics", "s.chapters", "s.semantic_edges", "s.structure_edges", "s.pending"]
missing = [k for k in need if k not in tpl]
check("页头统计取自 stats 而非写死", bool(tpl) and not missing, "缺：" + ", ".join(missing) if tpl else "找不到 metaEl 模板")

# ── 一致性之外的事实核对 ────────────────────────────────────
multi = {k: v for k, v in card_topics.items() if len(v) > 1}
info.append(f"一卡多主题：{len(multi)} 张" + ("（" + ", ".join(list(multi)[:4]) + "）" if multi else ""))
sec_dup = {}
for tid, t in topics.items():
    sec_dup.setdefault((topic_ch[tid], t["section"]), []).append(tid)
dup_sec = {k: v for k, v in sec_dup.items() if len(v) > 1}
info.append(f"同章同名分节：{len(dup_sec)} 组" + ("（" + "; ".join(str(k[1]) for k in list(dup_sec)[:3]) + "）" if dup_sec else ""))
rej = [e for e in (rel.get("edges") or []) if e.get("verdict") == "rejected"]
gone = [e for e in (rel.get("edges") or []) if e.get("subject") not in cards or e.get("object") not in cards]
info.append(f"relations.json：{len(rel.get('edges') or [])} 条，驳回 {len(rej)}，端点缺失 {len(gone)}，入图 {len(rel_edges)}")
if gone:
    info.append("  端点缺失：" + "; ".join(f"{e.get('subject')}→{e.get('object')}" for e in gone[:4]))
info.append(f"主题成员卡覆盖：{len(card_topics)} / {len(cards)} 张卡有主题")
info.append("章内卡数：" + " ".join(f"{c['id']}={c['cards']}" for c in D.get("chapters", [])))

print("=" * 70)
print(f"核对：{len(ok)} 项通过，{len(bad)} 项不通过")
for x in ok:
    print("  [OK]  " + x)
for x in bad:
    print("  [BAD] " + x)
print("-" * 70)
print("参考信息：")
for x in info:
    print("  · " + x)
print("=" * 70)
sys.exit(1 if bad else 0)
