#!/usr/bin/env python3
"""结构层（L8）：KU → Topic → Theme → Dimension → Domain。

这一层只做两件事：
  1. **重算归属**——每张卡的证据行落在原文哪一节，就归哪一节（规则见
     `01-domain/structure-policy.yml`）。归属是算出来的，不是写出来的。
  2. **核验声明**——`topics/*.md` 里人写的是研究问题与 overrides；
     成员表插在 `<!-- members:auto -->` 里，由本脚本填。
     声明与重算不一致就红，防止主题文件变成一张没人核的名单。

主题为什么是「按节」而不是「按语义」：见 structure-policy.yml §1。
本层当前 status 为 provisional，改法写在契约里。

用法：
    python scripts/structure.py                 # 重算并写回 topics 成员表 / _index.json / 结构图
    python scripts/structure.py --check         # 只核验，不写（门禁用这个）
    python scripts/structure.py --list          # 看归属结果
退出码：0 一致 / 1 有漂移或违规 / 2 契约或数据缺失
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STRUCT = ROOT / "03-knowledge" / "structure"
TOPICS = STRUCT / "topics"
POLICY = ROOT / "01-domain" / "structure-policy.yml"
PENDING = TOPICS / "_pending.yml"
INDEX = STRUCT / "_index.json"
MAP_MD = ROOT / "04-runtime" / "structure-map.md"
PLATE = ROOT / "01-domain" / "plate-headings.yml"

AUTO_OPEN = "<!-- members:auto -->"
AUTO_CLOSE = "<!-- /members:auto -->"

HEAD_RE = re.compile(r"^(#{1,6})\s+(.*)$")
LINE_RE = re.compile(r"\bL(\d+)\b")
ZH_RE = re.compile(r"[\u4e00-\u9fff]")

_plate_cache: dict[str, set[int]] | None = None


def plate_skips() -> dict[str, set[int]]:
    """不切节的标题行：{source_id: {行号}}。登记表见 01-domain/plate-headings.yml。

    图版页上的字体样本字串、外文图版标题、报纸广告抬头会被 OCR 当成章节标题，
    把紧随其后的正文切进「伪节」，卡随之挂错节。这里按登记表跳过这些行，
    其后的内容继续归上一个真节。口径见 structure-policy.yml §2。
    """
    global _plate_cache
    if _plate_cache is None:
        _plate_cache = defaultdict(set)
        if PLATE.is_file():
            data = yaml.safe_load(PLATE.read_text(encoding="utf-8")) or {}
            for it in data.get("demoted") or []:
                if it.get("source") and it.get("line"):
                    _plate_cache[str(it["source"])].add(int(it["line"]))
    return _plate_cache


_restored_cache: dict[str, list[tuple[int, str]]] | None = None


def restored_sections() -> dict[str, list[tuple[int, str]]]:
    """OCR 丢掉小节标题后补回的分节边界：{source_id: [(起始行, 标题)]}。

    图版页整页替代了正文页时，该页上的小节标题会连同正文一起消失，后面的段落
    就被并进上一节。登记表里按「原文行号 + 该章自己的说法」补一条虚拟边界，
    原文一个字不改。标题的来源必须写进 why，不能凭空取。口径见
    structure-policy.yml §2 plate_headings 第 4 条。
    """
    global _restored_cache
    if _restored_cache is None:
        _restored_cache = defaultdict(list)
        if PLATE.is_file():
            data = yaml.safe_load(PLATE.read_text(encoding="utf-8")) or {}
            for it in data.get("restored") or []:
                if it.get("source") and it.get("line") and it.get("title"):
                    _restored_cache[str(it["source"])].append(
                        (int(it["line"]), str(it["title"])))
    return _restored_cache


def heading_rows(md: Path) -> list[tuple[int, str]]:
    """原文里所有 markdown 标题行 (行号, 标题文本)，不做任何过滤。"""
    return [(i + 1, m.group(2).strip())
            for i, l in enumerate(md.read_text(encoding="utf-8").splitlines())
            if (m := HEAD_RE.match(l))]



# ── 来源分节 ────────────────────────────────────────────────
def source_mds() -> dict[str, Path]:
    """全部章节原文，按 registry.yml 的 source_id 索引。

    第2章入库后，一张卡的证据行号只对它自己的来源有效：
    用第1章的分节去套第2章的 L200，会把「中国」误判成「简介」。
    所以分节表按来源分开存，判定时按卡 sources[].doc_id 选。
    """
    reg = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))
    out = {}
    for sid, meta in (reg.get("sources") or {}).items():
        path = ROOT / meta["path"]
        if path.is_file():
            out[sid] = path
    if not out:
        raise SystemExit("[错误] 02-sources 下没有可用章节 md")
    return out


def sections(md: Path) -> list[dict]:
    """原文分节。登记为图版伪标题的标题行不切节（见 plate_skips）；
    登记为 restored 的虚拟边界参与切节（见 restored_sections）。"""
    lines = md.read_text(encoding="utf-8").splitlines()
    skip = plate_skips().get(md.parent.name, set())
    heads = [(i + 1, m.group(2).strip()) for i, l in enumerate(lines)
             if (m := HEAD_RE.match(l)) and (i + 1) not in skip]
    heads += restored_sections().get(md.parent.name, [])
    heads.sort()
    out = []
    for n, (start, title) in enumerate(heads):
        end = heads[n + 1][0] - 1 if n + 1 < len(heads) else len(lines)
        out.append({"title": title.lstrip("· ").strip(), "raw": title,
                    "start": start, "end": end})
    return out


def section_of(line: int, secs: list[dict]) -> str | None:
    for s in secs:
        if s["start"] <= line <= s["end"]:
            return s["title"]
    return None


# ── 卡与证据行 ──────────────────────────────────────────────
def cards() -> dict[str, dict]:
    out = {}
    for p in sorted(ROOT.glob("03-knowledge/units/*/*.md")):
        text = p.read_text(encoding="utf-8")
        fm = {}
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) >= 3:
                try:
                    fm = yaml.safe_load(parts[1]) or {}
                except yaml.YAMLError:
                    fm = {}
        out[p.stem] = {
            "ku": p.stem,
            "title": fm.get("title") or p.stem,
            "type": fm.get("type") or p.parent.name,
            "path": str(p.relative_to(ROOT)).replace("\\", "/"),
            # 来源顺序即建卡顺序，[0] 是首建章；跨章补证不改变归属章。
            "docs": [s.get("doc_id") for s in (fm.get("sources") or []) if s.get("doc_id")],
        }
    return out


def evidence_lines() -> dict[str, list[int]]:
    """每张卡的全部证据行行号。只读 source_span 列，不猜。"""
    out: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for p in sorted(ROOT.glob("03-knowledge/evidence/*/*.md")):
        ku = p.stem
        rows = [l for l in p.read_text(encoding="utf-8").splitlines()
                if l.startswith("| evd-")]
        if not rows:
            continue
        for r in rows:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            span = next((c for c in cells if LINE_RE.search(c) and "L" in c), "")
            m = LINE_RE.search(span)
            if m and len(cells) >= 4:
                out[ku].append((int(m.group(1)), cells[3]))
    return out


def recompute() -> tuple[dict[str, dict], list[dict]]:
    """返回 (每卡归属, 分节统计)。归属按证据行的多数节，并列取更早。"""
    srcs = source_mds()
    sec_by_src = {sid: sections(p) for sid, p in srcs.items()}
    ev = evidence_lines()
    docs = {ku: c["docs"] for ku, c in cards().items()}
    per: dict[str, dict] = {}
    stat = []
    for ku, numsrc in ev.items():
        if ku not in docs:
            continue
        # 一张卡只属一个来源。跨章补证后一张卡会有多个来源的证据行，
        # 归属取卡内 sources[0] 的 doc_id（首建章）——按行数多数会在补证时把老卡迁走。
        by_src = Counter(sid for _, sid in numsrc)
        first = (docs.get(ku) or [None])[0]
        sid = first if first in by_src else by_src.most_common(1)[0][0]
        secs = sec_by_src.get(sid, [])
        # 只拿本来源的行去套本来源的分节表：同一个行号在别章里有别的含义。
        c = Counter(s for n, s2 in numsrc if s2 == sid and (s := section_of(n, secs)))
        if not c:
            continue
        top = max(c.values())
        winners = sorted([s for s, v in c.items() if v == top],
                         key=lambda s: next(x["start"] for x in secs if x["title"] == s))
        per[ku] = {
            "primary": winners[0],
            "section": f"{sid}::{winners[0]}",
            "source": sid,
            "counts": dict(c),
            "rows": len(numsrc),
            "lines": sorted(set(n for n, _ in numsrc)),
        }
    for sid, secs in sorted(sec_by_src.items()):
        for s in secs:
            stat.append({"title": f"{sid}::{s['title']}", "raw": s["title"],
                         "source": sid, "start": s["start"], "end": s["end"],
                         "members": sorted(k for k, v in per.items()
                                           if v["section"] == f"{sid}::{s['title']}")})
    return per, stat


# ── 主题文件 ────────────────────────────────────────────────
def split_fm(text: str, path: Path) -> tuple[dict, str]:
    if not text.startswith("---"):
        raise SystemExit(f"[错误] {path} 缺少 frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise SystemExit(f"[错误] {path} 的 frontmatter 未闭合")
    try:
        fm = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as e:
        raise SystemExit(f"[错误] {path} 的 YAML 解析失败：{e}")
    return fm, parts[2]


def topics() -> list[dict]:
    out = []
    for p in sorted(TOPICS.glob("*.md")):
        fm, body = split_fm(p.read_text(encoding="utf-8"), p)
        out.append({
            "path": p,
            "topic_id": fm.get("topic_id") or p.stem,
            "question": fm.get("question") or "",
            "section": ((fm.get("chapter") or "ch01-prehistory") + "::" +
                        (fm.get("section") or "").lstrip("· ").strip()),
            "chapter": fm.get("chapter") or "ch01-prehistory",
            "status": fm.get("status") or "",
            "overrides": [dict(o, to=(fm.get("chapter") or "ch01-prehistory") + "::" +
                              str(o.get("to", "")).lstrip("· ").strip())
                          for o in (fm.get("overrides") or [])],
            "body": body,
        })
    return out


def fm_chapter_of(t: dict) -> str:
    return t.get("chapter") or "ch01-prehistory"


def declared_members(body: str) -> list[str]:
    """从 auto 区里取出声明的 ku（每行表格第二列）。"""
    if AUTO_OPEN not in body or AUTO_CLOSE not in body:
        return []
    seg = body.split(AUTO_OPEN, 1)[1].split(AUTO_CLOSE, 1)[0]
    out = []
    for line in seg.splitlines():
        if not line.startswith("| ") or line.startswith("| ku "):
            continue
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] and not cells[0].startswith("—"):
            out.append(cells[0])
    return out


def render_members(members: list[str], cs: dict[str, dict], per: dict[str, dict]) -> str:
    L = [AUTO_OPEN, "",
         "| ku | 名称 | 类型 | 证据行 | 本卡证据分布 |",
         "|---|---|---|---:|---|"]
    for ku in members:
        c = cs.get(ku, {})
        info = per.get(ku, {})
        dist = "；".join(f"{k} {v}" for k, v in
                        sorted(info.get("counts", {}).items(), key=lambda x: -x[1]))
        L.append(f"| {ku} | {c.get('title', ku)} | {c.get('type', '?')} | "
                 f"{info.get('rows', 0)} | {dist} |")
    L += ["", AUTO_CLOSE]
    return "\n".join(L)


def replace_auto(body: str, block: str) -> str:
    if AUTO_OPEN not in body or AUTO_CLOSE not in body:
        raise SystemExit(f"[错误] 正文里没有 {AUTO_OPEN} / {AUTO_CLOSE} 标记")
    head = body.split(AUTO_OPEN, 1)[0]
    tail = body.split(AUTO_CLOSE, 1)[1]
    return f"{head}{block}{tail}"


# ── 核验 ────────────────────────────────────────────────────
def check(verbose: bool = False) -> tuple[bool, str]:
    if not POLICY.is_file():
        return False, "01-domain/structure-policy.yml 不存在"
    pol = yaml.safe_load(POLICY.read_text(encoding="utf-8")) or {}
    if not pol.get("levels"):
        return False, "契约未定义 levels"

    per, stat = recompute()
    cs = cards()
    tps = topics()
    if not tps:
        return False, "topics/ 下没有任何主题文件"

    non_body = set((pol.get("membership") or {}).get("non_body_sections") or [])
    bad: list[str] = []
    claimed: dict[str, str] = {}
    sec_titles = {s["title"] for s in stat}
    # 全局 override 表：ku → 目标 section。一张卡只许被 override 一次。
    forced: dict[str, str] = {}
    for t in tps:
        for o in t["overrides"]:
            ku = o.get("ku")
            if not ku:
                continue
            if ku in forced:
                bad.append(f"{ku} 被多处 override（{forced[ku]} 与 {t['section']}）")
            forced[ku] = (o.get("to") or "").lstrip("· ").strip()

    def expect_of(sec: str) -> list[str]:
        base = {m for m, v in per.items() if v["section"] == sec and m not in forced}
        return sorted(base | {m for m, s in forced.items() if s == sec})

    for t in tps:
        tid, sec = t["topic_id"], t["section"]
        if not t["question"].strip():
            bad.append(f"{tid}: 没写研究问题（只有名单的主题不算主题）")
        if sec not in sec_titles:
            bad.append(f"{tid}: section「{sec}」在原文里不存在")
            continue
        if sec in non_body:
            bad.append(f"{tid}: 「{sec}」是非正文节，不得作主题（见契约 membership.exclusion）")
            continue
        if not t["status"]:
            bad.append(f"{tid}: status 缺失")

        # override 逐条校验（值本身对不对）
        for o in t["overrides"]:
            for k in ("ku", "to", "from", "line", "reason"):
                if not o.get(k):
                    bad.append(f"{tid}: override 缺 {k}（{o.get('ku', '?')}）")
            ku, to = o.get("ku"), (o.get("to") or "").lstrip("· ").strip()
            if ku not in cs:
                bad.append(f"{tid}: override 的 ku「{ku}」不存在")
                continue
            if to != sec:
                bad.append(f"{tid}: override 的 to「{to}」≠ 本主题 section「{sec}」")
            if not LINE_RE.search(str(o.get("line", ""))):
                bad.append(f"{tid}: override 的 line 不是行号（{o.get('line')}）")
            if ku not in per:
                bad.append(f"{tid}: override 的「{ku}」没有证据行，无行号可覆")
            elif o.get("from") and (fm_chapter_of(t) + "::" + o["from"].lstrip("· ").strip()) != per[ku]["section"]:
                bad.append(f"{tid}: override 说「{ku}」原属「{o['from']}」，"
                           f"重算却是「{per[ku]['primary']}」")

        expect = expect_of(sec)
        got = declared_members(t["body"])

        if sorted(got) != expect:
            miss = sorted(set(expect) - set(got))
            extra = sorted(set(got) - set(expect))
            bad.append(f"{tid}: 成员与重算不符（漏 {'、'.join(miss) or '无'}；"
                       f"多 {'、'.join(extra) or '无'}）")
        if len(expect) < 2:
            bad.append(f"{tid}: 只有 {len(expect)} 个 KU，未过 ≥2 门槛（应进 _pending.yml）")

        for m in got:
            if m in claimed and claimed[m] != tid:
                bad.append(f"{m} 同时属 {claimed[m]} 与 {tid}（一章一主属，不许两头挂）")
            claimed[m] = tid

    # 未被任何主题收纳、又不在 pending 里的卡 → 漏
    pend = {}
    if PENDING.is_file():
        pend = yaml.safe_load(PENDING.read_text(encoding="utf-8")) or {}
    in_pending = {x.get("ku") for pool in (pend.get("pools") or {}).values()
                  for x in (pool.get("items") or [])}
    loose = sorted(set(cs) - set(claimed) - in_pending)
    if loose:
        bad.append(f"未归属且未登记进 _pending.yml：{'、'.join(loose)}")

    # pending 里登记的 ku 必须真实存在
    for ku in in_pending:
        if ku and ku not in cs:
            bad.append(f"_pending.yml 登记了不存在的 ku：{ku}")

    # pending 记的分节必须等于重算归属，否则池子是过期快照（旧口径留下的「图版页」就是这样）
    drift = [f"{it.get('ku')}（记 {it.get('section')}，实为 {per[it['ku']]['section']}）"
             for pool in (pend.get("pools") or {}).values()
             for it in (pool.get("items") or [])
             if it.get("ku") in per and str(it.get("section")) != per[it["ku"]]["section"]]
    if drift:
        bad.append(f"_pending.yml 的分节与重算不符（{len(drift)} 条）：" +
                   "、".join(drift[:5]))

    # 无汉字标题必须登记：图版伪标题不登记，分节口径会悄悄变而没人知道
    plate = yaml.safe_load(PLATE.read_text(encoding="utf-8")) or {} if PLATE.is_file() else {}
    known = {(str(it.get("source")), int(it.get("line")))
             for it in (plate.get("demoted") or []) + (plate.get("exempt") or [])
             if it.get("source") and it.get("line")}
    unreg = [f"{sid} L{ln}「{raw[:38]}」"
             for sid, path in source_mds().items()
             for ln, raw in heading_rows(path)
             if not ZH_RE.search(raw) and (sid, ln) not in known]
    if unreg:
        bad.append(f"有 {len(unreg)} 个无汉字标题既未登记为伪标题也未登记为例外"
                   f"（见 01-domain/plate-headings.yml）：" +
                   "、".join(unreg[:6]) + ("…" if len(unreg) > 6 else ""))

    # 补回的虚拟分节边界：必须四条齐、标题含汉字、行号在原文内且不与真标题同行
    mds = source_mds()
    for it in (plate.get("restored") or []):
        sid, ln, title = str(it.get("source") or ""), it.get("line"), str(it.get("title") or "")
        if not (sid and ln and title and it.get("why")):
            bad.append(f"restored 条目缺 source/line/title/why：{sid} L{ln}「{title}」")
            continue
        if not ZH_RE.search(title):
            bad.append(f"restored 的标题没有汉字（{sid} L{ln}「{title}」），不能当小节名")
        if sid not in mds:
            bad.append(f"restored 指向不存在的来源：{sid}")
            continue
        rows = mds[sid].read_text(encoding="utf-8").splitlines()
        if not (1 <= int(ln) <= len(rows)):
            bad.append(f"restored 行号越界：{sid} L{ln}（原文 {len(rows)} 行）")
            continue
        if HEAD_RE.match(rows[int(ln) - 1]):
            bad.append(f"restored 落在一个真标题上：{sid} L{ln}，会切出两个同名边界")

    if bad:
        return False, "；".join(bad)
    return True, (f"{len(tps)} 个主题、{len(claimed)} 个 KU 已归属、"
                  f"{len(in_pending)} 个 KU 在待定池（{len(cs)} 张卡总账）")


# ── 写回 ────────────────────────────────────────────────────
def write() -> dict:
    per, stat = recompute()
    cs = cards()
    tps = topics()
    payload = {"generated": date.today().isoformat(), "status": "provisional",
               "sources": [str(p.relative_to(ROOT)).replace("\\", "/")
                           for p in source_mds().values()],
               "sections": [], "topics": [], "unassigned": []}

    forced: dict[str, str] = {}
    for t in tps:
        for o in t["overrides"]:
            if o.get("ku"):
                forced[o["ku"]] = (o.get("to") or "").lstrip("· ").strip()

    def expect_of(sec: str) -> list[str]:
        base = {m for m, v in per.items() if v["section"] == sec and m not in forced}
        return sorted(base | {m for m, s in forced.items() if s == sec})

    for t in tps:
        members = expect_of(t["section"])
        block = render_members(members, cs, per)
        new = f"---{t['path'].read_text(encoding='utf-8').split('---', 2)[1]}---" \
              + replace_auto(t["body"], block)
        t["path"].write_text(new, encoding="utf-8")
        payload["topics"].append({
            "topic_id": t["topic_id"], "question": t["question"],
            "section": t["section"], "status": t["status"],
            "members": members, "count": len(members),
        })

    for s in stat:
        payload["sections"].append({k: s[k] for k in ("title", "start", "end")} |
                                   {"count": len(expect_of(s["title"]))})
    claimed = {m for t in payload["topics"] for m in t["members"]}
    payload["unassigned"] = sorted(set(cs) - claimed)
    STRUCT.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    MAP_MD.write_text(render_map(payload, cs), encoding="utf-8")
    return payload


def render_map(p: dict, cs: dict) -> str:
    L = ["# 结构层现状（脚本生成，勿手改）", "",
         f"- 生成：{p['generated']}　状态：**{p['status']}**　来源：{'、'.join('`'+x+'`' for x in p.get('sources', []))}",
         "- 生成器：`scripts/structure.py`　契约：`01-domain/structure-policy.yml`", "",
         "归属依据是**证据行号落在原文哪一节**，属编目推断，不是语义涌现。"
         "改法见契约 §1。", "",
         "| 主题 | 研究问题 | 成员 | 对应分节 |", "|---|---|---:|---|"]
    for t in p["topics"]:
        L.append(f"| `{t['topic_id']}` | {t['question']} | {t['count']} | "
                 f"{t['section']} |")
    L += ["", "## 原文分节与成员数", "", "| 分节 | 行区间 | 主属 KU |", "|---|---|---:|"]
    for s in p["sections"]:
        L.append(f"| {s['title']} | L{s['start']}–L{s['end']} | {s['count']} |")
    if p["unassigned"]:
        L += ["", "## 未归属主题（理由逐条记在 _pending.yml）", ""]
        for ku in p["unassigned"]:
            L.append(f"- `{ku}`（{cs.get(ku, {}).get('title', ku)}）")
    L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="结构层：重算归属、核验主题声明")
    ap.add_argument("--check", action="store_true", help="只核验不写")
    ap.add_argument("--list", action="store_true", help="打印归属明细")
    args = ap.parse_args()

    if args.check:
        ok, detail = check()
        print(f"[{'PASS' if ok else 'FAIL'}] 结构层：{detail}")
        return 0 if ok else 1

    if args.list:
        per, stat = recompute()
        for s in stat:
            print(f"{s['title']}（L{s['start']}–L{s['end']}）{len(s['members'])} 张")
            for m in s["members"]:
                v = per[m]
                print(f"    {m:32s} 证据 {v['rows']:2d} 行  {v['counts']}")
        return 0

    p = write()
    print(f"已写：{len(p['topics'])} 个主题 / {len(p['sections'])} 节 / "
          f"{len(p['unassigned'])} 张未归属")
    ok, detail = check()
    print(f"[{'PASS' if ok else 'FAIL'}] 写后自检：{detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
