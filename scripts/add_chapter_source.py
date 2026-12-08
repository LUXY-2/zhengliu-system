#!/usr/bin/env python3
"""给已有卡补「另一章的来源」，不新建卡。

为什么单独写：跨章同物只留一张卡，但另一章的证据必须落在同一张卡上，
否则 sources 只记首建章、证据表也只有首建章，读者无法从卡回到本章原文。
手工要做同时改五处——sources 条目 / source_count / 证据行 / 陈述 / 行级判读——
并重算指纹，漏一处 check_pipeline 就红，所以做成脚本。

引文不手抄：SPEC 只给本行的起止标记，脚本从原文行里切出子串，
OCR 的空格、全半角与断字因此不会进证据表。

用法：
    python scripts/add_chapter_source.py scripts/specs/ch22_sources.py --dry
    python scripts/add_chapter_source.py scripts/specs/ch22_sources.py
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
FIELDS = yaml.safe_load((ROOT / "01-domain" / "field-schema.yml").read_text(encoding="utf-8"))
TYPE_DIR = {"person": "persons", "institution": "institutions", "work": "works",
            "publication": "publications", "term": "terms", "event": "events",
            "place": "places", "procedure": "procedures"}


def fp(ku: str, text: str, evs: list[str]) -> str:
    return hashlib.sha256(f"{ku}|{text}|{','.join(sorted(evs))}".encode()).hexdigest()[:12]


def esc(s: str) -> str:
    return str(s).replace("\\", "\\\\").replace('"', '\\"')


def load_spec(path: Path):
    spec = importlib.util.spec_from_file_location("spec", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def find_card(slug: str) -> Path:
    hits = list(KN.glob(f"units/*/{slug}.md"))
    if len(hits) != 1:
        raise SystemExit(f"[错误] {slug} 命中 {len(hits)} 张卡")
    return hits[0]


def next_id(text: str, prefix: str) -> str:
    """取卡内同前缀的最大编号 +1；位宽沿用现有写法（evd 三位、clm 两位），
    不按行数推，删过行或 slug 自带数字都不会撞号。"""
    found = re.findall(rf"{re.escape(prefix)}-(\d{{2,3}})\b", text)
    width = max((len(x) for x in found), default=3)
    nxt = (max(int(x) for x in found) + 1) if found else 1
    return f"{nxt:0{width}d}"


def slice_quote(line: str, start: str, end: str) -> str:
    i = line.find(start)
    if i < 0:
        raise SystemExit(f"[错误] 起点标记不在行内：{start}")
    j = line.find(end, i)
    if j < 0:
        raise SystemExit(f"[错误] 终点标记不在起点之后：{end}")
    return line[i:j + len(end)]


def main() -> int:
    ap = argparse.ArgumentParser(description="给已有卡补另一章的来源")
    ap.add_argument("spec", help="scripts/specs/<name>.py")
    ap.add_argument("--dry", action="store_true", help="只打印，不写盘")
    args = ap.parse_args()

    mod = load_spec(Path(args.spec))
    C = mod.CHAPTER
    src_id, ch, today = C["source"], C["id"], C["today"]
    src_md = ROOT / f"02-sources/{src_id}/{src_id}.md"
    if not src_md.is_file():
        raise SystemExit(f"[错误] 原文不存在：{src_md}")
    lines = src_md.read_text(encoding="utf-8").splitlines()

    done = 0
    for raw in mod.ADD:
        parts = [x.strip() for x in raw.split("|")]
        if len(parts) != 8:
            raise SystemExit(f"[错误] 应当是 8 段，实际 {len(parts)}：{raw[:40]}")
        slug, line_s, start, end, field, value, claim_text, scope = parts
        line = int(line_s)

        card = find_card(slug)
        ctext = card.read_text(encoding="utf-8")
        fm_text = ctext.split("---", 2)[1]
        fm = yaml.safe_load(fm_text)
        ctype = fm.get("type")
        allowed = [f["key"] for f in FIELDS["types"][ctype]["fields"]]
        if field not in allowed:
            raise SystemExit(f"[错误] {slug}：field={field} 不在 {ctype} 的字段里")
        if any(s.get("doc_id") == src_id for s in (fm.get("sources") or [])):
            raise SystemExit(f"[错误] {slug}：已登记 {src_id}，不要重复补")

        quote = slice_quote(lines[line - 1], start, end)

        ev_path = KN / "evidence" / card.parent.name / f"{slug}.md"
        claim_path = ev_path.with_suffix(".claims.jsonl")
        review_path = ev_path.with_suffix(".review.yml")
        ev_text = ev_path.read_text(encoding="utf-8")
        evd = f"evd-{slug}-{next_id(ev_text, f'evd-{slug}')}"
        clm = f"clm-{slug}-{next_id(claim_path.read_text(encoding='utf-8'), f'clm-{slug}')}"

        print(f"[{slug}] L{line} {evd} {clm} field={field}")
        print(f"    引文：{quote[:80]}{'…' if len(quote) > 80 else ''}")
        if args.dry:
            done += 1
            continue

        # ① 卡片 frontmatter：追加来源、改计数与 updated
        block = ["  - citation: \"" + esc(C["citation"]) + "\"",
                 f"    location: \"L{line}，{esc(C['title'])}\"",
                 f"    doc_id: {src_id}",
                 f"    chapter_id: {ch}",
                 f"    source_file: {src_md.relative_to(ROOT).as_posix()}",
                 f"    line_start: {line}",
                 f"    line_end: {line}"]
        fmlines = fm_text.splitlines()
        ins = next(i for i, l in enumerate(fmlines) if l.startswith("created:"))
        fmlines[ins:ins] = block
        count = len(fm["sources"]) + 1
        fmlines = [f"source_count: {count}" if l.startswith("source_count:") else l for l in fmlines]
        fmlines = [f"updated: {today}" if l.startswith("updated:") else l for l in fmlines]
        body = ctext.split("---", 2)[2]

        # ② 证据表：加一行（9 列，引文逐字）
        row = (f"| {evd} | {slug} | {field} | {src_id} | L{line} | {quote} | {scope} | "
               f"{C['group']} | — |")
        ev_text = ev_text.rstrip("\n") + "\n" + row + "\n"

        # ③ 陈述：加一条，指纹同步
        claim = {"claim_id": clm, "ku_id": slug, "field": field, "claim_scope": scope,
                 "claim_text": claim_text, "evidence_ids": [evd], "outcome": "supported",
                 "confidence_note": "本章原文逐字给出，补证不改变首建章的判断",
                 "reviewer": "agent（未经人工复核）", "reviewed_at": today,
                 "fingerprint": fp(slug, claim_text, [evd])}
        cl_text = claim_path.read_text(encoding="utf-8").rstrip("\n") + "\n" + \
            json.dumps(claim, ensure_ascii=False) + "\n"

        # ④ 行级判读：加一行，挂上本条陈述
        rv = review_path.read_text(encoding="utf-8").rstrip("\n")
        rv += (f"\n- evidence_id: {evd}\n  claim_ids:\n  - {clm}\n  stance: supports\n"
               f"  support_review: 本章原句逐字给出，补的是同一对象在另一章的记述。\n")

        # ⑤ 卡片正文：原文陈述加一条、字段表填值、验证状态补本行
        blines = body.splitlines()
        h = blines.index("## 原文陈述")
        last = max(i for i, l in enumerate(blines) if i > h and l.startswith("- "))
        blines.insert(last + 1, f"- {quote}（L{line}）")
        for i, l in enumerate(blines):
            if not l.startswith(f"| {field} |"):
                continue
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if cells[1] in ("未核对", "", "—"):
                cells[1] = value
                cells[2] = evd
            else:
                cells[2] = cells[2] + "、" + evd
            blines[i] = "| " + " | ".join(cells) + " |"
            break
        for i, l in enumerate(blines):
            if l.startswith("L6："):
                new = f"；{src_id} L{line}"
                blines[i] = l.replace("。`consensus", f"{new}。`consensus") if "。`consensus" in l \
                    else l + new
                break

        card.write_text("---\n" + "\n".join(fmlines) + "\n---" + "\n".join(blines) + "\n",
                        encoding="utf-8")
        ev_path.write_text(ev_text, encoding="utf-8")
        claim_path.write_text(cl_text, encoding="utf-8")
        review_path.write_text(rv, encoding="utf-8")
        done += 1

    print(f"[done] {done} 张卡{'（dry）' if args.dry else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
