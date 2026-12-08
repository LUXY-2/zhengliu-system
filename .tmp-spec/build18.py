# -*- coding: utf-8 -*-
"""把三批条目编译成 scripts/specs/ch18.py，并报告锚串找不到/行号偏移的条目。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_part1 import CH, R      # noqa: E402
from ch18_part2 import R2         # noqa: E402
from ch18_part3 import R3         # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "02-sources" / CH["source"] / (CH["source"] + ".md")
lines = SRC.read_text(encoding="utf-8").splitlines()

# 已在第4—17章建过卡的对象不重复建：波德莱尔（ch?）、鲁道夫·库奇（ch17 表现主义字体）。
# 本章证据应作为 sources 行补进老卡，见 04-runtime/ch18-build-log.md 遗留项。
DROP = {"查尔斯·波德莱尔", "鲁道夫·库奇",
        # slug 冲突：老卡已在别的章建过同一对象，改名不是本次任务，直接不重复建
        "梅森立体主义", "艺术世界", "欧米加工坊", "托马斯·比维克"}

rows, bad = [], []
for name, typ, field, slug, en, anchor, hint, claim in R + R2 + R3:
    if name in DROP:
        continue
    hits = [i + 1 for i, l in enumerate(lines) if anchor in l]
    if not hits:
        bad.append(("MISS", name, anchor))
        continue
    ln = min(hits, key=lambda x: (abs(x - hint), x))
    if ln != hint:
        bad.append(("SHIFT", name, f"hint {hint} -> {ln}（候选 {hits[:4]}）"))
    q = anchor
    if q not in lines[ln - 1]:
        bad.append(("BADQ", name, ln))
        continue
    if "|" in q or "\n" in q:
        bad.append(("PIPE", name, q))
        continue
    for v in (name, typ, field, slug, en, claim):
        if "|" in v:
            bad.append(("PIPE", name, v))
    rows.append(f'    "{name}|{typ}|{ln}|{q}|{slug}|{en}|{field}|{claim}",')

out = [
    "# 第18章语义判读 SPEC。每条：name|type|line|quote|slug|name_en|field|claim_text",
    "# 本章特殊：意大利未来主义一节的标题在 OCR 中丢失（该页是《费加罗报》版面图），",
    "# 已在 01-domain/plate-headings.yml 的 restored 里按 L210 补回边界，标题取自本章文献综述分节。",
    "CHAPTER = {",
]
for k in ("id", "source", "title", "citation", "group", "original_path", "today", "review_due"):
    out.append(f'    "{k}": "{CH[k]}",')
out += ["}", "", "ADMIT = [", *rows, "]", ""]
(ROOT / "scripts" / "specs" / "ch18.py").write_text("\n".join(out), encoding="utf-8")

print("条目", len(rows), "问题", len(bad))
for b in bad:
    print(*b)
