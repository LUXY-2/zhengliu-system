#!/usr/bin/env python3
"""SPEC 引文反查：每条 quote 必须在本行内逐字命中（空白按 \\s* 放宽，容忍 OCR 断字）。"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    ch = sys.argv[1]
    sp = importlib.util.spec_from_file_location(ch, ROOT / "scripts" / "specs" / f"{ch}.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    src = ROOT / "02-sources" / m.CHAPTER["source"] / f"{m.CHAPTER['source']}.md"
    lines = src.read_text(encoding="utf-8").splitlines()
    bad = 0
    for raw in m.ADMIT:
        p = [x.strip() for x in raw.split("|")]
        if len(p) != 8:
            print("SEG", len(p), raw[:50])
            bad += 1
            continue
        name, _, line, q = p[0], p[1], p[2], p[3]
        ln = int(line)
        if not (1 <= ln <= len(lines)):
            print("RANGE", name, ln)
            bad += 1
            continue
        pat = re.compile(r"\s*".join(re.escape(c) for c in q))
        if pat.search(lines[ln - 1]):
            continue
        hits = [i + 1 for i, s in enumerate(lines) if pat.search(s)]
        print(f"MISS {name} L{ln} q={q[:36]} hits={hits[:4]}")
        bad += 1
    print("total", len(m.ADMIT), "bad", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
