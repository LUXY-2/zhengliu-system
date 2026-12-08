#!/usr/bin/env python3
"""章节摄入 v0.1 —— 只做机械抽取，不做任何语义判断。

职责边界（硬约束）：
- 本脚本从章节 markdown 中抽取「候选表面形式」：括注专名、书名号、图版说明、年代。
- 它不判断候选是不是知识元，不判断类型，不合并同名项。
- 抽取不到的（无括注的中文专名，如「阿杰尔高原」「手斧」）一律不猜，
  在报告里明列为「机械抽取不可达」，交由 Agent 语义读取。

用法：
    python scripts/intake.py 章节.md --out 03-knowledge/intake/ch01
    python scripts/intake.py 章节.md --split        # 只看切段结果
    python scripts/intake.py 章节.md --damage       # 只看断裂检测
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field, asdict

from pathlib import Path

import yaml

SECTION_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
PLATE_YML = Path(__file__).resolve().parent.parent / "01-domain" / "plate-headings.yml"
IMG_RE = re.compile(r"^!\[[^\]]*\]\([^)]*\)\s*$")
CREDIT_RE = re.compile(r"^版权信息[：:]\s*(.+)$")

# 中文名 + 括注拉丁/英文名。括注允许数字与破折号（生卒年常写在括注里）。
PAREN_RE = re.compile(
    r"([\u4e00-\u9fa5·]{2,20})[”\"'』]*\s*[（(]"
    r"([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ0-9\s\.\-'’，、—&]{1,70})[）)]"
)
TITLE_RE = re.compile(r"《([^》]{1,60})》")
FIG_CAP_RE = re.compile(r"^图\s*([0-9]+)\.([0-9]{1,2})\s*[：:]\s*(.{1,120})")
FIG_REF_RE = re.compile(r"[（(]图\s*[0-9]+\.[0-9]{1,2}[）)]")
DATE_RE = re.compile(
    r"(?:约)?公元前\s*[0-9,，]{1,9}\s*年"
    r"(?:\s*(?:到|至|—|-)\s*(?:约)?公元前\s*[0-9,，]{1,9}\s*年)?"
)
ERA_RE = re.compile(r"(?:[0-9]{1,3},)?[0-9]{3,7}\s*(?:多)?万?年前")

# 句末终止标点。段落末尾不是这些字符，几乎必然是跨页被切断。
TERMINATORS = set("。！？」》”…）)")
# 只用于「低置信度」提示：这些字通常不出现在段落开头。
CONNECT_START = set("统即则")
# 结构性标题：它们出现在正文中段即使用错位。
# 括注前常被连带的虚词与动词。只作切分，不猜名字。
BOUNDARY = "的|被|称|为|是|在|和|及|如|我|这|其|有|与|从|把|对|由|以|将|了|即|亦|期|年|多|至|从"
BOUNDARY_RE = re.compile("[" + "".join(set(BOUNDARY.split("|"))) + "]")

STRUCT_HEADS = {"参考文献", "文献综述", "索引", "注释", "图片来源", "译名对照"}
# 书目条目特征：出版社线索或「姓, 名. 题名」格式
BIB_RE = re.compile(r"(Press|Prentice|Abrams|Chatto|Windus|Publications?)\s*,?\s*[0-9]{4}|^[A-Z][a-z]+, [A-Z]")


@dataclass
class Section:
    index: int
    level: int
    title: str
    start: int
    end: int = 0


@dataclass
class Para:
    index: int
    section: str
    start: int
    end: int
    text: str
    kind: str = "prose"  # prose / image / credit / heading


@dataclass
class Candidate:
    cid: str
    kind: str
    surface: str
    line: int
    section: str
    para: int
    gloss: str = ""
    ctx: str = ""
    note: str = ""
    surface_raw: str = ""


@dataclass
class Damage:
    line: int
    rule: str
    confidence: str
    detail: str
    snippet: str = ""


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def plate_skips(sid: str) -> set[int]:
    """图版页伪标题的行号：这些行不切节。

    登记表与判定理由见 01-domain/plate-headings.yml；
    不读它会把图版页上的样本字串当成章节标题，正文连带切错节。
    """
    if not PLATE_YML.is_file():
        return set()
    data = yaml.safe_load(PLATE_YML.read_text(encoding="utf-8")) or {}
    return {int(it["line"]) for it in (data.get("demoted") or [])
            if str(it.get("source")) == sid and it.get("line")}


def restored_boundaries(sid: str) -> dict[int, str]:
    """OCR 丢失小节标题后补回的边界：{起始行: 标题}。

    图版页整页替代正文页时，该页上的小节标题会一起消失，后文被并进上一节。
    登记表同上，理由与标题来源写在每条的 why 里，原文不改写。
    """
    if not PLATE_YML.is_file():
        return {}
    data = yaml.safe_load(PLATE_YML.read_text(encoding="utf-8")) or {}
    return {int(it["line"]): str(it["title"]) for it in (data.get("restored") or [])
            if str(it.get("source")) == sid and it.get("line") and it.get("title")}


def build(lines: list[str], skip: set[int] | None = None,
          restored: dict[int, str] | None = None) -> tuple[list[Section], list[Para]]:
    """切章节与段落。段落以空行为界，保留行号锚点。

    skip 是登记为伪标题的行号；restored 是补回的小节边界（行号 → 标题）。
    """
    skip = skip or set()
    restored = restored or {}
    sections: list[Section] = [Section(0, 0, "(文首)", 1)]
    paras: list[Para] = []

    buf: list[str] = []
    buf_start = 0
    pid = 0

    def flush() -> None:
        nonlocal buf, buf_start, pid
        if not buf:
            return
        text = "\n".join(buf).strip()
        if text:
            kind = "prose"
            if IMG_RE.match(text):
                kind = "image"
            elif CREDIT_RE.match(text):
                kind = "credit"
            pid += 1
            paras.append(Para(pid, sections[-1].title, buf_start, buf_start + len(buf) - 1, text, kind))
        buf = []
        buf_start = 0

    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip()
        if i in restored:
            flush()
            sections[-1].end = i - 1
            sections.append(Section(len(sections), 2, restored[i], i))
        if not line.strip():
            flush()
            continue

        m = SECTION_RE.match(line)
        if m:
            flush()
            if i in skip:
                # 图版伪标题：既不切节，也不算正文——单独记一段，抽取时跳过，
                # 免得字体样本字串被当成书名或专名。
                pid += 1
                paras.append(Para(pid, sections[-1].title, i, i, line, "plate"))
                continue
            sections[-1].end = i - 1
            sections.append(Section(len(sections), len(m.group(1)), m.group(2).strip(), i))
            continue

        if not buf:
            buf_start = i
        buf.append(line)

    flush()
    sections[-1].end = len(lines)
    return sections, paras


def extract(paras: list[Para]) -> list[Candidate]:
    """机械抽取。同一 (kind, surface) 只保留首次出现，后续出现只记次数。"""
    out: list[Candidate] = []
    seen: dict[tuple[str, str], Candidate] = {}
    counter = 0

    def add(kind: str, surface: str, para: Para, line: int, gloss: str = "", note: str = "") -> None:
        nonlocal counter
        raw = surface.strip()
        if not raw:
            return
        name = raw
        if kind == "paren_gloss":
            tail = BOUNDARY_RE.split(raw)[-1].strip()
            name = tail if len(tail) >= 2 else raw
        key = (kind, name)
        if key in seen:
            seen[key].note = (seen[key].note + f"；另出现于 L{line}").strip("；")
            return
        counter += 1
        c = Candidate(
            cid=f"c{counter:03d}", kind=kind, surface=name, line=line,
            section=para.section, para=para.index, gloss=gloss,
            ctx=para.text[:160], note=note,
            surface_raw=raw if raw != name else "",
        )
        seen[key] = c
        out.append(c)

    for p in paras:
        if p.kind in ("image", "plate"):
            continue

        for off, ln in enumerate(p.text.splitlines()):
            m = CREDIT_RE.match(ln.strip())
            if m:
                add("credit", m.group(1).strip(), p, p.start + off, note="图版版权行")
            m = FIG_CAP_RE.match(ln.strip())
            if m:
                add("figure_caption", f"图{m.group(1)}.{m.group(2)}", p, p.start + off,
                    gloss=m.group(3).strip()[:100], note="图版说明")

        for m in PAREN_RE.finditer(p.text):
            add("paren_gloss", m.group(1), p, p.start, gloss=m.group(2).strip())

        for m in TITLE_RE.finditer(p.text):
            add("title_quote", m.group(1), p, p.start, note="书名号内")

        for m in FIG_REF_RE.finditer(p.text):
            add("figure_ref", m.group(0), p, p.start, note="正文内图版引用")

        for m in DATE_RE.finditer(p.text):
            add("date_range_bce", m.group(0), p, p.start)

        for m in ERA_RE.finditer(p.text):
            add("date_ago", m.group(0), p, p.start)

    return out


def detect_damage(paras: list[Para], lines: list[str]) -> list[Damage]:
    """三条规定化检测。只有 R1 是强信号，R2/R3 是提示。"""
    out: list[Damage] = []

    for p in paras:
        if p.kind != "prose":
            continue
        body = p.text.rstrip()
        if len(body) < 15:
            continue
        # 参考文献区、书目条目、图版版权行不是正文，不参与正文断裂判断
        if p.section in {"参考文献", "文献综述"}:
            continue
        if "版权信息" in body or BIB_RE.search(body):
            continue

        # R1 段末无终止标点 → 跨页截断（强信号）
        if body[-1] not in TERMINATORS:
            out.append(Damage(p.end, "R1_tail_no_terminator", "high",
                              "段落末尾无句末标点，疑跨页被切断",
                              body[-20:]))

        # R3 段首为承接性单字 → 可能是上一页的续行（弱信号）
        if body[0] in CONNECT_START:
            out.append(Damage(p.start, "R3_orphan_head", "low",
                              "段落以几乎不作段首的字开头，疑为续行拼接（窄规则：召回低，仅命中明显孤字）",
                              body[:20]))

    # R2 结构性标题插在正文中段
    for i, line in enumerate(lines, start=1):
        m = SECTION_RE.match(line.strip())
        if not m:
            continue
        if m.group(2).strip() in STRUCT_HEADS:
            after = [p for p in paras if p.start > i and p.kind == "prose" and len(p.text) > 40]
            if after:
                out.append(Damage(i, "R2_struct_heading_midway", "medium",
                                  f"结构性标题「{m.group(2).strip()}」之后仍有 {len(after)} 段正文，疑标题错位插入",
                                  ""))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="章节摄入：机械抽取候选，不判语义")
    ap.add_argument("chapter")
    ap.add_argument("--out", help="输出目录前缀，如 03-knowledge/intake/ch01")
    ap.add_argument("--split", action="store_true", help="只打印切段结果")
    ap.add_argument("--damage", action="store_true", help="只打印断裂检测")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    path = Path(args.chapter)
    if not path.exists():
        sys.exit(f"找不到文件：{path}")

    lines = read_lines(path)
    sections, paras = build(lines, plate_skips(path.parent.name),
                            restored_boundaries(path.parent.name))
    cands = extract(paras)
    damage = detect_damage(paras, lines)

    kinds: dict[str, int] = {}
    for c in cands:
        kinds[c.kind] = kinds.get(c.kind, 0) + 1

    summary = {
        "chapter": str(path),
        "lines": len(lines),
        "sections": len(sections) - 1,
        "paragraphs": len([p for p in paras if p.kind == "prose"]),
        "candidates": len(cands),
        "by_kind": kinds,
        "damage": len(damage),
        "damage_by_rule": {r: sum(1 for d in damage if d.rule == r) for r in {d.rule for d in damage}},
    }

    if args.split:
        for s in sections:
            print(f"[S{s.index}] {'#' * s.level} {s.title}  L{s.start}-{s.end}")
        for p in paras:
            print(f"  P{p.index:>3} {p.kind:<8} L{p.start}-{p.end}  {p.text[:40]}")
        return 0

    if args.damage:
        for d in damage:
            print(f"[{d.confidence.upper():<6}] L{d.line} {d.rule}: {d.detail}")
            if d.snippet:
                print(f"         …{d.snippet}")
        print(f"\n合计 {len(damage)} 处")
        return 0

    if args.out:
        outdir = Path(args.out)
        outdir.parent.mkdir(parents=True, exist_ok=True)
        (outdir.with_suffix(".sections.json")).write_text(
            json.dumps([asdict(s) for s in sections], ensure_ascii=False, indent=2), encoding="utf-8")
        (outdir.with_suffix(".candidates.jsonl")).write_text(
            "\n".join(json.dumps(asdict(c), ensure_ascii=False) for c in cands) + "\n", encoding="utf-8")
        (outdir.with_suffix(".damage.json")).write_text(
            json.dumps([asdict(d) for d in damage], ensure_ascii=False, indent=2), encoding="utf-8")
        (outdir.with_suffix(".summary.json")).write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"已写出：{outdir}.sections.json / .candidates.jsonl / .damage.json / .summary.json")

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"章节：{path.name}")
        print(f"行数 {summary['lines']}｜小节 {summary['sections']}｜正文段 {summary['paragraphs']}")
        print(f"候选 {summary['candidates']} 项：" + "，".join(f"{k} {v}" for k, v in kinds.items()))
        print(f"断裂检测 {summary['damage']} 处：" + "，".join(f"{k} {v}" for k, v in summary["damage_by_rule"].items()))
        print("\n机械抽取不可达（本脚本一律不猜，须语义读取）：")
        print("  - 无括注的中文专名（地名、器名、文化名）")
        print("  - 无书名号的文献、无括注的人名")
        print("  - 一个对象的多处指称需合并（同物异名）")
        print("  - 判断「这一段在讲什么」")
    return 0


if __name__ == "__main__":
    sys.exit(main())
