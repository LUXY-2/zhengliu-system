#!/usr/bin/env python3
"""类型判定器 v0.3

职责边界（硬约束）：
- 本脚本执行 01-domain/decision-tree.yml 的节点顺序，不判断语义。
- 特征值由 Agent 依据来源陈述填写；脚本不猜、不补、不推断。
- 脚本只做三件事：走树、校验自洽、报告缺口。

用法：
    # 单例
    python scripts/classify.py --name "木口木刻" \
        --feature repeatable_operation=true --feature text_form=false

    # 批量（JSONL，每行一个对象）
    python scripts/classify.py --batch tests/fixtures/cases.jsonl

    # 只校验配置文件
    python scripts/classify.py --check-config

退出码：0 正常 / 1 输入或配置错误 / 2 全树未命中 / 3 命中缺口（gap，不得建卡）
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = ROOT / "01-domain"
PLACEHOLDER = "〔"


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def is_controlled(values: list[str]) -> bool:
    """受控列表才可校验；含〔待定〕占位的列表一律视为未受控。"""
    return bool(values) and not any(str(v).startswith(PLACEHOLDER) for v in values)


class Config:
    def __init__(self) -> None:
        self.registry = load_yaml(DOMAIN / "type-registry.yml")
        self.tree = load_yaml(DOMAIN / "decision-tree.yml")
        self.admission = load_yaml(DOMAIN / "admission.yml")
        self.types = {t["code"]: t for t in self.registry.get("types", [])}
        self.nodes = {n["id"]: n for n in self.tree.get("nodes", [])}
        self.roles_ok = {r["code"] for r in self.admission["roles"]["admissible"]}
        self.roles_no = {r["code"] for r in self.admission["roles"]["forbidden"]}
        self.feature_keys = set(self.tree.get("features", {}))
        self.gapreg = load_yaml(DOMAIN / "gap-register.yml")
        self.gaps = {g["code"]: g for g in self.gapreg.get("gaps", [])}
        self.schema = load_yaml(DOMAIN / "field-schema.yml")
        self.type_fields = self.schema.get("types", {})
        self.required_fields = [f["key"] for f in self.schema.get("public_required", [])]

    # ---------- 配置自检 ----------
    def check(self) -> list[str]:
        problems: list[str] = []
        entry = self.tree.get("meta", {}).get("entry")
        if entry not in self.nodes:
            problems.append(f"判定树 entry={entry!r} 不存在")

        for nid, node in self.nodes.items():
            for key in ("if_true", "if_false"):
                target = node.get(key)
                if isinstance(target, str) and target not in self.nodes:
                    problems.append(f"节点 {nid}.{key} 指向不存在的节点 {target!r}")
                elif isinstance(target, dict) and target.get("type"):
                    if target["type"] not in self.types:
                        problems.append(f"节点 {nid}.{key} 指向未注册类型 {target['type']!r}")
                elif isinstance(target, dict) and target.get("gap"):
                    if target["gap"] not in self.gaps:
                        problems.append(f"节点 {nid}.{key} 指向未登记缺口 {target['gap']!r}")
                    if target.get("type"):
                        problems.append(f"节点 {nid}.{key} 同时给出 gap 与 type，只能二选一")

        seen_dirs: dict[str, str] = {}
        for code, t in self.types.items():
            for key in ("zh", "question", "test", "dir", "status", "provenance"):
                if not t.get(key):
                    problems.append(f"类型 {code} 缺字段 {key}")
            if t.get("status") not in ("core", "candidate"):
                problems.append(f"类型 {code} status={t.get('status')!r} 非法")
            d = t.get("dir")
            if d:
                if d in seen_dirs:
                    problems.append(f"目录重复：{code} 与 {seen_dirs[d]} 都指向 {d}")
                seen_dirs[d] = code
            if code not in self.type_fields:
                problems.append(f"类型 {code} 在 field-schema.yml 中无字段定义")

        # 特征名拼错会被闭世界静默当成 false，导致错判；必须在校验期拦住。
        for nid, node in self.nodes.items():
            feat = node.get("feature")
            if feat and feat not in self.feature_keys:
                problems.append(f"节点 {nid} 的 feature={feat!r} 不在特征词典中")
            for req in node.get("require_all", []) + node.get("require_none", []):
                if req not in self.feature_keys:
                    problems.append(f"节点 {nid} 引用了未定义特征 {req!r}")

        for cand in self.registry.get("candidates", []):
            if cand.get("code") in self.types:
                problems.append(f"候选类型 {cand.get('code')} 与正式类型同名")

        unreachable = set(self.nodes) - self._reachable()
        if unreachable:
            problems.append(f"不可达节点：{sorted(unreachable)}")
        return problems

    def _reachable(self) -> set[str]:
        entry = self.tree.get("meta", {}).get("entry")
        seen: set[str] = set()
        stack = [entry] if entry in self.nodes else []
        while stack:
            nid = stack.pop()
            if nid in seen:
                continue
            seen.add(nid)
            node = self.nodes[nid]
            for key in ("if_true", "if_false"):
                target = node.get(key)
                if isinstance(target, str):
                    stack.append(target)
        return seen

    # ---------- 走树 ----------
    def walk(self, features: dict[str, bool]) -> dict[str, Any]:
        trail: list[dict[str, Any]] = []
        nid = self.tree["meta"]["entry"]
        while True:
            node = self.nodes[nid]
            feat = node["feature"]
            value = features.get(feat)
            extra_ok = all(features.get(f) is True for f in node.get("require_all", []))
            none_ok = all(features.get(f) is not True for f in node.get("require_none", []))
            hit = value is True and extra_ok and none_ok

            trail.append(
                {
                    "step": node.get("step"),
                    "node": nid,
                    "ask": node.get("ask"),
                    "feature": feat,
                    "value": value,
                    "requires": node.get("require_all", []),
                    "requires_none": node.get("require_none", []),
                    "hit": hit if value is not None else None,
                }
            )

            target = node.get("if_true") if hit else node.get("if_false")
            if isinstance(target, dict):
                return {"trail": trail, "result": target}
            if isinstance(target, str):
                nid = target
                continue
            return {"trail": trail, "result": None}


def verdict_errors(cfg: Config, case: dict[str, Any], type_code: str | None) -> list[str]:
    errs: list[str] = []
    role = case.get("role")
    if role:
        if role in cfg.roles_no:
            # 禁止角色 + reject 是正确组合，不报错；只有给了非 reject 才拦
            if case.get("verdict") != "reject":
                errs.append(f"角色 {role} 属禁止建卡角色，结论只能是 reject")
        elif role not in cfg.roles_ok:
            errs.append(f"角色 {role} 不在受控角色表中")

    sub = case.get("sub_type")
    if sub and type_code and type_code in cfg.types:
        allowed = cfg.types[type_code].get("sub_types") or []
        if is_controlled(allowed) and sub not in allowed:
            errs.append(f"子类 {sub} 不在 {type_code} 的受控子类表中：{allowed}")

    verdict = case.get("verdict")
    if verdict and verdict not in cfg.admission["verdicts"]:
        errs.append(f"结论 {verdict} 非法")
    if verdict == "admit" and role in cfg.roles_no:
        errs.append("禁止角色不得给出 admit")
    if type_code is None and verdict == "admit":
        errs.append("无法定类却给出 admit")
    return errs


def gap_errors(cfg: Config, case: dict[str, Any], gap_code: str | None) -> list[str]:
    """缺口对象的额外约束：不得建卡，不得填子类。"""
    errs: list[str] = []
    if not gap_code:
        return errs
    if case.get("verdict") == "admit":
        errs.append(f"缺口 {gap_code} 的对象不得给出 admit —— 8 类装不下，建卡即错")
    if case.get("sub_type"):
        errs.append(f"缺口 {gap_code} 无受控子类，不得填 sub_type")
    return errs


def classify_one(cfg: Config, case: dict[str, Any]) -> dict[str, Any]:
    features = {k: bool(v) for k, v in (case.get("features") or {}).items()}
    unknown = sorted(k for k in features if k not in cfg.feature_keys)
    out = cfg.walk(features)
    result = out["result"] or {}
    type_code = result.get("type")
    gap_code = result.get("gap")

    missing = [
        t["feature"]
        for t in out["trail"]
        if t["value"] is None and t["hit"] is None
    ]

    payload: dict[str, Any] = {
        "name": case.get("name"),
        "type": type_code,
        "gap": gap_code,
        "gap_zh": cfg.gaps.get(gap_code, {}).get("zh") if gap_code else None,
        "type_zh": cfg.types.get(type_code, {}).get("zh") if type_code else None,
        "dir": cfg.types.get(type_code, {}).get("dir") if type_code else None,
        "reason": result.get("reason"),
        "path": [
            f"{t['step']} {t['ask']} = {t['value']}"
            + ("" if t["value"] is None else ("→命中" if t["hit"] else "→不命中"))
            for t in out["trail"]
        ],
        "undecided_features": missing,
        "type_fields_expected": [
            f["key"] for f in cfg.type_fields.get(type_code or "", {}).get("fields", [])
        ],
        "errors": verdict_errors(cfg, case, type_code) + gap_errors(cfg, case, gap_code),
        "expected": case.get("expected_type"),
        "expected_gap": case.get("expected_gap"),
    }
    if unknown:
        payload["errors"].append(
            f"未知特征名 {unknown}：不在特征词典中，闭世界会静默当作 false"
        )
    if case.get("expected_gap"):
        payload["match"] = payload["expected_gap"] == gap_code
    elif "expected_type" in case:
        payload["match"] = payload["expected"] == type_code
    return payload


def main() -> int:
    ap = argparse.ArgumentParser(description="知识元类型判定器")
    ap.add_argument("--name", help="对象名称")
    ap.add_argument("--feature", action="append", default=[], metavar="KEY=BOOL",
                    help="特征，可重复，如 repeatable_operation=true")
    ap.add_argument("--sub-type", dest="sub_type")
    ap.add_argument("--role")
    ap.add_argument("--verdict")
    ap.add_argument("--expected-type", dest="expected_type")
    ap.add_argument("--batch", help="JSONL 批量文件")
    ap.add_argument("--check-config", action="store_true")
    ap.add_argument("--fields", metavar="TYPE", help="打印某类型的字段契约，如 --fields work")
    ap.add_argument("--json", action="store_true", help="只输出 JSON")
    args = ap.parse_args()

    cfg = Config()

    if args.fields:
        code = args.fields
        if code not in cfg.type_fields:
            print(f"未注册类型：{code}。可选：{', '.join(cfg.type_fields)}")
            return 1
        spec = cfg.type_fields[code]
        print(f"类型：{code}（{cfg.types.get(code, {}).get('zh', '-')}）  出处 {spec.get('section')}")
        print(f"核心：{spec.get('core')}")
        print(f"公共必填（{len(cfg.required_fields)}）：{', '.join(cfg.required_fields)}")
        print(f"专有字段（{len(spec.get('fields', []))}，均为条件字段）：")
        for f in spec.get("fields", []):
            print(f"  {f['key']:<28}{f.get('zh', '')}")
        return 0

    if args.check_config:
        problems = cfg.check()
        if args.json:
            print(json.dumps({"ok": not problems, "problems": problems}, ensure_ascii=False, indent=2))
        else:
            print("配置自检：" + ("通过" if not problems else f"{len(problems)} 项问题"))
            for p in problems:
                print("  -", p)
        return 0 if not problems else 1

    if args.check_config is False and cfg.check():
        for p in cfg.check():
            print("[配置警告]", p, file=sys.stderr)

    if args.batch:
        rows = [json.loads(line) for line in Path(args.batch).read_text(encoding="utf-8").splitlines() if line.strip()]
        results = [classify_one(cfg, r) for r in rows]
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        else:
            print(f"{'对象':<28}{'判定类型':<14}{'期望':<14}{'一致'}")
            for r in results:
                verdict = r["type"] or (f"GAP:{r['gap']}" if r.get("gap") else "未命中")
                exp = r["expected"] or (f"GAP:{r['expected_gap']}" if r.get("expected_gap") else "-")
                print(f"{(r['name'] or '')[:26]:<28}{verdict:<14}{exp:<14}"
                      f"{'✓' if r.get('match') else ('✗' if r.get('match') is False else '-')}")
                for e in r["errors"]:
                    print("   !", e)
                if r["undecided_features"]:
                    print("   ? 待填特征：", ", ".join(r["undecided_features"]))
        bad = [r for r in results if r.get("match") is False or r["errors"]]
        return 0 if not bad else 1

    if not args.feature:
        ap.error("需要 --feature，或用 --batch / --check-config")

    features: dict[str, bool] = {}
    for item in args.feature:
        if "=" not in item:
            ap.error(f"特征格式应为 KEY=true/false：{item}")
        k, v = item.split("=", 1)
        if v.lower() not in ("true", "false"):
            ap.error(f"特征值只能是 true/false：{item}")
        k = k.strip()
        if k not in cfg.feature_keys:
            ap.error(f"未知特征名 {k!r}；可用：{', '.join(sorted(cfg.feature_keys))}")
        features[k] = v.lower() == "true"

    case = {
        "name": args.name,
        "features": features,
        "sub_type": args.sub_type,
        "role": args.role,
        "verdict": args.verdict,
    }
    if args.expected_type is not None:
        case["expected_type"] = args.expected_type
    res = classify_one(cfg, case)

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"对象：{res['name'] or '(未命名)'}")
        if res.get("gap"):
            g = cfg.gaps[res["gap"]]
            print(f"缺口：{g.get('zh')}（{res['gap']}）  — 不得建卡")
            print(f"依据：{g.get('recommendation', '')}")
        else:
            print(f"类型：{res['type_zh'] or '未命中'}（{res['type'] or '-'}）")
        if res["dir"]:
            print(f"目录：{res['dir']}")
        if res["reason"]:
            print(f"说明：{res['reason']}")
        print("路径：")
        for step in res["path"]:
            print("  ", step)
        if res["undecided_features"]:
            print("待填特征：" + ", ".join(res["undecided_features"]))
        if res["type_fields_expected"]:
            print(f"建卡应覆盖字段（{len(res['type_fields_expected'])} 项，条件字段）：")
            print("  " + ", ".join(res["type_fields_expected"]))
        for e in res["errors"]:
            print("[不自洽]", e)
        if res.get("match") is False:
            want = res.get("expected") or f"GAP:{res.get('expected_gap')}"
            print(f"[与期望不符] 期望 {want}，实得 {res['type'] or res.get('gap')}")

    if res["errors"] or res.get("match") is False:
        return 1
    if res.get("gap"):
        return 3
    return 0 if res["type"] else 2


if __name__ == "__main__":
    sys.exit(main())
