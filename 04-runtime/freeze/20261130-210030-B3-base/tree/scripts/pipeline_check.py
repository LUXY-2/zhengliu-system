#!/usr/bin/env python3
"""管道覆盖检查：把《知识蒸馏系统搭建手册》九层，逐条对成「有没有可核的物证」。

这个脚本只回答一个问题：**这一层现在有没有东西能证明它已经在跑**。
它不判证据是否充分、关系是否成立、结构是否合理 —— 那些是语义判读，脚本一碰就错。

台账读 `01-domain/pipeline-coverage.yml`，脚本里不存第二份清单。

用法：
    python scripts/pipeline_check.py                 # 报表（缺项退 0）
    python scripts/pipeline_check.py --strict        # 有缺项退 1
    python scripts/pipeline_check.py --layer L4      # 只看一层
    python scripts/pipeline_check.py --report 04-runtime/pipeline-coverage.md
    python scripts/pipeline_check.py --json

退出码：0 全有 / 1 有缺项（仅 --strict）/ 2 台账本身有问题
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
COVERAGE = ROOT / "01-domain" / "pipeline-coverage.yml"
UNITS_GLOB = "03-knowledge/units/*/*.md"


# ── 卡片探针 ────────────────────────────────────────────────
# 探针只数事实，不下判断。判断留给 04-runtime 里的人工结论。
def _cards() -> list[tuple[Path, dict | None]]:
    out = []
    for p in sorted(ROOT.glob(UNITS_GLOB)):
        text = p.read_text(encoding="utf-8")
        fm = None
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) >= 3:
                try:
                    fm = yaml.safe_load(parts[1]) or {}
                except yaml.YAMLError:
                    fm = None
        out.append((p, fm))
    return out


def _probe_field_evidence_coverage(cards) -> tuple[bool, str]:
    """有多少张卡做到了「每个有值字段都有证据行」。

    注意：逐字引文住在证据表里，不在卡片正文（手册 §5 卡内只记位置，§6.1 才存引文）。
    所以这里查的不是「卡里有没有引文」，而是「卡里的值有没有被证据接住」。
    """
    STATUS = _load_sibling("status")
    claims = _load_claims()
    bundles = _load_bundles()
    full = []
    for p, _ in cards:
        st = STATUS.card_state(p, claims, bundles)
        uncovered = [f for f, s in st["field_states"].items()
                     if s == "unverified" and st["reasons"].get(f, "").startswith("有值无据")]
        if st["field_states"] and not uncovered:
            full.append(p.stem)
    return (
        bool(full),
        f"{len(full)}/{len(cards)} 张卡做到字段级证据全覆盖" + (f"（{', '.join(full)}）" if full else ""),
    )


def _probe_sources_doc_id(cards) -> tuple[bool, str]:
    ok = []
    for p, fm in cards:
        srcs = (fm or {}).get("sources") or []
        if any(isinstance(s, dict) and s.get("doc_id") for s in srcs):
            ok.append(p)
    return (bool(ok), f"{len(ok)}/{len(cards)} 张卡在 sources[] 顶层有 doc_id")


def _probe_status_source(cards) -> tuple[bool, str]:
    """状态是否派生而来。派生器不在，或卡上没有派生标记，都算没有。

    这里不判状态值对不对 —— 那是证据层的活。只判「这个值有没有出处」。
    """
    deriv = (ROOT / "scripts" / "status.py").is_file()
    marked = [p for p, fm in cards if (fm or {}).get("status_source") == "derived"]
    manual = len(cards) - len(marked)
    return (
        bool(deriv) and len(cards) > 0 and manual == 0,
        f"{len(cards) - manual}/{len(cards)} 张卡带派生标记；派生器{'已就位' if deriv else '未就位'}",
    )


def _probe_relation_predicates(cards) -> tuple[bool, str]:
    counts: dict[str, int] = {}
    for _, fm in cards:
        for r in (fm or {}).get("relations") or []:
            if isinstance(r, dict) and r.get("relation_type"):
                k = str(r["relation_type"])
                counts[k] = counts.get(k, 0) + 1
    total = sum(counts.values())
    if not total:
        return (False, "0 条关系边")
    table = ROOT / "01-domain" / "predicates.yml"
    used = "、".join(f"{k}×{v}" for k, v in sorted(counts.items(), key=lambda x: -x[1]))
    if not table.exists():
        return (False, f"{total} 条卡内边用到 {len(counts)} 个谓词（{used}），无谓词表可校验")
    allowed = set((yaml.safe_load(table.read_text(encoding="utf-8")) or {}).get("predicates") or {})
    outside = [k for k in counts if k not in allowed]
    return (
        not outside,
        f"{total} 条卡内边 / {len(counts)} 种谓词，全部在表内" if not outside
        else f"表外谓词：{outside}（{used}）",
    )


def _load_sibling(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _load_claims() -> dict:
    """判读已按卡拆分：evidence/<type>/<slug>.claims.jsonl。"""
    ev = ROOT / "03-knowledge" / "evidence"
    out = {}
    for p in sorted(ev.glob("*/*.claims.jsonl")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                c = json.loads(line)
                out[c["claim_id"]] = c
    return out


def _load_bundles() -> dict:
    ev = ROOT / "03-knowledge" / "evidence"
    out = {}
    for p in sorted(ev.glob("*/*.bundles.yml")):
        for b in (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("bundles") or []:
            out[b["claim_id"]] = b
    return out


def _probe_ledger(cards) -> tuple[bool, str]:
    """分类账是否与磁盘一致。只认「能重算出同样结果」，不认「文件存在」。"""
    lg = _load_sibling("ledger")
    data = lg.build()
    d = lg.diff(lg.load_ledger(), data)
    if d:
        return (False, f"账本与磁盘 {len(d)} 处不一致：{d[0]}")
    c = data["meta"]["counts"]
    return (True, f"{c['total']} 个对象已入账，admit 待建 {c['admit_without_card']}")


PROBES = {
    "field_evidence_coverage": _probe_field_evidence_coverage,
    "cards_original_quote": _probe_field_evidence_coverage,
    "sources_doc_id": _probe_sources_doc_id,
    "evidence_status_filled": _probe_status_source,
    "status_source": _probe_status_source,
    "relation_predicates": _probe_relation_predicates,
    "ledger_in_sync": _probe_ledger,
}


# ── 单条检查 ────────────────────────────────────────────────
def run_item(item: dict, cards) -> dict:
    spec = item.get("check") or {}
    kind = spec.get("kind")
    ok, detail = False, ""

    if kind == "file":
        p = ROOT / spec["path"]
        ok, detail = p.is_file(), spec["path"] if p.is_file() else "不存在"
    elif kind == "file_contains":
        p = ROOT / spec["path"]
        if not p.is_file():
            ok, detail = False, f"{spec['path']} 不存在"
        else:
            hit = spec["needle"] in p.read_text(encoding="utf-8")
            ok, detail = hit, f"{spec['path']} {'含' if hit else '不含'}「{spec['needle']}」"
    elif kind == "dir":
        p = ROOT / spec["path"]
        ok, detail = p.is_dir(), spec["path"] if p.is_dir() else "不存在"
    elif kind == "script":
        p = ROOT / spec["path"]
        ok, detail = p.is_file(), spec["path"] if p.is_file() else "不存在"
    elif kind == "glob":
        n = len(list(ROOT.glob(spec["pattern"])))
        need = int(spec.get("min", 1))
        ok = n >= need
        detail = f"{n} 项（需 ≥{need}）"
    elif kind == "cards":
        probe = PROBES.get(spec.get("probe", ""))
        if not probe:
            return {**item, "ok": False, "detail": f"未知探针 {spec.get('probe')}", "error": True}
        ok, detail = probe(cards)
    else:
        return {**item, "ok": False, "detail": f"未知 check.kind={kind}", "error": True}

    return {**item, "ok": ok, "detail": detail}


def layer_rows(layer: dict, cards) -> list[dict]:
    return [run_item(it, cards) for it in layer.get("items") or []]


# ── 报表 ────────────────────────────────────────────────────
def render(rows_by_layer: list[tuple[dict, list[dict]]], config: dict) -> str:
    lines = []
    total = sum(len(r) for _, r in rows_by_layer)
    have = sum(1 for _, rs in rows_by_layer for r in rs if r["ok"])
    miss = total - have

    lines.append("# 管道覆盖台账（脚本生成，勿手改）\n")
    lines.append(f"- 生成日期：{date.today().isoformat()}")
    lines.append(f"- 台账版本：{config.get('meta', {}).get('coverage_version')}")
    lines.append(f"- 手册：`{config.get('meta', {}).get('handbook')}`")
    lines.append(f"- 合计 **{total}** 项：已具备 **{have}**，缺失 **{miss}**\n")

    lines.append("## 总览\n")
    lines.append("| 层 | 名称 | 项数 | 已具备 | 缺失 |")
    lines.append("|---|---|---:|---:|---:|")
    for layer, rs in rows_by_layer:
        h = sum(1 for r in rs if r["ok"])
        lines.append(f"| {layer['id']} | {layer['name']} | {len(rs)} | {h} | {len(rs) - h} |")
    lines.append("")

    for layer, rs in rows_by_layer:
        lines.append(f"## {layer['id']} {layer['name']}")
        lines.append(f"\n手册：{layer.get('handbook', '')}；职责：{layer.get('owns', '')}\n")
        lines.append("| 项 | 物证 | 状态 | 实测 |")
        lines.append("|---|---|---|---|")
        for r in rs:
            mark = "有" if r["ok"] else "**缺**"
            lines.append(f"| {r['id']} {r['name']} | {r.get('proves', '')} | {mark} | {r['detail']} |")
        missing = [r for r in rs if not r["ok"] and r.get("fallback")]
        if missing:
            lines.append("\n替代物（不等于满足契约）：")
            for r in missing:
                lines.append(f"- `{r['id']}`：{r['fallback']}")
        lines.append("")

    pend = config.get("pending_decisions") or []
    if pend:
        lines.append("## 台账判不了、须人决定\n")
        lines.append("| 编号 | 事项 |")
        lines.append("|---|---|")
        for p in pend:
            lines.append(f"| {p['id']} | {p['zh']} |")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="手册九层覆盖检查")
    ap.add_argument("--strict", action="store_true", help="有缺项返回 1")
    ap.add_argument("--layer", help="只看某一层，如 L4")
    ap.add_argument("--report", metavar="PATH", help="写 Markdown 报告")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    if not COVERAGE.is_file():
        print(f"[错误] 台账不存在：{COVERAGE}")
        return 2
    config = yaml.safe_load(COVERAGE.read_text(encoding="utf-8")) or {}
    layers = config.get("layers") or []
    if not layers:
        print("[错误] 台账没有 layers")
        return 2

    cards = _cards()
    rows_by_layer = []
    for layer in layers:
        if args.layer and layer["id"] != args.layer:
            continue
        rows_by_layer.append((layer, layer_rows(layer, cards)))

    bad = [(l, r) for l, rs in rows_by_layer for r in rs if r.get("error")]
    if bad:
        for l, r in bad:
            print(f"[台账错误] {r['id']}: {r['detail']}")
        return 2

    if args.json:
        payload = {
            "generated": date.today().isoformat(),
            "layers": [
                {
                    "id": l["id"],
                    "name": l["name"],
                    "items": [
                        {"id": r["id"], "name": r["name"], "ok": r["ok"], "detail": r["detail"]}
                        for r in rs
                    ],
                }
                for l, rs in rows_by_layer
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif args.report:
        out = ROOT / args.report
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(rows_by_layer, config), encoding="utf-8")
        print(f"已写出：{out}")
    else:
        total = sum(len(rs) for _, rs in rows_by_layer)
        have = sum(1 for _, rs in rows_by_layer for r in rs if r["ok"])
        for layer, rs in rows_by_layer:
            h = sum(1 for r in rs if r["ok"])
            print(f"\n{layer['id']} {layer['name']}  {h}/{len(rs)}")
            for r in rs:
                mark = "有  " if r["ok"] else "缺  "
                print(f"  [{mark}] {r['id']} {r['name']} —— {r['detail']}")
        print(f"\n合计 {have}/{total} 项已具备，缺 {total - have} 项。")

    total = sum(len(rs) for _, rs in rows_by_layer)
    have = sum(1 for _, rs in rows_by_layer for r in rs if r["ok"])
    if args.strict and have < total:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
