#!/usr/bin/env python
"""分批建卡的登记与校验。

只管机械事实，不判语义：
  - 批次计划里的对象，是否恰好等于 ledger 的待建集合（不重不漏）
  - slug 是否唯一、原文行号是否越界
  - 每批的卡/证据表/派生状态落在哪一步

为什么需要它：42 张分 7 批，靠人记「这批做了几张、下一批从哪个开始」必然出错。
错法有两种，都很贵：重复建卡（同对象两张 slug）和漏建（数字对不上却没人发现）。
所以判据放在脚本里，`--check` 可以当门禁。

用法：
  python scripts/batch.py --check          # 门禁：不重不漏、slug 唯一、行号不越界
  python scripts/batch.py --list           # 7 批总表 + 每批进度
  python scripts/batch.py --batch B3       # 该批对象清单（写提示词时用）
  python scripts/batch.py --next           # 下一个该做的批次
  python scripts/batch.py --json           # 机器可读
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "01-domain" / "batch-plan.yml"
LEDGER = ROOT / "03-knowledge" / "ledger.yml"
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
SOURCE = ROOT / "02-sources" / "ch01-prehistory" / "ch01-prehistory.md"


def load() -> tuple[dict, dict]:
    plan = yaml.safe_load(PLAN.read_text(encoding="utf-8"))
    ledger = yaml.safe_load(LEDGER.read_text(encoding="utf-8"))
    return plan, ledger


def flat_objects(plan: dict) -> list[dict]:
    """把批次计划拍平成对象列表，补上所属批次与该对象的目录名。"""
    out = []
    for b in plan["batches"]:
        for o in b["objects"]:
            o = dict(o)
            o["batch"] = b["id"]
            o["batch_title"] = b["title"]
            # 批次状态 pending / in_progress / done。缺省按 pending，
            # 这样老计划不写 status 也不会被判成已完成。
            o["batch_status"] = (b.get("status") or "pending").strip()
            o["type"] = o.get("type") or b["type"]
            o["type_plural"] = b.get("type_plural") if isinstance(b.get("type_plural"), str) else None
            if not o["type_plural"]:
                o["type_plural"] = {"publication": "publications", "procedure": "procedures"}.get(
                    o["type"], o["type"] + "s")
            out.append(o)
    return out


def progress(o: dict) -> str:
    """单卡落在哪一步：无卡 / 有卡无证据 / 有卡有证据。"""
    card = UNITS / o["type_plural"] / f"{o['slug']}.md"
    evd = EVID / o["type_plural"] / f"{o['slug']}.md"
    if not card.is_file():
        return "no_card"
    if not evd.is_file():
        return "card_only"
    return "with_evidence"


_NOISE = str.maketrans("", "", "·・ 　-—–、,，()（）")


def norm(s: str) -> str:
    return s.translate(_NOISE)


def name_in_line(name: str, line: str) -> str:
    """对象名与原文行的对应关系，三级：

    strict  整名逐字命中；
    normed  去掉间隔号、空格、破折号后命中（「克里斯蒂安·斯泰恩森·托姆森」对原文无间隔号的写法）；
    partial 只有片段命中（「绳纹装饰」对「常用装饰为绳子按压所形成的图案」）。

    partial 不算错也不封锁：cases.jsonl 的 note 已声明「原文未给统一名称，此处用描述性名称」。
    但必须显式列出来——建卡时这些名字不许当成原文用词写进断言。
    """
    if name in line:
        return "strict"
    if norm(name) in norm(line):
        return "normed"
    frags = [name[i:i + 2] for i in range(len(name) - 1) if name[i:i + 2].strip()]
    if frags and any(f in line for f in frags):
        return "partial"
    return "none"


def check(plan: dict, ledger: dict) -> tuple[list[str], list[str]]:
    problems: list[str] = []
    hints: list[str] = []
    objs = flat_objects(plan)

    # 1 合计与声明一致
    if len(objs) != plan["meta"]["total_objects"]:
        problems.append(f"计划对象 {len(objs)} 个，meta 声明 {plan['meta']['total_objects']} 个")
    if len(plan["batches"]) != plan["meta"]["total_batches"]:
        problems.append(f"批次 {len(plan['batches'])} 个，meta 声明 {plan['meta']['total_batches']} 个")

    # 2 与 ledger 待建集合互等（不重不漏）
    #
    # done 批次的对象已经建完，ledger 里自然就有卡了，不该再算进「待建集合」。
    # 所以：mine 只取未完成批次的对象；同时反向校验「标了 done 的批次必须每张卡都落地」——
    # 只靠人改 status 就能把一批划过去，那这个 status 就是装饰品。
    todo = {o["name"] for o in ledger["objects"]
            if o.get("verdict") == "admit" and not o.get("card")}
    mine = [o["name"] for o in objs if o["batch_status"] != "done"]
    for bid in sorted({o["batch"] for o in objs if o["batch_status"] == "done"}):
        lost = [o["name"] for o in objs
                if o["batch"] == bid and progress(o) != "with_evidence"]
        if lost:
            problems.append(f"{bid} 标为 done，但以下对象没卡或没证据表：{lost}")
    dup = {n for n in mine if mine.count(n) > 1}
    if dup:
        problems.append(f"同一对象被切进多批：{sorted(dup)}")
    missing = todo - set(mine)
    extra = set(mine) - todo
    if missing:
        problems.append(f"ledger 待建里有 {len(missing)} 个没进计划：{sorted(missing)}")
    if extra:
        problems.append(f"计划里有 {len(extra)} 个不是待建对象（已有卡或非 admit）：{sorted(extra)}")

    # 3 slug 唯一（跨批、跨类型都不许撞）
    slugs = [o["slug"] for o in objs]
    for s in {s for s in slugs if slugs.count(s) > 1}:
        problems.append(f"slug 重复：{s}")

    # 4 行号不越界，且该行确实提到这个对象名
    lines = SOURCE.read_text(encoding="utf-8").splitlines() if SOURCE.is_file() else []
    for o in objs:
        ln = int(o["line"])
        if ln < 1 or ln > len(lines):
            problems.append(f"{o['name']}: 行号 L{ln} 越界（原文共 {len(lines)} 行）")
            continue
        how = name_in_line(o["name"], lines[ln - 1])
        if how == "none":
            problems.append(f"{o['name']}: L{ln} 原文里找不到该名（行号或名字对不上）")
        elif how == "partial":
            hints.append(f"{o['name']}: L{ln} 只有片段命中原文——此名是抽取器归纳的描述性名称，"
                         f"建卡时不许当原文用词")

    # 5 卡目录必须存在（建卡前就该在，否则脚本会写到错地方）
    for plural in {o["type_plural"] for o in objs}:
        if not (UNITS / plural).is_dir():
            problems.append(f"卡目录不存在：03-knowledge/units/{plural}/")
    return problems, hints


def render_list(plan: dict) -> None:
    objs = flat_objects(plan)
    by_batch: dict[str, list[dict]] = {}
    for o in objs:
        by_batch.setdefault(o["batch"], []).append(o)
    print(f"{'批':<4}{'类型':<12}{'对象':>3}  {'有卡':>4}{'有证据':>6}  {'状态':<12}标题")
    for b in plan["batches"]:
        items = by_batch[b["id"]]
        n_card = sum(1 for o in items if progress(o) != "no_card")
        n_ev = sum(1 for o in items if progress(o) == "with_evidence")
        flag = "✓" if n_ev == len(items) else ("…" if n_card else " ")
        st = items[0]["batch_status"]
        print(f"{b['id']:<4}{b['type']:<12}{len(items):>3}  {n_card:>4}{n_ev:>6}  {st:<12}{flag} {b['title']}")
    done = sum(1 for o in objs if progress(o) == "with_evidence")
    print(f"\n合计 {len(objs)} 个对象：已建卡 {sum(1 for o in objs if progress(o) != 'no_card')}，"
          f"有证据表 {done}，待建 {sum(1 for o in objs if progress(o) == 'no_card')}")


def render_batch(plan: dict, bid: str) -> int:
    b = next((x for x in plan["batches"] if x["id"] == bid), None)
    if not b:
        print(f"没有批次 {bid}", file=sys.stderr)
        return 2
    print(f"{b['id']} {b['title']}  类型={b['type']}  对象 {len(b['objects'])} 个\n")
    print("这批为什么这么切：")
    for line in b["why"].strip().splitlines():
        print("  " + line.strip())
    print()
    print(f"{'#':>2} {'对象':<22}{'slug':<30}{'L':>5}  备注")
    for i, o in enumerate(b["objects"], 1):
        st = {"no_card": "未建", "card_only": "有卡", "with_evidence": "有证据"}[progress(o)]
        print(f"{i:>2} {o['name']:<22}{o['slug']:<30}{o['line']:>5}  [{st}] {o.get('note','')}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="门禁：不重不漏、slug 唯一、行号对得上")
    ap.add_argument("--list", action="store_true", help="7 批总表与进度")
    ap.add_argument("--batch", metavar="ID", help="输出某批清单")
    ap.add_argument("--next", action="store_true", help="下一个该做的批次")
    ap.add_argument("--json", action="store_true", help="机器可读")
    args = ap.parse_args()

    plan, ledger = load()
    objs = flat_objects(plan)

    if args.json:
        print(json.dumps([{**o, "progress": progress(o)} for o in objs], ensure_ascii=False, indent=1))
        return 0

    if args.batch:
        return render_batch(plan, args.batch)

    if args.next:
        for b in plan["batches"]:
            if (b.get("status") or "pending").strip() == "done":
                continue
            if any(progress(o) != "with_evidence" for o in flat_objects({"batches": [b]})):
                print(b["id"], b["title"])
                return 0
        print("全部批次已完成")
        return 0

    problems, hints = check(plan, ledger)
    if problems:
        print("✗ 分批计划有问题：")
        for p in problems:
            print("   -", p)
    else:
        print(f"✓ 分批计划自洽：{len(objs)} 个对象 / {len(plan['batches'])} 批，"
              f"与 ledger 待建集合互等，slug 唯一，行号全部命中原文")
    if hints:
        print("\n提示（不算错，但建卡时要知道）：")
        for h in hints:
            print("   ·", h)

    if args.list or args.check:
        print()
        render_list(plan)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
