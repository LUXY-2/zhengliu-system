#!/usr/bin/env python3
"""把三个全局判读文件拆成按卡文件。

为什么：全局单文件意味着「写一张卡 ＝ 重写所有人的判读」。两张卡并行跑，后写的赢，
前一张的判读就没了。`_review.yml` 的 `meta.scope` 是手维护的列表，已经在提示这件事。

目标布局（`<type>` 与 `<slug>` 取自卡片位置）：
    03-knowledge/evidence/<type>/<slug>.review.yml     行级判读
    03-knowledge/evidence/<type>/<slug>.claims.jsonl   陈述级判读
    03-knowledge/evidence/<type>/<slug>.bundles.yml    组合支持
没有内容就不建文件，不建空文件。

不改：`_relation_reviews.jsonl`。边天然跨卡（subject 与 object 分属两张卡），拆到卡里必然重复。

安全：
  1 `--check` 只报打算怎么拆，不动磁盘
  2 `--apply` 写入后逐条回环比对，丢失任何一条就整体中止并退出 2，不删原文件
  3 回环比对通过才删三个原文件；原文件另有 `evidence.pre-split/` 备份

用法：
    python scripts/split_reviews.py --check
    python scripts/split_reviews.py --apply
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "03-knowledge" / "evidence"
UNITS = ROOT / "03-knowledge" / "units"

GLOBAL = {
    "review": EV / "_review.yml",
    "claims": EV / "_claim_reviews.jsonl",
    "bundles": EV / "_support_bundles.yml",
}


def load_reviews() -> list[dict]:
    p = GLOBAL["review"]
    if not p.is_file():
        return []
    return list((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("rows") or [])


def load_claims() -> list[dict]:
    p = GLOBAL["claims"]
    if not p.is_file():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def load_bundles() -> list[dict]:
    p = GLOBAL["bundles"]
    if not p.is_file():
        return []
    return list((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("bundles") or [])


def evidence_owner() -> dict[str, str]:
    """evidence_id → slug。从证据表反查，避免在 review 行里再存一份 ku_id。"""
    owner: dict[str, str] = {}
    for p in sorted(EV.glob("*/*.md")):
        for line in p.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("| evd-"):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if len(cells) >= 2:
                    if cells[1] != p.stem:
                        raise SystemExit(f"{p.name}: 证据 {cells[0]} 的 ku_id={cells[1]} 与文件名不符，先修证据表")
                    owner[cells[0]] = p.stem
    return owner


def card_type_dir() -> dict[str, str]:
    return {p.stem: p.parent.name for p in sorted(UNITS.glob("*/*.md"))}


def plan() -> dict[str, dict]:
    """slug → {"review": [...], "claims": [...], "bundles": [...]}"""
    reviews, claims, bundles = load_reviews(), load_claims(), load_bundles()
    owner = evidence_owner()
    type_of = card_type_dir()

    orphan_ev = [r.get("evidence_id") for r in reviews if r.get("evidence_id") not in owner]
    if orphan_ev:
        raise SystemExit(f"这些证据号在证据表里找不到归属：{orphan_ev}")
    no_card = [c["claim_id"] for c in claims if c.get("ku_id") not in type_of]
    if no_card:
        raise SystemExit(f"这些陈述的 ku_id 没有对应卡片：{no_card}")

    out: dict[str, dict] = {}

    def bucket(slug: str) -> dict:
        return out.setdefault(slug, {"review": [], "claims": [], "bundles": []})

    for r in reviews:
        bucket(owner[r["evidence_id"]])["review"].append(r)
    for c in claims:
        bucket(c["ku_id"])["claims"].append(c)
    by_claim = {c["claim_id"]: c for c in claims}
    for b in bundles:
        c = by_claim.get(b.get("claim_id"))
        if c is None:
            raise SystemExit(f"组合支持引用未判读的陈述 {b.get('claim_id')}")
        bucket(c["ku_id"])["bundles"].append(b)
    return out


def write_all(planned: dict[str, dict]) -> dict[str, list[Path]]:
    type_of = card_type_dir()
    written: dict[str, list[Path]] = {}
    for slug, parts in sorted(planned.items()):
        d = EV / type_of[slug]
        d.mkdir(parents=True, exist_ok=True)
        paths = []
        if parts["review"]:
            p = d / f"{slug}.review.yml"
            p.write_text(render_yaml({
                "meta": {"ku_id": slug, "level": "row_level",
                         "contract": "01-domain/evidence-schema.yml",
                         "note": "只判「这条引文支持哪句话」，不判整卡状态"},
                "rows": parts["review"],
            }), encoding="utf-8")
            paths.append(p)
        if parts["claims"]:
            p = d / f"{slug}.claims.jsonl"
            p.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in parts["claims"]) + "\n",
                         encoding="utf-8")
            paths.append(p)
        if parts["bundles"]:
            p = d / f"{slug}.bundles.yml"
            p.write_text(render_yaml({
                "meta": {"ku_id": slug, "level": "bundle_level",
                         "note": "同组多证据只是同一处说法的几截，不提高独立印证度"},
                "bundles": parts["bundles"],
            }), encoding="utf-8")
            paths.append(p)
        written[slug] = paths
    return written


HEADERS = {
    "review": "# 行级判读：只属于本卡。判读粒度 evidence_id → claim_ids / stance / support_review。\n",
    "claims": "# 陈述级判读：只属于本卡，一行一条。claim_id 稳定，指纹由脚本算。\n",
    "bundles": "# 组合支持：只属于本卡。independence 照实写 same_group，不因条数多升格。\n",
}


def render_yaml(data: dict) -> str:
    kind = "review" if "rows" in data else "bundles"
    return HEADERS[kind] + yaml.safe_dump(data, allow_unicode=True, sort_keys=False,
                                          width=200, default_flow_style=False)


def reload_split(planned: dict[str, dict]) -> tuple[dict, dict, dict]:
    """从新布局读回来，用来做回环比对。"""
    reviews, claims, bundles = {}, {}, {}
    for slug in planned:
        d = EV / card_type_dir()[slug]
        f = d / f"{slug}.review.yml"
        if f.is_file():
            for r in (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("rows") or []:
                reviews[r["evidence_id"]] = r
        f = d / f"{slug}.claims.jsonl"
        if f.is_file():
            for ln in f.read_text(encoding="utf-8").splitlines():
                if ln.strip():
                    c = json.loads(ln)
                    claims[c["claim_id"]] = c
        f = d / f"{slug}.bundles.yml"
        if f.is_file():
            for b in (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("bundles") or []:
                bundles[b["claim_id"]] = b
    return reviews, claims, bundles


def canon(d: dict) -> str:
    return json.dumps(d, ensure_ascii=False, sort_keys=True)


def roundtrip(orig: tuple[list, list, list], back: tuple[dict, dict, dict]) -> list[str]:
    o_rev = {r["evidence_id"]: r for r in orig[0]}
    o_clm = {c["claim_id"]: c for c in orig[1]}
    o_bun = {b["claim_id"]: b for b in orig[2]}
    errs = []
    for label, o, b in (("行级判读", o_rev, back[0]), ("陈述判读", o_clm, back[1]), ("组合支持", o_bun, back[2])):
        if len(o) != len(b):
            errs.append(f"{label}：原有 {len(o)} 条，读回 {len(b)} 条")
        for k in o:
            if k not in b:
                errs.append(f"{label}：{k} 丢失")
            elif canon(o[k]) != canon(b[k]):
                errs.append(f"{label}：{k} 内容变了")
        for k in b:
            if k not in o:
                errs.append(f"{label}：{k} 是多出来的（不该有）")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description="判读文件分卡")
    ap.add_argument("--check", action="store_true", help="只报计划")
    ap.add_argument("--apply", action="store_true", help="写入并回环比对，通过才删原文件")
    args = ap.parse_args()
    if not (args.check or args.apply):
        ap.error("要 --check 或 --apply 之一")

    planned = plan()
    n = {k: sum(len(v[k]) for v in planned.values()) for k in ("review", "claims", "bundles")}
    print(f"计划：{len(planned)} 张卡 / 行级 {n['review']} 条 / 陈述 {n['claims']} 条 / 组合 {n['bundles']} 条")
    for slug, parts in sorted(planned.items()):
        print(f"  {slug:32} review {len(parts['review']):2}  claims {len(parts['claims']):2}  bundles {len(parts['bundles'])}")

    if args.check:
        return 0

    orig = (load_reviews(), load_claims(), load_bundles())
    write_all(planned)
    back = reload_split(planned)
    errs = roundtrip(orig, back)
    if errs:
        print("\n回环比对失败，已中止，原文件未删：")
        for e in errs:
            print("  ✗", e)
        print("\n从 03-knowledge/evidence.pre-split/ 整体还原后再来")
        return 2

    for p in GLOBAL.values():
        if p.is_file():
            p.unlink()
            print(f"已删全局文件 {p.relative_to(ROOT)}")
    print(f"\n回环比对通过：{n['review']} / {n['claims']} / {n['bundles']} 条一条不少")
    return 0


if __name__ == "__main__":
    sys.exit(main())
