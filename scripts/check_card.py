#!/usr/bin/env python3
"""卡片体检 v0.1 —— 按 field-schema.yml 校验一张知识元卡片。

职责边界（硬约束）：
- 只校验「公共必填是否齐全、受控值是否合法、来源计数是否自洽、关系目标是否存在」。
- 不校验类型专有字段是否写够：原文未逐项设必填，缺了只提示，不判错。
- 不判断事实真假，也不判断内容质量。脚本过不了不等于卡不能建，脚本过了更不等于卡是对的。

用法：
    python scripts/check_card.py 03-knowledge/units/works/xxx.md
    python scripts/check_card.py 03-knowledge/units/works/*.md --json

退出码：0 无错误（可有提示） / 1 有错误 / 2 文件无法解析
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = yaml.safe_load((ROOT / "01-domain" / "field-schema.yml").read_text(encoding="utf-8"))
REGISTRY = yaml.safe_load((ROOT / "01-domain" / "type-registry.yml").read_text(encoding="utf-8"))
PREDICATES = (
    yaml.safe_load((ROOT / "01-domain" / "predicates.yml").read_text(encoding="utf-8")) or {}
).get("predicates") or {}

CORE_TYPES = {t["code"] for t in REGISTRY["types"]}
CANDIDATE_TYPES = {c["code"] for c in REGISTRY.get("candidates", [])}
REQUIRED = [f["key"] for f in SCHEMA["public_required"]]

ENUMS = {
    "confidence": {"low", "medium", "high"},
    "consensus": {"tentative", "confirmed", "disputed"},
    "evidence_status": {
        "unverified",
        "source_backed",
        "partially_verified",
        "externally_verified",
        "model_supported",
    },
    "translation_status": {"confirmed", "provisional", "disputed", "machine_suggested"},
}


def split_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        raise ValueError("文件不以 --- 开头，没有 frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("frontmatter 未闭合")
    return yaml.safe_load(parts[1]) or {}, parts[2]


def empty(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip()) or v == [] or v == {}


def check(path: Path, source_roots: list[Path], strict: bool) -> dict:
    errors: list[str] = []
    hints: list[str] = []
    try:
        fm, _body = split_frontmatter(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return {"file": str(path), "errors": [f"解析失败：{exc}"], "hints": []}

    # 1 公共必填
    for key in REQUIRED:
        if empty(fm.get(key)):
            errors.append(f"缺公共必填字段 {key}")

    # 2 类型受控
    t = fm.get("type")
    if t and t not in CORE_TYPES:
        if t in CANDIDATE_TYPES:
            errors.append(f"type={t} 是候选类型，不得用于建卡")
        else:
            errors.append(f"type={t!r} 不在 8 类核心类型中：{sorted(CORE_TYPES)}")

    # 3 受控值
    for key, allowed in ENUMS.items():
        v = fm.get(key)
        if not empty(v) and v not in allowed:
            errors.append(f"{key}={v!r} 非法，应为 {sorted(allowed)} 之一")
    lv = fm.get("verification_level")
    if not empty(lv) and lv not in {f"L{i}" for i in range(1, 8)}:
        errors.append(f"verification_level={lv!r} 非法，应为 L1–L7")

    # 4 来源块与计数
    sources = fm.get("sources") or []
    if not isinstance(sources, list):
        errors.append("sources 不是列表")
        sources = []
    for i, s in enumerate(sources, 1):
        if not isinstance(s, dict):
            errors.append(f"sources[{i}] 不是对象")
            continue
        if empty(s.get("citation")):
            errors.append(f"sources[{i}] 缺 citation")
        if empty(s.get("location")):
            errors.append(f"sources[{i}] 缺 location")
        ref = s.get("evidence_ref") or {}
        # 先看顶层（迁移后），再回落到旧嵌套（未迁移的卡）
        sf = s.get("source_file") or ref.get("source_file")
        if sf:
            cands = [Path(sf)] + [r / sf for r in source_roots]
            if not any(c.exists() for c in cands):
                msg = f"sources[{i}].source_file 找不到：{sf}"
                if strict or not source_roots:
                    errors.append(msg + "（可用 --source-root 指定原语料根）")
                else:
                    hints.append(msg + "（已给 --source-root，仍不在任何根下）")
        if empty(s.get("doc_id") or ref.get("doc_id")):
            errors.append(f"sources[{i}] 缺 doc_id（证据表的 source_id 要靠它对齐）")
    if not empty(fm.get("source_count")) and fm["source_count"] != len(sources):
        errors.append(f"source_count={fm['source_count']} 与 sources 条数 {len(sources)} 不符")

    # 5 关系块：键齐全 + 谓词受控 + domain/range（手册 §7.1「未列入的谓词不得使用」）
    for i, r in enumerate(fm.get("relations") or [], 1):
        if not isinstance(r, dict):
            errors.append(f"relations[{i}] 不是对象")
            continue
        for key in ("relation_type", "target", "target_type"):
            if empty(r.get(key)):
                errors.append(f"relations[{i}] 缺 {key}")
        rt = r.get("relation_type")
        if rt and rt not in PREDICATES:
            errors.append(
                f"relations[{i}].relation_type={rt!r} 未列入 01-domain/predicates.yml"
                f"（受控：{sorted(PREDICATES)}）"
            )
        elif rt:
            spec = PREDICATES[rt]
            if t and t not in (spec.get("domain") or []):
                errors.append(f"relations[{i}] domain 不符：{t} 不在 {rt} 的 {spec.get('domain')}")
            tt = r.get("target_type")
            if tt and tt not in (spec.get("range") or []):
                errors.append(f"relations[{i}] range 不符：{tt} 不在 {rt} 的 {spec.get('range')}")
        tgt = r.get("target")
        if tgt and not str(tgt).startswith("http"):
            if not (path.parent / str(tgt)).resolve().exists():
                hints.append(f"relations[{i}].target 当前找不到：{tgt}（跨卡批量建卡时可先忽略）")

    # 6 类型专有字段覆盖（只提示，不判错）
    spec = SCHEMA["types"].get(t or "", {})
    expected = [f["key"] for f in spec.get("fields", [])]
    body = _body or ""
    in_fm, in_body, nowhere = [], [], []
    for k in expected:
        if not empty(fm.get(k)):
            in_fm.append(k)
        elif k in body:
            in_body.append(k)
        else:
            nowhere.append(k)
    if expected:
        hints.append(
            f"{t} 专有字段 {len(expected)} 项：frontmatter {len(in_fm)} 项，正文出现 {len(in_body)} 项，两处皆无 {len(nowhere)} 项"
        )
        if nowhere:
            hints.append("两处皆无：" + ", ".join(nowhere))
    hints.append("未写不等于该写：原文规定有信息则写、未查清须说明，禁止编造值凑完整")

    return {"file": str(path), "type": t, "errors": errors, "hints": hints}


def main() -> int:
    ap = argparse.ArgumentParser(description="知识元卡片体检")
    ap.add_argument("cards", nargs="*")
    ap.add_argument("--all", action="store_true", help="体检全库单元卡（Windows 命令行长度超过 8k 时必用）")
    ap.add_argument("--source-root", action="append", default=[],
                    help="原语料根目录，用于解析 evidence_ref.source_file，可重复")
    ap.add_argument("--strict", action="store_true", help="来源文件找不到即判错，不给提示")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    roots = [Path(r) for r in args.source_root]
    targets = list(args.cards)
    if args.all:
        targets = sorted(Path(__file__).resolve().parent.parent.glob("03-knowledge/units/*/*.md"))
    if not targets:
        ap.error("至少要给一张卡，或用 --all")
    results = [check(Path(p), roots, args.strict) for p in targets]
    bad = [r for r in results if r["errors"]]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"\n=== {r['file']}  类型 {r.get('type') or '-'} ===")
            if r["errors"]:
                print(f"错误 {len(r['errors'])} 项：")
                for e in r["errors"]:
                    print("  ✗", e)
            else:
                print("错误 0 项")
            for h in r["hints"]:
                print("  ·", h)
        print(f"\n合计 {len(results)} 张，{len(bad)} 张有错误")

    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
