#!/usr/bin/env python3
"""分类账：把 79 个判定对象逐个对到「卡 / 证据 / 状态」，一条命令回答做到了哪一步。

为什么要有它：`02-sources/_catalog.md` 写「建卡 8 张」而实际 9 张，已经漂移过一次。
凡是「必须手数才知道」的数字都会漂。这张账从三处事实源机械生成，可重算、可对账。

事实源（全部只读）：
  03-knowledge/intake/ch01.cases.jsonl     对象名、特征、role、verdict
  01-domain/decision-tree.yml + type-registry.yml   由特征推出 type（复用 classify.py，不另写一套）
  03-knowledge/units/<type>/<slug>.md      卡片（title / name_en / evidence_status）
  03-knowledge/evidence/<type>/<slug>.md   证据表

派生：
  03-knowledge/ledger.yml

匹配规则严格三序，禁止模糊匹配凑数：
  ① 对象名 == 卡 title（完全相等）
  ② 对象名 == 卡 name_en / name_original（忽略大小写与首尾空格）
  ③ 01-domain/ledger-overrides.yml 里手写的 `对象名: slug`
  三条都不中 → card 写 null，matched_by 写 none。宁可显示「未建卡」，不许认错卡。

用法：
    python scripts/ledger.py            # 重新生成 ledger.yml 并打印分布
    python scripts/ledger.py --check    # 对账：账本与磁盘是否一致（不一致退 1）
    python scripts/ledger.py --todo     # 只列待建卡的 admit
    python scripts/ledger.py --json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
UNITS = KN / "units"
EVIDENCE = KN / "evidence"
CASES = KN / "intake" / "ch01.cases.jsonl"
LEDGER = KN / "ledger.yml"
OVERRIDES = ROOT / "01-domain" / "ledger-overrides.yml"

VERDICTS = ("admit", "pending", "reject")


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_cases() -> list[dict]:
    if not CASES.is_file():
        raise SystemExit(f"找不到 {CASES.relative_to(ROOT)}")
    return [json.loads(ln) for ln in CASES.read_text(encoding="utf-8").splitlines() if ln.strip()]


def load_cards(units: Path = UNITS) -> dict[str, dict]:
    cards: dict[str, dict] = {}
    for p in sorted(units.glob("*/*.md")):
        fm = yaml.safe_load(p.read_text(encoding="utf-8").split("---")[1]) or {}
        cards[p.stem] = {"path": p, "type_dir": p.parent.name, "fm": fm}
    return cards


def load_overrides(path: Path = OVERRIDES) -> dict[str, str]:
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {str(k): str(v) for k, v in (data.get("map") or {}).items()}


def match_card(name: str, cards: dict[str, dict], overrides: dict[str, str]) -> tuple[str | None, str]:
    """返回 (slug, matched_by)。matched_by ∈ title / name_en / name_original / override / none。"""
    for slug in sorted(cards):
        if (cards[slug]["fm"].get("title") or "").strip() == name.strip():
            return slug, "title"
    low = name.strip().lower()
    if low:
        for key in ("name_en", "name_original"):
            for slug in sorted(cards):
                if str(cards[slug]["fm"].get(key) or "").strip().lower() == low:
                    return slug, key
    if name in overrides:
        return overrides[name], "override"
    return None, "none"


def build() -> dict:
    cfg = _load("classify")
    tree = cfg.Config()
    cases = load_cases()
    cards = load_cards()
    overrides = load_overrides()

    objects, used = [], {}
    for case in cases:
        one = cfg.classify_one(tree, case)
        slug, how = match_card(case["name"], cards, overrides)
        if slug:
            used.setdefault(slug, 0)
            used[slug] += 1
        card = cards.get(slug or "")
        ev = EVIDENCE / card["type_dir"] / f"{slug}.md" if card else None
        row = {
            "name": case["name"],
            "verdict": case["verdict"],
        }
        if one.get("type"):
            row["type"] = one["type"]
        else:
            row["gap"] = one.get("gap")
        row.update({
            "card": str(card["path"].relative_to(ROOT)).replace("\\", "/") if card else None,
            "evidence": (str(ev.relative_to(ROOT)).replace("\\", "/")
                         if card and ev is not None and ev.is_file() else None),
            "status": (card["fm"].get("evidence_status") if card else None),
            "matched_by": how,
        })
        objects.append(row)

    def count(pred) -> int:
        return sum(1 for o in objects if pred(o))

    counts = {"total": len(objects)}
    for v in VERDICTS:
        counts[v] = count(lambda o, v=v: o["verdict"] == v)
    counts["gap"] = count(lambda o: "gap" in o)
    counts["admit_with_card"] = count(lambda o: o["verdict"] == "admit" and o["card"])
    counts["admit_without_card"] = count(lambda o: o["verdict"] == "admit" and not o["card"])

    dups = {k: v for k, v in used.items() if v > 1}
    orphan = sorted(set(cards) - set(used))

    return {
        "meta": {
            "generated_at": date.today().isoformat(),
            "source": ["03-knowledge/intake/ch01.cases.jsonl",
                       "01-domain/decision-tree.yml",
                       "03-knowledge/units/",
                       "03-knowledge/evidence/"],
            "counts": counts,
            "cards_on_disk": len(cards),
            "cards_with_evidence": count(lambda o: bool(o["evidence"])),
            "duplicate_matches": dups,
            "orphan_cards": orphan,
            "note": "本文件由 scripts/ledger.py 生成，勿手改。数字对不上就跑 --check。",
        },
        "objects": objects,
    }


HEADER = """\
# 分类账（L3.3）：每个判定对象一行，回答「做到哪一步了」。
# 生成器：scripts/ledger.py（勿手改；改了会被 --check 抓出来）
#
# 字段说明
#   verdict     判定结论，来自 ch01.cases.jsonl
#   type / gap  由判定树从特征推出（二选一：装得下就是 type，装不下就是 gap）
#   card        卡片路径；null = 还没建
#   evidence    证据表路径；null = 有卡无证据（状态必然是 unverified）
#   status      卡上 evidence_status；null = 无卡或无此字段
#   matched_by  对象名怎么对上卡的：title / name_en / name_original / override / none
#               none 且 verdict=admit → 就是待建的那批
"""


def render(data: dict) -> str:
    return HEADER + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=200,
                                   default_flow_style=False)


def load_ledger() -> dict | None:
    if not LEDGER.is_file():
        return None
    return yaml.safe_load(LEDGER.read_text(encoding="utf-8")) or {}


def diff(old: dict | None, new: dict) -> list[str]:
    """逐对象比对，返回人类可读的差异。generated_at 不参与（日期不是事实）。"""
    if old is None:
        return ["ledger.yml 不存在"]
    out = []
    a = {o["name"]: o for o in old.get("objects") or []}
    b = {o["name"]: o for o in new["objects"]}
    for name in sorted(set(a) - set(b)):
        out.append(f"账本多出对象：{name}（cases.jsonl 里没有）")
    for name in sorted(set(b) - set(a)):
        out.append(f"账本缺对象：{name}（新增判定没入账）")
    for name in sorted(set(a) & set(b)):
        for key in ("verdict", "type", "gap", "card", "evidence", "status", "matched_by"):
            if a[name].get(key) != b[name].get(key):
                out.append(f"{name}.{key}: 账本 {a[name].get(key)!r} ≠ 实际 {b[name].get(key)!r}")
    for key, val in (new["meta"]["counts"]).items():
        if (old.get("meta", {}).get("counts") or {}).get(key) != val:
            out.append(f"counts.{key}: 账本 {(old.get('meta', {}).get('counts') or {}).get(key)!r} ≠ 实际 {val!r}")
    for key in ("cards_on_disk", "cards_with_evidence"):
        if (old.get("meta", {}) or {}).get(key) != new["meta"][key]:
            out.append(f"meta.{key}: 账本 {(old.get('meta') or {}).get(key)!r} ≠ 实际 {new['meta'][key]!r}")
    return out


def summary(data: dict) -> str:
    meta, objs = data["meta"], data["objects"]
    c = meta["counts"]
    by_bucket: dict[str, list[int]] = {}
    for o in objs:
        k = o.get("type") or f"gap:{o.get('gap')}"
        row = by_bucket.setdefault(k, [0, 0, 0])
        if o["verdict"] == "admit":
            row[0] += 1
            row[1] += 1 if o["card"] else 0
            row[2] += 1 if o["evidence"] else 0
    lines = [f"{'类型':22}{'admit':>7}{'有卡':>7}{'有证据':>8}"]
    for k in sorted(by_bucket, key=lambda x: (-by_bucket[x][0], x)):
        a, f, e = by_bucket[k]
        if a:
            lines.append(f"{k:22}{a:>7}{f:>7}{e:>8}")
    lines.append(
        f"\n对象 {c['total']}：admit {c['admit']} / pending {c['pending']} / "
        f"reject {c['reject']} / 缺口 {c['gap']}")
    lines.append(
        f"卡 {meta['cards_on_disk']} 张，有证据表 {meta['cards_with_evidence']} 张；"
        f"admit 已建卡 {c['admit_with_card']}，待建 {c['admit_without_card']}")
    if meta["duplicate_matches"]:
        lines.append(f"⚠ 一张卡被多个对象命中：{meta['duplicate_matches']}")
    if meta["orphan_cards"]:
        lines.append(f"⚠ 卡未被任何对象命中（名字对不上，需进 ledger-overrides.yml）：{meta['orphan_cards']}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="分类账生成与对账")
    ap.add_argument("--check", action="store_true", help="只对账，不写文件")
    ap.add_argument("--todo", action="store_true", help="只列待建卡的 admit")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    data = build()

    if args.todo:
        todo = [o for o in data["objects"] if o["verdict"] == "admit" and not o["card"]]
        by: dict[str, list[str]] = {}
        for o in todo:
            by.setdefault(o.get("type") or f"gap:{o.get('gap')}", []).append(o["name"])
        for k in sorted(by, key=lambda x: (-len(by[x]), x)):
            print(f"\n[{k}] {len(by[k])} 个")
            print("  " + "、".join(by[k]))
        print(f"\n待建合计 {len(todo)}")
        return 0

    if args.check:
        d = diff(load_ledger(), data)
        if d:
            print("账本与磁盘不一致：")
            for line in d:
                print("  ✗", line)
            print("\n跑 python scripts/ledger.py 重生成")
            return 1
        print(f"账本一致：{data['meta']['counts']['total']} 个对象，"
              f"卡 {data['meta']['cards_on_disk']} 张，待建 {data['meta']['counts']['admit_without_card']}")
        return 0

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    LEDGER.write_text(render(data), encoding="utf-8")
    print(summary(data))
    print(f"\n已写入 {LEDGER.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
