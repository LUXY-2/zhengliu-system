#!/usr/bin/env python3
"""mention 表（L3.4）：判过但没建卡的对象，一个都不许消失。

## 这张表解决什么

`ledger.yml` 只记「入账了什么」，判成 reject 的对象在账本里只剩一行 `card: null`，
连它当时为什么被判掉、原文哪句话说到了它，都查不到了。P8 的要求是
「reject 不删除，进池可复活」—— 池子得是个能翻的东西，不能是「大家都知道判过」。
所以把 79 个对象里没建卡的 28 个（pending 23 + reject 5）整表落成可读文件。

## 这张表不是什么

不是「原文里出现过的所有名词」。那要靠机械抽取，实测覆盖率只有 41.8%（放宽到子串 50.6%），
做出来会是一张缺一半、还把半张噪声当对象的表。本表只收**已经过语义判定、且判了不建卡**的，
范围由 `ch01.verdicts.yml` 唯一决定 —— 判定表加一条，本表重跑就多一行。

## 复活条件怎么来的

不写「待议」这种空话。三类各有一条机械可判的出路：
  gap:*      缺口转正后重议（转正需 ≥3 例实证，AGENTS 铁律 3）
  type:xxx   类型有了但准入没过，补齐四问中缺的那条再议
  reject     除非原文出现超出「仅提及」的实质陈述，否则不复活

用法：
    python scripts/mentions.py             # 重建 03-knowledge/intake/ch01.mentions.yml
    python scripts/mentions.py --check     # 只校验游离项（判定表有、表里没有）
    python scripts/mentions.py --list      # 打印池子
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
VERDICTS = ROOT / "03-knowledge" / "intake" / "ch01.verdicts.yml"
OUT = ROOT / "03-knowledge" / "intake" / "ch01.mentions.yml"

# reject 的作者各自被哪本书的卡吸收了。判 reject 说的是「不作为人物单独建卡」，
# 不等于这个人从此无关；书卡里还写着他们的名字。P8 要复活时得知道先看哪张卡。
REJECT_ABSORBED_BY = {
    "克莱夫·庞廷": "publications/world-history-a-new-perspective",
    "J. M. 罗伯茨": "publications/history-of-the-world",
    "休·昂纳": "publications/the-visual-arts-a-history",
    "约翰·弗莱明": "publications/the-visual-arts-a-history",
    "玛丽琳·斯托克斯塔德": "publications/art-history",
}

REVIVE = {
    "gap": "缺口转正后重议。转正需 ≥3 例实证来源（AGENTS 铁律 3），单例不足以开类型",
    "type": "类型已有，卡在准入：补齐 admission.yml 四问里没过的那条再议",
    "reject": "除非原文出现超出「仅提及」的实质陈述（年代、动作、主张任一），否则不复活",
}


def pool_of(entry: dict) -> str:
    if entry.get("verdict") == "reject":
        return "reject"
    target = str(entry.get("expect") or entry.get("type") or "")
    return "gap" if target.startswith("gap:") else "type"


def build() -> dict:
    data = yaml.safe_load(VERDICTS.read_text(encoding="utf-8")) or {}
    entries: list[dict] = []

    for e in data.get("entries") or []:
        if e.get("verdict") == "admit":
            continue
        pool = pool_of(e)
        ev = e.get("evidence") or []
        item = {
            "name": e["name"],
            "role": e.get("role"),
            "verdict": e.get("verdict"),
            "target": e.get("expect") or e.get("type"),
            "pool": pool,
            "lines": sorted({x.get("line_start") for x in ev if x.get("line_start")}),
            "quotes": [{"line": x.get("line_start"), "text": x.get("quote")} for x in ev],
            "why": (e.get("note") or "").strip(),
            "revive": REVIVE[pool],
        }
        if e["name"] in REJECT_ABSORBED_BY:
            item["absorbed_by"] = REJECT_ABSORBED_BY[e["name"]]
        entries.append(item)

    counts = {"total": len(entries)}
    for p in ("gap", "type", "reject"):
        counts[p] = sum(1 for x in entries if x["pool"] == p)

    return {
        "meta": {
            "chapter": (data.get("meta") or {}).get("chapter"),
            "source_file": (data.get("meta") or {}).get("source_file"),
            "generated_by": "scripts/mentions.py（脚本生成，勿手改）",
            "generated_at": date.today().isoformat(),
            "counts": counts,
            "rule": (
                "本表收「已判定但未建卡」的对象：pending 23 + reject 5 = 28。"
                "范围由 ch01.verdicts.yml 唯一决定，判定表加一条本表重跑即多一行。"
                "不是「原文出现过的所有词」——那要靠机械抽取，覆盖率仅 41.8%，会缺一半、又把噪声当对象。"
            ),
            "why_reject_kept": (
                "reject 的对象仍有价值，两个用处：一是判别口径的负样本（下次遇到同类可对照），"
                "二是 P8 复活池。判 reject 说的是「不作为该类型单独建卡」，不是「此人不存在于本书」。"
            ),
            "revive_rules": REVIVE,
        },
        "entries": entries,
    }


def render(data: dict) -> str:
    head = (
        "# mention 表 —— 判过但没建卡的对象（L3.4）\n"
        "#\n"
        "# 由 scripts/mentions.py 从 ch01.verdicts.yml 生成，勿手改。\n"
        "# 改判定表后重跑：python scripts/mentions.py\n"
        "# 校验：python scripts/mentions.py --check（判定表有、本表无 → 退 1）\n"
    )
    body = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200)
    return head + body


def load() -> dict:
    if not OUT.is_file():
        return {}
    return yaml.safe_load(OUT.read_text(encoding="utf-8")) or {}


def check() -> tuple[bool, str]:
    built = build()
    on_disk = load()
    if not on_disk:
        return (False, f"{OUT.relative_to(ROOT)} 不存在，先跑 scripts/mentions.py")

    want = {e["name"] for e in built["entries"]}
    have = {e["name"] for e in on_disk.get("entries") or []}
    missing = sorted(want - have)
    stale = sorted(have - want)
    problems = []
    if missing:
        problems.append(f"判定表里未建卡、表里没有：{missing}")
    if stale:
        problems.append(f"表里有、判定表里已不是未建卡：{stale}")
    if problems:
        return (False, "；".join(problems))

    c = built["meta"]["counts"]
    return (True, f"{c['total']} 项在池（缺口 {c['gap']} / 类型 {c['type']} / reject {c['reject']}），与判定表一致")


def main() -> int:
    ap = argparse.ArgumentParser(description="mention 表：判过但没建卡的对象")
    ap.add_argument("--check", action="store_true", help="只校验，不写文件")
    ap.add_argument("--list", action="store_true", help="打印池子")
    args = ap.parse_args()

    if args.check:
        ok, msg = check()
        print(("✓ " if ok else "✗ ") + msg)
        return 0 if ok else 1

    data = build()
    if args.list:
        for e in data["entries"]:
            print(f"[{e['pool']:6s}] {e['name']:12s} {e['verdict']:8s} "
                  f"{str(e['target']):28s} L{','.join(map(str, e['lines']))}")
        return 0

    OUT.write_text(render(data), encoding="utf-8")
    c = data["meta"]["counts"]
    print(f"已写出 {OUT.relative_to(ROOT)}：{c['total']} 项"
          f"（缺口 {c['gap']} / 类型 {c['type']} / reject {c['reject']}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
