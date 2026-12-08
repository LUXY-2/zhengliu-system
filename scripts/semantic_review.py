#!/usr/bin/env python3
"""语义审阅覆盖（G.2）：每一条陈述都有审阅结论，正文改过旧判读立刻失效。

## 与 G.3 / G.4 的分工

G.3 查「引文是不是逐字原文」—— 防编造。
G.4 查「卡片字段合不合契约」—— 防写错格式。
G.2 查的是第三样：**这条陈述有没有人判过、判在哪一天、判的还是不是现在这条陈述**。

三者都会红，但红的原因不同：引文不对是事实错，字段不对是格式错，
审阅缺失或过期是「结论没有跟上内容」—— 最后这种最危险，因为文件看起来一切正常，
结论却是在上一版文字上做出的。

## 过期是怎么算出来的

指纹 = sha256(ku_id | claim_text | 排序后的 evidence_ids) 取前 12 位（evidence-schema §7）。
陈述文字改一个字、换挂一条证据、挪到另一张卡，指纹都会变；claim_id 不变。
所以「判读过期」不是靠人记得，是算出来的。

注意指纹**不覆盖证据表里的引文原文**。引文改错由 G.3 的逐字反查兜底，
两处合起来才算把「内容变了」这件事看全。

用法：
    python scripts/semantic_review.py            # 出报告 04-runtime/semantic-review.md/.json
    python scripts/semantic_review.py --check    # 只判，不写文件（门禁用）
    python scripts/semantic_review.py --json     # 打到标准输出

退出码：0 全部有结论且未过期 / 1 有过期或缺失 / 2 配置读不到
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
EV = KN / "evidence"
OUT = ROOT / "04-runtime"

SCHEMA = yaml.safe_load((ROOT / "01-domain" / "evidence-schema.yml").read_text(encoding="utf-8"))
FIELDS = yaml.safe_load((ROOT / "01-domain" / "field-schema.yml").read_text(encoding="utf-8"))
OUTCOMES = set(SCHEMA["claim_outcome"])
SCOPES = set(SCHEMA["claim_scope"]) - {"ceiling"}
REQUIRED = ("claim_id", "ku_id", "field", "claim_scope", "claim_text",
            "evidence_ids", "outcome", "reviewer", "reviewed_at", "fingerprint")


def fp(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:12]


def want_fp(c: dict) -> str:
    return fp(c["ku_id"], c["claim_text"], ",".join(sorted(c.get("evidence_ids") or [])))


def _status():
    spec = importlib.util.spec_from_file_location("status", ROOT / "scripts" / "status.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def collect() -> dict:
    claims: dict[str, dict] = {}
    per_file: dict[str, list[str]] = {}
    for p in sorted(EV.glob("*/*.claims.jsonl")):
        ids = []
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            c = json.loads(line)
            claims[c["claim_id"]] = {**c, "_file": str(p.relative_to(ROOT)).replace("\\", "/")}
            ids.append(c["claim_id"])
        per_file[p.stem] = ids

    evidences: dict[str, dict] = {}
    for p in sorted(EV.glob("*/*.md")):
        st = _status()
        for row in st.parse_evidence_table(p):
            evidences[row["evidence_id"]] = {**row, "_ku": p.stem}

    cards = {p.stem: p for p in sorted((KN / "units").glob("*/*.md"))}
    return {"claims": claims, "per_file": per_file, "evidences": evidences, "cards": cards}


def review(data: dict) -> dict:
    claims, evidences, cards = data["claims"], data["evidences"], data["cards"]
    problems: list[dict] = []
    warnings: list[dict] = []

    for cid, c in claims.items():
        miss = [k for k in REQUIRED if c.get(k) in (None, "", [])]
        if miss:
            problems.append({"claim": cid, "kind": "缺审阅字段", "detail": f"缺 {miss}"})
        if c.get("outcome") not in OUTCOMES:
            problems.append({"claim": cid, "kind": "结论非法", "detail": str(c.get("outcome"))})
        if c.get("claim_scope") not in SCOPES:
            problems.append({"claim": cid, "kind": "scope 非法", "detail": str(c.get("claim_scope"))})
        if c.get("fingerprint") and c.get("claim_text") and (
                c["fingerprint"] != want_fp(c)):
            problems.append({
                "claim": cid, "kind": "判读过期",
                "detail": f"指纹 {c['fingerprint']} ≠ 重算 {want_fp(c)}，正文或证据换过，须重审",
            })
        for eid in c.get("evidence_ids") or []:
            if eid not in evidences:
                problems.append({"claim": cid, "kind": "引用不存在的证据", "detail": eid})
        if c.get("ku_id") not in cards:
            problems.append({"claim": cid, "kind": "找不到对应卡片", "detail": str(c.get("ku_id"))})

    cited = {eid for c in claims.values() for eid in c.get("evidence_ids") or []}
    for eid, e in evidences.items():
        if eid not in cited:
            warnings.append({"evidence": eid, "kind": "证据未被任何陈述引用",
                             "detail": f"ku={e.get('ku_id')} field={e.get('field')}"})

    st = _status()
    bundles = st.load_bundles()
    rows = []
    for ku, path in sorted(cards.items()):
        state = st.card_state(path, claims, bundles)
        mine = [c for c in claims.values() if c.get("ku_id") == ku]
        rows.append({
            "ku": ku,
            "claims": len(mine),
            "supported": sum(1 for c in mine if c.get("outcome") == "supported"),
            "other": sum(1 for c in mine if c.get("outcome") != "supported"),
            "fields_with_value": len(state["field_states"]),
            "fields_backed": sum(1 for s in state["field_states"].values() if s != "unverified"),
            "stale": sum(1 for c in mine if c.get("fingerprint") and c["fingerprint"] != want_fp(c)),
            "reviewed_at": sorted({str(c.get("reviewed_at")) for c in mine if c.get("reviewed_at")}),
            "status": state["derived"],
        })

    return {
        "generated": date.today().isoformat(),
        "totals": {
            "cards": len(cards),
            "claims": len(claims),
            "evidences": len(evidences),
            "reviewed": sum(1 for c in claims.values() if c.get("reviewer") and c.get("reviewed_at")),
            "stale": sum(1 for c in claims.values()
                         if c.get("fingerprint") and c.get("claim_text") and c["fingerprint"] != want_fp(c)),
            "unsupported": sum(1 for c in claims.values() if c.get("outcome") != "supported"),
            "problems": len(problems),
            "warnings": len(warnings),
        },
        "problems": problems,
        "warnings": warnings,
        "cards": rows,
    }


def render(r: dict) -> str:
    t = r["totals"]
    L = ["# 语义审阅覆盖（G.2）\n"]
    L.append(f"- 生成日期：{r['generated']}")
    L.append("- 脚本：`scripts/semantic_review.py`")
    L.append("- 指纹口径：`sha256(ku_id | claim_text | 排序后的 evidence_ids)` 前 12 位\n")
    L.append("| 指标 | 值 |")
    L.append("|---|---:|")
    L.append(f"| 卡片 | {t['cards']} |")
    L.append(f"| 陈述 | {t['claims']} |")
    L.append(f"| 已审阅（有 reviewer + reviewed_at） | {t['reviewed']} |")
    L.append(f"| 判读过期（指纹不符） | {t['stale']} |")
    L.append(f"| 结论非 supported | {t['unsupported']} |")
    L.append(f"| 硬问题 | {t['problems']} |")
    L.append(f"| 提示（证据未被引用等） | {t['warnings']} |")
    L.append("")

    if r["problems"]:
        L.append("## 硬问题\n")
        L.append("| 陈述 | 类型 | 说明 |")
        L.append("|---|---|---|")
        for p in r["problems"]:
            L.append(f"| {p['claim']} | {p['kind']} | {p['detail']} |")
        L.append("")
    else:
        L.append("## 硬问题\n\n无。每条陈述都有审阅结论，且结论仍然对应当前这条陈述。\n")

    if r["warnings"]:
        L.append("## 提示\n")
        L.append("这些不判红：证据行没被任何陈述引用，多半是行级判读留着备查，不必强行挂陈述。\n")
        L.append("| 证据 | 说明 |")
        L.append("|---|---|")
        for w in r["warnings"][:20]:
            L.append(f"| {w['evidence']} | {w['detail']} |")
        if len(r["warnings"]) > 20:
            L.append(f"| …… | 余 {len(r['warnings']) - 20} 条见同名 json |")
        L.append("")

    L.append("## 逐卡覆盖\n")
    L.append("「已判字段 / 有据字段」两列不等，说明某些字段判了但没证住（unverified）—— "
             "那是 L4 的问题，在此列出只为一眼看出哪张卡薄。\n")
    L.append("| 卡 | 陈述 | supported | 已判字段 | 有据字段 | 过期 | 审阅日期 | 状态 |")
    L.append("|---|---:|---:|---:|---:|---:|---|---|")
    for c in r["cards"]:
        L.append(f"| {c['ku']} | {c['claims']} | {c['supported']} | {c['fields_with_value']} | "
                 f"{c['fields_backed']} | {c['stale']} | {','.join(c['reviewed_at']) or '—'} | {c['status']} |")
    L.append("")
    return "\n".join(L)


def check() -> tuple[bool, str]:
    r = review(collect())
    t = r["totals"]
    if t["problems"]:
        first = r["problems"][0]
        return (False, f"{t['problems']} 条陈述有问题，首条 {first['claim']}：{first['kind']}（{first['detail']}）")
    return (True, f"{t['claims']} 条陈述全部有审阅结论且未过期"
                  f"（卡片 {t['cards']} 张，非 supported {t['unsupported']} 条，未引用证据 {t['warnings']} 条）")


def main() -> int:
    ap = argparse.ArgumentParser(description="语义审阅覆盖")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    r = review(collect())
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0 if not r["totals"]["problems"] else 1
    if args.check:
        ok, msg = check()
        print(("✓ " if ok else "✗ ") + msg)
        return 0 if ok else 1

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "semantic-review.json").write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "semantic-review.md").write_text(render(r), encoding="utf-8")
    t = r["totals"]
    print(f"已写出 04-runtime/semantic-review.md / .json")
    print(f"陈述 {t['claims']} 条：已审阅 {t['reviewed']}，过期 {t['stale']}，"
          f"非 supported {t['unsupported']}，硬问题 {t['problems']}")
    return 0 if not t["problems"] else 1


if __name__ == "__main__":
    sys.exit(main())
