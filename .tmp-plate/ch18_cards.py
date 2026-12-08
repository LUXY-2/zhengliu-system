# -*- coding: utf-8 -*-
"""给 ch18 的降级条目回填「受影响的卡」：该伪标题行到下一个标题行之间的卡。"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import structure as S  # noqa: E402

p = ROOT / "01-domain" / "plate-headings.yml"
d = yaml.safe_load(p.read_text(encoding="utf-8"))
src = "ch18-avant-garde"
md = S.source_mds()[src]
heads = [ln for ln, _ in S.heading_rows(md)]
total = md.read_text(encoding="utf-8").count("\n") + 1
rows: dict[str, int] = {}
for pth in (ROOT / "03-knowledge" / "units").glob("*/*.md"):
    t = pth.read_text(encoding="utf-8")
    if f"doc_id: {src}" not in t:
        continue
    m = re.search(r"^    line_start:\s*(\d+)", t, re.M)
    if m:
        rows[pth.stem] = int(m.group(1))

for it in d["demoted"]:
    if it["source"] != src:
        continue
    ln = int(it["line"])
    nxt = min([h for h in heads if h > ln], default=total + 1)
    it["cards"] = sorted(k for k, v in rows.items() if ln < v < nxt)

blocks = []
for k in ("restored", "demoted", "exempt"):
    blocks.append(k + ":" + chr(10) + "".join(
        yaml.safe_dump([e], allow_unicode=True, sort_keys=False) for e in d[k]))
head = p.read_text(encoding="utf-8").split("restored:")[0].split("demoted:")[0]
p.write_text(head + (chr(10) * 2).join(blocks) + chr(10), encoding="utf-8")
for it in d["demoted"]:
    if it["source"] == src:
        print(it["line"], len(it["cards"]), it["cards"][:4])
