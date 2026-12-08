#!/usr/bin/env python3
"""转写覆盖核对（L2.2）：MinerU 导出的 md 有没有漏掉 PDF 上的正文。

## 为什么不是「md 对 content_list」

台账原本写的是「须有 MinerU content_list 逐块比对」。实际拿到的只有
`MinerU_markdown_*.md`，content_list.json 当时没有保存，微信目录里也没有。
造一个 content_list 出来再比对，等于自己给自己出题、自己判卷 —— 那不是物证。

改用 PDF 文本层作对照源。理由：content_list 本身就是从这份 PDF 解析来的中间物，
PDF 才是上游。直接对 PDF 比对，比对 content_list 更强一层，且不依赖一份已经不存在的文件。

## 判什么

先把两边都归一化到「只留字」：去掉全部空白、标点、Markdown 标记、图片链接、URL。
中文排版允许同一句在 PDF 里被折断成三行、在 md 里是一个段落，归一化之后两边应当逐字相同。

再用 difflib 做字符级对齐：

- PDF 有、md 没有 → **漏段**（这是本脚本要找的东西）
- md 有、PDF 没有 → **增补**（可能是图注、编者补全，也可能只是图里的字被 OCR 出来）

已知的跨页断裂会以「漏段」的形式出现在这里，且能与 `_catalog.md` 登记的断裂 1/2/3
互相印证 —— 若某处断裂在 PDF 上也补不出字，说明那段确实没印出来，不是转写丢的。

## 只报告，不改写

`02-sources/` 只追加。本脚本绝不修改 md 去「补全」，也不把 PDF 的字回填进引文。
漏段只落成报告，修不修、怎么修是人的决定。

用法：
    python scripts/coverage_audit.py                     # 全部来源，写 04-runtime/
    python scripts/coverage_audit.py ch01-prehistory    # 只查一份
    python scripts/coverage_audit.py --check            # 只判不退报告（门禁用）

退出码：0 无漏段 / 1 有漏段 / 2 跑不起来（缺 PDF、缺库）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

import yaml

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "02-sources"
OUT_DIR = ROOT / "04-runtime"

# 只留字。中文标点、英文标点、空白、Markdown 语法、URL 一律丢掉。
# 不统一全半角、不统一简繁 —— 那属于改写，不是核对。
KEEP = re.compile(r"[^\u3400-\u4dbf\u4e00-\u9fffA-Za-z0-9]")

# 少于这个长度的片段不报：多半是断行处的单字差异，看不过来也用不上。
MIN_SPAN = 8


def normalize(text: str) -> str:
    return KEEP.sub("", text)


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_pages(path: Path) -> list[list[str]]:
    """按页取行。返回行而不是整页字符串，是为了先把页眉页脚摘掉。

    这份 PDF 每页顶部是「第1章史前时代」、底部是页码与「世界设计史1」，
    它们不在 md 里是正常的，不摘掉的话每次都会在「漏段」里刷出 5 处假阳性，
    而真漏段只有几处 —— 噪声盖过信号，报告就没人看了。
    """
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf  # 旧名，PyMuPDF < 1.24
        except ImportError:
            raise SystemExit(
                "[错误] 需要 PyMuPDF 才能读 PDF 文本层：pip install pymupdf\n"
                "       没装库不等于没有漏段 —— 这一项应报「无法核对」，不要报「已核对」。")
    doc = pymupdf.open(path)
    return [page.get_text().splitlines() for page in doc]


def strip_furniture(pages: list[list[str]]) -> tuple[list[str], list[str]]:
    """摘页眉页脚。

    判据两条，都不依赖这份书的书名：
      1. 纯页码行：归一化后 1–4 位纯数字。
      2. 书眉行：归一化后 ≤12 字，且在 ≥3 个页面上出现同一串。
    被摘掉的东西照样列出来，报告里可见 —— 摘了不等于没发生过。
    """
    seen: dict[str, int] = {}
    for lines in pages:
        for raw in set(normalize(x) for x in lines if x.strip()):
            if 0 < len(raw) <= 12 and not raw.isdigit():
                seen[raw] = seen.get(raw, 0) + 1

    kept_pages: list[str] = []
    removed: list[str] = []
    for lines in pages:
        kept: list[str] = []
        for raw in lines:
            n = normalize(raw)
            if n and (n.isdigit() and len(n) <= 4 or (len(n) <= 12 and seen.get(n, 0) >= 3)):
                removed.append(raw.strip())
                continue
            kept.append(raw)
        kept_pages.append("\n".join(kept))
    return kept_pages, sorted(set(removed))


def md_body(path: Path) -> str:
    """去掉 frontmatter、图片链接、URL，只留正文。

    图片链接里的哈希串会被归一化成几十个无意义字符，若不清掉，
    每次都会在「增补」里刷出一堆假片段。
    """
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)   # ![alt](url)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"^\s*#{1,6}\s*", "", text, flags=re.M)
    return text


def _also_in_md(seg: str, md_norm: str) -> bool:
    """这段在 md 里到底有没有 —— 只是位置不同，还是真的没有。

    字符级对齐只认顺序：md 把三条图版说明挪到了文末，对齐就会把它报成
    「PDF 有、md 无」，同时在「增补」里报同样一段。同一段文字一边算丢一边算多，
    这是对齐算法的假象，不是转写缺陷。
    所以对每个缺口再回查一次 md：整段能命中，或 8 字窗口命中 ≥75%，判「错位」。
    """
    if seg in md_norm:
        return True
    if len(seg) < 8:
        return False
    windows = [seg[i:i + 8] for i in range(0, len(seg) - 7, 4)]
    if not windows:
        return False
    hit = sum(1 for w in windows if w in md_norm)
    return hit / len(windows) >= 0.75


def spans_between(a: str, b: str, page_starts) -> tuple[list, list, list, float]:
    """把 a（PDF）对齐到 b（md）。

    返回 (真漏段, 错位段, 增补, 覆盖率)。两类缺口分开，是因为处置完全不同：
    真漏段要登记、要人决定补不补；错位只是 md 把图注挪了位置，不缺字。
    """
    sm = SequenceMatcher(None, a, b, autojunk=False)
    missing: list[dict] = []
    moved: list[dict] = []
    extra: list[dict] = []
    matched = 0

    def page_index(off: int) -> int:
        lo, hi = 0, len(page_starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if page_starts[mid] <= off:
                lo = mid
            else:
                hi = mid - 1
        return lo

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            matched += i2 - i1
            continue
        if i2 - i1 >= MIN_SPAN:
            seg = a[i1:i2]
            item = {
                "page": page_index(i1) + 1,
                "chars": i2 - i1,
                "text": seg,
                "md_context_before": b[max(0, j1 - 12):j1],
            }
            (moved if _also_in_md(seg, b) else missing).append(item)
        if j2 - j1 >= MIN_SPAN:
            extra.append({
                "chars": j2 - j1,
                "text": b[j1:j2],
            })

    ratio = matched / len(a) if a else 0.0
    return missing, moved, extra, ratio


def audit(slug: str) -> dict:
    d = SOURCES / slug
    md = d / f"{slug}.md"
    pdf = d / f"{slug}.pdf"
    if not md.is_file():
        raise SystemExit(f"[错误] 缺少 md：{md}")
    if not pdf.is_file():
        raise SystemExit(
            f"[错误] 缺少与 {slug} 配对的 PDF：{pdf}\n"
            "       没有对照源就无法做覆盖核对。请把原件副本放进 02-sources，"
            "不要用「只查断裂」冒充覆盖核对。")

    pages = pdf_pages(pdf)
    page_texts_raw, furniture = strip_furniture(pages)
    page_texts = [normalize(p) for p in page_texts_raw]
    page_starts: list[int] = []
    buf: list[str] = []
    off = 0
    for pt in page_texts:
        page_starts.append(off)
        buf.append(pt)
        off += len(pt)
    pdf_norm = "".join(buf)
    md_norm = normalize(md_body(md))

    if not pdf_norm:
        raise SystemExit(f"[错误] {pdf.name} 抽不出文本层（可能是扫描件），覆盖核对无从做起")

    missing, moved, extra, ratio = spans_between(pdf_norm, md_norm, page_starts)

    return {
        "source": slug,
        "md": str(md.relative_to(ROOT)).replace("\\", "/"),
        "pdf": str(pdf.relative_to(ROOT)).replace("\\", "/"),
        "md_sha256": sha256_of(md),
        "pdf_sha256": sha256_of(pdf),
        "pdf_pages": len(pages),
        "furniture_removed": furniture,
        "pdf_chars": len(pdf_norm),
        "md_chars": len(md_norm),
        "coverage": round(ratio, 4),
        "missing": missing,
        "missing_chars": sum(m["chars"] for m in missing),
        "moved": moved,
        "moved_chars": sum(m["chars"] for m in moved),
        "extra": extra,
        "extra_chars": sum(e["chars"] for e in extra),
    }


def render(reports: list[dict]) -> str:
    L: list[str] = []
    L.append("# 转写覆盖核对（L2.2）\n")
    L.append(f"- 生成日期：{date.today().isoformat()}")
    L.append("- 脚本：`scripts/coverage_audit.py`")
    L.append("- 对照源：**PDF 文本层**，不是 MinerU content_list（原因见脚本头注）\n")
    L.append("| 来源 | 页 | PDF 字数 | md 字数 | 覆盖率 | 真漏段 | 错位 | 判定 |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---|")
    for r in reports:
        verdict = "通过" if not r["missing"] else f"**{len(r['missing'])} 处漏段**"
        L.append(f"| {r['source']} | {r['pdf_pages']} | {r['pdf_chars']} | {r['md_chars']} | "
                 f"{r['coverage']:.2%} | {len(r['missing'])} | {len(r['moved'])} | {verdict} |")
    L.append("")

    for r in reports:
        L.append(f"## {r['source']}\n")
        L.append(f"- md `{r['md']}` sha256 `{r['md_sha256'][:12]}`")
        L.append(f"- pdf `{r['pdf']}` sha256 `{r['pdf_sha256'][:12]}`")
        L.append(f"- 覆盖率 {r['coverage']:.2%}（对齐 {r['pdf_chars'] - r['missing_chars']} / {r['pdf_chars']} 字）")
        if r.get("furniture_removed"):
            L.append(f"- 已摘版式行（页眉/页码，不算漏段）：{'、'.join(r['furniture_removed'])}")
        L.append("")
        if r["missing"]:
            L.append("### 真漏段（PDF 有、md 里也搜不到）\n")
            L.append("| 页 | 字数 | 片段 | 前文锚点 |")
            L.append("|---:|---:|---|---|")
            for m in r["missing"]:
                seg = m["text"].replace("|", "／")
                L.append(f"| {m['page']} | {m['chars']} | {seg} | …{m['md_context_before']} |")
            L.append("")
            L.append("> 只报告，不回填。`02-sources/` 只追加，补不补是人的决定。\n")
        else:
            L.append("### 真漏段\n\n无。PDF 每一页的正文都能在 md 里逐字找到。\n")
        if r["moved"]:
            L.append(f"### 错位（{len(r['moved'])} 段 / {r['moved_chars']} 字，md 里有、只是位置不同）\n")
            L.append("对齐算法只认顺序，把「图注被移到文末」报成丢失。已回查确认存在，不计漏段。\n")
            for m in r["moved"]:
                seg = m["text"].replace("|", "／")
                L.append(f"- p{m['page']} {m['chars']} 字：{seg[:56]}{'…' if m['chars'] > 56 else ''}")
            L.append("")
        if r["extra"]:
            L.append("### 增补（md 有、PDF 文本层无）\n")
            L.append(f"共 {len(r['extra'])} 段、{r['extra_chars']} 字。常见来源：图版说明、"
                     "图内文字、编者补的括注。**不等于错**，但引文只能用 PDF 上有的句子。\n")
            for e in r["extra"][:12]:
                seg = e["text"].replace("|", "／")
                L.append(f"- {seg[:60]}{'…' if e['chars'] > 60 else ''}（{e['chars']} 字）")
            if len(r["extra"]) > 12:
                L.append(f"- ……余 {len(r['extra']) - 12} 段见同名 json")
            L.append("")
    return "\n".join(L)


def registered_status(reports: list[dict], gaps_path: Path | None = None) -> tuple[bool, str]:
    """漏段是否都登记了 —— 这才是门禁判的东西。

    退出码不能按「漏段是否为 0」来定：原文自身跨页缺字，md 修不了，
    那样这一层永远是红的，红久了就没人看。判的是「数清了并且有人认领」。

    与 pipeline_check 的 transcription_coverage 探针共用这一个实现，
    避免「脚本说红、台账说绿」两套口径。
    """
    gaps_path = gaps_path or (ROOT / "01-domain" / "transcription-gaps.yml")
    if not gaps_path.is_file():
        return (False, f"登记表不存在：{gaps_path.relative_to(ROOT)}")
    reg = (yaml.safe_load(gaps_path.read_text(encoding="utf-8")) or {}).get("sources") or {}

    bad: list[str] = []
    parts: list[str] = []
    for r in reports:
        slug = r["source"]
        g = reg.get(slug)
        if not g:
            bad.append(f"{slug}: 未登记")
            continue
        if g.get("md_sha256") != r["md_sha256"] or g.get("pdf_sha256") != r["pdf_sha256"]:
            bad.append(f"{slug}: 登记表指纹与报告不符，登记已过期")
            continue
        heads = [(m.get("page"), str(m.get("head") or "")) for m in g.get("missing") or []]
        for m in r.get("missing") or []:
            if not any(m["page"] == pg and m["text"].startswith(h[:10]) for pg, h in heads):
                bad.append(f"{slug}: p{m['page']} 漏段未登记 →「{m['text'][:24]}…」")
        ids = "、".join(str(m.get("id")) for m in g.get("missing") or []) or "无"
        parts.append(f"{slug} 覆盖率 {r['coverage']:.2%}、真漏段 {len(r.get('missing') or [])} 处已登记（{ids}）、"
                     f"错位 {len(r.get('moved') or [])} 段")

    if bad:
        return (False, "；".join(bad))
    return (True, "；".join(parts))


def main() -> int:
    ap = argparse.ArgumentParser(description="转写覆盖核对：md 有没有漏掉 PDF 正文")
    ap.add_argument("sources", nargs="*", help="来源目录名，省略则全部")
    ap.add_argument("--check", action="store_true", help="只判不写报告")
    args = ap.parse_args()

    slugs = args.sources or sorted(
        p.parent.name for p in SOURCES.glob("*/*.pdf"))
    slugs = [s for s in slugs if not s.startswith(".")]
    if not slugs:
        print("[错误] 02-sources 下没有任何 PDF 对照源")
        return 2

    reports = [audit(s) for s in slugs]

    if not args.check:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / "transcription-coverage.json").write_text(
            json.dumps({"generated": date.today().isoformat(), "reports": reports},
                       ensure_ascii=False, indent=2), encoding="utf-8")
        (OUT_DIR / "transcription-coverage.md").write_text(render(reports), encoding="utf-8")

    for r in reports:
        print(f"{r['source']}: 覆盖率 {r['coverage']:.2%}，"
              f"真漏段 {len(r['missing'])} 处 / {r['missing_chars']} 字，"
              f"错位 {len(r['moved'])} 段，增补 {len(r['extra'])} 段 / {r['extra_chars']} 字")
        for m in r["missing"]:
            print(f"    p{m['page']} {m['chars']}字：「{m['text'][:40]}…」")

    if not args.check:
        print(f"\n已写出 04-runtime/transcription-coverage.md / .json")

    ok, msg = registered_status(reports)
    print(("✓ " if ok else "✗ ") + msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
