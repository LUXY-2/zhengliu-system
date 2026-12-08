#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成可交互知识图谱页 06-viz/knowledge-graph.html。

设计约束（与全库口径一致）：
- 页面只画两类边，且两类必须分开显示、分开标注：
    · 实线 = 语义关系，唯一来源是 relations.json（已有判读），不读卡头；
    · 虚线 = 主题归属，来源是 structure/topics/*.md 的 members:auto 表，
      属 L8 编目推断，不是原文断言，图例必须写明。
- 未归属的卡列进待定池，不藏起来。孤岛是事实，不是缺陷。
- 数据内联进 HTML，双击即开，无 CDN、无网络依赖。

产物：
  06-viz/_graph_data.json      抽出的图数据（供测试与下游读）
  06-viz/knowledge-graph.html  单文件页

用法：
    python scripts/build_explorer.py
    python scripts/build_explorer.py --check    # 只比对产物是否过期（退 1 表示过期）
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
VIZ = ROOT / "06-viz"
TOPICS = KN / "structure" / "topics"
UNITS = KN / "units"
TEMPLATE = ROOT / "scripts" / "explorer_template.html"
OUT = VIZ / "knowledge-graph.html"
DATA = VIZ / "_graph_data.json"

TYPE_ZH = {
    "term": "术语",
    "place": "地点",
    "person": "人物",
    "publication": "文献",
    "work": "作品",
    "procedure": "工艺",
    "event": "事件",
    "institution": "机构",
    "concept": "概念",
    "period": "时期",
}

TYPE_ORDER = ["term", "place", "work", "person", "publication", "procedure", "event", "institution"]

# 章的显示名与短名：短名用于图上的框，长名用于标题与详情面板。
# 章号与来源一一对应；第 5 章曾缺件，现已补齐。
CHAPTER_META = {
    "ch01": ("第1章 史前时代", "史前时代"),
    "ch02": ("第2章 早期文明", "早期文明"),
    "ch03": ("第3章 古典时期和早期拜占庭", "古典·拜占庭"),
    "ch04": ("第4章 中世纪欧洲和伊斯兰世界（800—1200）", "中世纪·伊斯兰"),
    "ch05": ("第5章 亚洲、非洲和美洲（前800—1200）", "亚非美"),
    "ch06": ("第6章 欧洲文艺复兴与奥斯曼帝国（1200—1750）", "文艺复兴·奥斯曼"),
    "ch07": ("第7章 文化的交汇（1200—1750）", "文化交汇"),
    "ch08": ("第8章 欧洲与美国的工业革命（1750—1830）", "工业革命"),
    "ch09": ("第9章 博览会时代：英国（1830—1900）", "博览会·英国"),
    "ch10": ("第10章 手工艺理想与艺术运动（1861—1915）", "手工艺运动"),
    "ch11": ("第11章 博览会时代：英国之外的欧洲（1830—1900）", "博览会·欧陆"),
    "ch12": ("第12章 新艺术和装饰的冲动（1890—1914）", "新艺术"),
}


def split_fm(text: str) -> tuple[dict, str]:
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    return yaml.safe_load(parts[1]) or {}, parts[2]


def first_para(body: str) -> str:
    """取「## 定义」段首个实义段落；没有就取正文第一段。"""
    m = re.search(r"^##\s*定义\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
    seg = m.group(1) if m else body
    for block in re.split(r"\n\s*\n", seg):
        t = " ".join(x.strip() for x in block.strip().splitlines() if x.strip())
        t = re.sub(r"^[#>\-\*\|\s]+", "", t).strip()
        if t and not t.startswith("|") and len(t) > 4:
            return t[:220]
    return ""


def load_cards() -> list[dict]:
    out = []
    for p in sorted(UNITS.rglob("*.md")):
        if p.name.startswith("_"):
            continue
        fm, body = split_fm(p.read_text(encoding="utf-8"))
        if not fm.get("type"):
            continue
        srcs = fm.get("sources") or []
        s0 = srcs[0] if srcs and isinstance(srcs[0], dict) else {}
        rels = []
        for r in fm.get("relations") or []:
            if not isinstance(r, dict):
                continue
            rels.append(
                {
                    "predicate": r.get("relation_type") or "",
                    "target_file": str(r.get("target") or "").split("/")[-1].replace(".md", ""),
                    "note": (r.get("note") or "").strip(),
                }
            )
        out.append(
            {
                "id": p.stem,
                "title": str(fm.get("title") or p.stem),
                "name_en": str(fm.get("name_en") or ""),
                "type": str(fm.get("type")),
                "status": str(fm.get("evidence_status") or "unverified"),
                "chapter": str(s0.get("chapter_id") or fm.get("chapter") or ""),
                "doc_id": str(s0.get("doc_id") or ""),
                "line_start": s0.get("line_start"),
                "line_end": s0.get("line_end"),
                "location": str(s0.get("location") or ""),
                "summary": first_para(body),
                "tags": [str(t) for t in (fm.get("tags") or [])],
                "relations": rels,
                "path": str(p.relative_to(ROOT)).replace("\\", "/"),
            }
        )
    return out


def load_topics() -> tuple[list[dict], dict[str, list[str]]]:
    topics, members_of = [], {}
    for p in sorted(TOPICS.glob("*.md")):
        fm, body = split_fm(p.read_text(encoding="utf-8"))
        if not fm.get("topic_id"):
            continue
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
        members_of[fm["topic_id"]] = kus
        topics.append(
            {
                "id": fm["topic_id"],
                "title": str(fm.get("question") or fm["topic_id"]),
                "chapter": str(fm.get("chapter") or ""),
                "section": str(fm.get("section") or ""),
                "status": str(fm.get("status") or ""),
                "basis": str(fm.get("basis") or "").strip(),
                "members": kus,
            }
        )
    return topics, members_of


def load_pending() -> list[dict]:
    p = TOPICS / "_pending.yml"
    if not p.is_file():
        return []
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    out = []
    for pool, spec in (data.get("pools") or {}).items():
        for it in (spec or {}).get("items") or []:
            out.append({"ku": it.get("ku"), "pool": pool, "note": (it.get("note") or "").strip()})
    return out


def build() -> dict:
    cards = load_cards()
    topics, members_of = load_topics()
    pending = load_pending()
    rel = json.loads((KN / "relations.json").read_text(encoding="utf-8"))

    known = {c["id"] for c in cards}
    topic_of: dict[str, list[str]] = {}

    # 主题的章：早期主题（第1章）frontmatter 未写 chapter，按成员卡的章补，
    # 否则它们会在图里挂到根上，读者会以为是「跨章主题」。
    card_ch = {c["id"]: (c.get("chapter") or "")[:4] for c in cards}
    for t in topics:
        if not t["chapter"]:
            cnt: dict[str, int] = {}
            for ku in t["members"]:
                ch = card_ch.get(ku, "")
                if ch:
                    cnt[ch] = cnt.get(ch, 0) + 1
            t["chapter"] = max(cnt, key=cnt.get) if cnt else ""
        # 卡片记的是 ch12，主题 frontmatter 记的是 ch12-art-nouveau：
        # 统一截到四位，否则章视图按 cid 分组会一个主题都取不到。
        if t["chapter"][:2] == "ch":
            t["chapter"] = t["chapter"][:4]

    for tid, kus in members_of.items():
        for ku in kus:
            topic_of.setdefault(ku, []).append(tid)

    edges = []
    for t in topics:
        for ku in t["members"]:
            if ku in known:
                edges.append(
                    {
                        "source": t["id"],
                        "target": ku,
                        "predicate": "contains",
                        "kind": "structure",
                        "note": "",
                    }
                )
    for e in rel.get("edges") or []:
        if e.get("verdict") == "rejected":
            continue
        if e["subject"] not in known or e["object"] not in known:
            continue
        edges.append(
            {
                "source": e["subject"],
                "target": e["object"],
                "predicate": e["predicate"],
                "kind": "semantic",
                "verdict": e.get("verdict"),
                "note": (e.get("note") or "").strip(),
            }
        )

    deg: dict[str, int] = {}
    sem: dict[str, int] = {}
    for e in edges:
        deg[e["source"]] = deg.get(e["source"], 0) + 1
        deg[e["target"]] = deg.get(e["target"], 0) + 1
        if e["kind"] == "semantic":
            sem[e["source"]] = sem.get(e["source"], 0) + 1
            sem[e["target"]] = sem.get(e["target"], 0) + 1

    nodes = []
    for t in topics:
        ch = int(t["chapter"][2:4]) if t["chapter"][2:4].isdigit() else 1
        sec = t["section"] or t["title"][:10]
        members = [k for k in t["members"] if k in known]
        nodes.append(
            {
                "id": t["id"],
                "title": t["title"],
                "label": sec,
                "ch": ch,
                "type": "topic",
                "status": t["status"],
                "section": t["section"],
                "chapter": t["chapter"],
                "summary": t["basis"],
                "degree": deg.get(t["id"], 0),
                "size": len(members),
                "members": members,
            }
        )
    pend_map = {p["ku"]: p for p in pending}
    for c in cards:
        c["topics"] = topic_of.get(c["id"], [])
        c["degree"] = deg.get(c["id"], 0)
        c["sem"] = sem.get(c["id"], 0)
        c["pending"] = c["id"] in pend_map
        c["pending_note"] = pend_map.get(c["id"], {}).get("note", "")
        c["size"] = c["degree"]
        nodes.append(c)

    # 章级汇总：图上「全库」一层要正方形的章框，需要短名与两个计数
    chapters = []
    for cid in sorted({c.get("chapter") or "" for c in cards}):
        if not cid.startswith("ch"):
            continue
        title, short = CHAPTER_META.get(cid, (cid, cid))
        ts = [t for t in topics if t["chapter"] == cid]
        chapters.append(
            {
                "id": cid,
                "num": int(cid[2:4]) if cid[2:4].isdigit() else 0,
                "title": title,
                "short": short,
                "topics": [t["id"] for t in ts],
                "cards": sum(1 for c in cards if (c.get("chapter") or "") == cid),
            }
        )

    return {
        "generated": date.today().isoformat(),
        "stats": {
            "cards": len(cards),
            "topics": len(topics),
            "chapters": len(chapters),
            "semantic_edges": sum(1 for e in edges if e["kind"] == "semantic"),
            "structure_edges": sum(1 for e in edges if e["kind"] == "structure"),
            "orphans": sum(1 for c in cards if c["degree"] == 0),
            "pending": len(pending),
            "pending_pools": {k: sum(1 for p in pending if p["pool"] == k)
                              for k in ("thin_section", "topic_missing",
                                        "no_evidence", "non_body")},
            "types": len({c["type"] for c in cards}),
        },
        "type_zh": TYPE_ZH,
        "type_order": TYPE_ORDER,
        "chapters": chapters,
        "nodes": nodes,
        "edges": edges,
        "pending": pending,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只比对产物是否过期")
    args = ap.parse_args()

    data = build()
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/", payload)

    if args.check:
        if not OUT.is_file():
            print("[MISS] 图谱页不存在，跑 scripts/build_explorer.py")
            return 1
        if OUT.read_text(encoding="utf-8") != html:
            print("[STALE] 图谱页与当前库不一致，跑 scripts/build_explorer.py")
            return 1
        print("[PASS] 图谱页与当前库一致")
        return 0

    VIZ.mkdir(exist_ok=True)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT.write_text(html, encoding="utf-8")

    s = data["stats"]
    print(f"已写出 {OUT.relative_to(ROOT)}  ({len(html) / 1024:.1f} KB)")
    print(
        f"  {s['cards']} 卡 · {s['topics']} 主题 · 语义边 {s['semantic_edges']}"
        f"（归属边 {s['structure_edges']}）· 孤卡 {s['orphans']} · 待定 {s['pending']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
