#!/usr/bin/env python3
"""类型边界审查器 v0.1

审查对象是「类型体系本身」，不是知识元。与 classify.py 的分工：
    classify.py 判「这个对象是哪一类」；
    本脚本判「这个类型的边界是否站得住」。

六项指标（定义见 01-domain/boundary-audit.yml）：
    M1 判据域体积   枚举全部 2^13 特征组合，统计每个叶子的占比
    M2 上游判定数   到达该类型前必须判 false 的节点数
    M3 翻转邻接     翻转单个特征会导致改判的边面积，按触发特征归集
    M4 现实承担份额 真实语料判定结果中的占比
    M5 字段区分度   两类型专有字段的 Jaccard
    M6 缺口字段可用率 缺口所需概念在现有 8 类字段中的可承载比例

关键约束：本脚本只算数与报缺，不改任何类型。改类型属工作流 S10，人工裁决。

用法：
    python scripts/boundary_audit.py              # 人读报告
    python scripts/boundary_audit.py --json       # 机器读
    python scripts/boundary_audit.py --check      # 只报硬问题，有问题退出 1
    python scripts/boundary_audit.py --report 04-runtime/boundary-audit.md
"""

from __future__ import annotations

import argparse
import itertools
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
INTAKE = ROOT / "03-knowledge" / "intake"

sys.path.insert(0, str(ROOT / "scripts"))
from classify import Config  # noqa: E402


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def leaf_of(result: dict[str, Any] | None) -> str:
    """把走树结果压成叶子标识。三种出口：type / gap / null。"""
    if not result:
        return "null"
    if result.get("gap"):
        return f"gap:{result['gap']}"
    if result.get("type"):
        return f"type:{result['type']}"
    return "null"


def enumerate_space(cfg: Config) -> dict[str, Any]:
    """M1：全枚举判据空间。返回每个叶子的组合数、代表路径、上游判定数。"""
    keys = sorted(cfg.feature_keys)
    n = len(keys)
    total = 1 << n
    counts: dict[str, int] = {}
    sample_trail: dict[str, list[str]] = {}
    sample_nodes: dict[str, list[str]] = {}
    depth: dict[str, int] = {}

    for mask in range(total):
        feats = {k: bool(mask >> i & 1) for i, k in enumerate(keys)}
        out = cfg.walk(feats)
        leaf = leaf_of(out["result"])
        counts[leaf] = counts.get(leaf, 0) + 1
        if leaf not in sample_trail:
            sample_trail[leaf] = [
                f"{t['step']}:{t['feature']}={'T' if t['value'] else 'F'}"
                for t in out["trail"]
            ]
            sample_nodes[leaf] = [t["node"] for t in out["trail"]]
            depth[leaf] = len(out["trail"])

    return {
        "feature_count": n,
        "total": total,
        "keys": keys,
        "counts": counts,
        "depth": depth,
        "sample_trail": sample_trail,
        "sample_nodes": sample_nodes,
    }


def flip_adjacency(cfg: Config, keys: list[str]) -> dict[str, Any]:
    """M3：复用 M1 的全表，翻转一位后查表。不做二次走树。"""
    n = len(keys)
    total = 1 << n
    leaves = [""] * total
    for mask in range(total):
        feats = {k: bool(mask >> i & 1) for i, k in enumerate(keys)}
        leaves[mask] = leaf_of(cfg.walk(feats)["result"])

    edges: dict[tuple[str, str], int] = {}
    by_feature: dict[tuple[str, str], dict[str, int]] = {}
    for mask in range(total):
        a = leaves[mask]
        for i, k in enumerate(keys):
            b = leaves[mask ^ (1 << i)]
            if b == a:
                continue
            edges[(a, b)] = edges.get((a, b), 0) + 1
            by_feature.setdefault((a, b), {})
            by_feature[(a, b)][k] = by_feature[(a, b)].get(k, 0) + 1

    # 每个叶子的出边总量与最强触发特征（单点依赖检测）
    out_tot: dict[str, int] = {}
    top_feat: dict[str, tuple[str, int, str]] = {}
    for (a, b), cnt in edges.items():
        out_tot[a] = out_tot.get(a, 0) + cnt
        for f, c in by_feature[(a, b)].items():
            cur = top_feat.get(a)
            if cur is None or c > cur[1]:
                top_feat[a] = (f, c, b)

    return {
        "leaves": leaves,
        "edges": {f"{a}->{b}": c for (a, b), c in sorted(edges.items(), key=lambda x: -x[1])},
        "by_feature": {f"{a}->{b}": v for (a, b), v in by_feature.items()},
        "out_total": out_tot,
        "top_feature": {k: {"feature": v[0], "count": v[1], "to": v[2]} for k, v in top_feat.items()},
    }


def self_contribution(cfg: Config, space: dict[str, Any], flip: dict[str, Any]) -> list[dict[str, Any]]:
    """M7：该类型的翻转边里，有多少由它自己的判据特征触发。

    自身贡献率低 = 它的身份主要是「前面都不是」排除出来的，而非正面定义。
    这是边界质量的直接度量：排除式类型的边界会随上游改判而漂移。
    """
    terminal: dict[str, str] = {}
    for n in cfg.tree.get("nodes", []):
        for key in ("if_true", "if_false"):
            t = n.get(key)
            if isinstance(t, dict) and (t.get("type") or t.get("gap")):
                leaf = f"gap:{t['gap']}" if t.get("gap") else f"type:{t['type']}"
                terminal[leaf] = n["feature"]

    rows = []
    for leaf, feat in terminal.items():
        total = flip["out_total"].get(leaf, 0)
        if not total:
            rows.append({"leaf": leaf, "self_feature": feat, "self_edges": 0,
                         "total_edges": 0, "self_rate": 0.0, "by_feature": {}})
            continue
        per: dict[str, int] = {}
        for k, feats in flip["by_feature"].items():
            a, _b = k.split("->")
            if a != leaf:
                continue
            for f, c in feats.items():
                per[f] = per.get(f, 0) + c
        self_edges = per.get(feat, 0)
        rows.append(
            {
                "leaf": leaf,
                "self_feature": feat,
                "self_edges": self_edges,
                "total_edges": total,
                "self_rate": round(self_edges / total, 3),
                "by_feature": dict(sorted(per.items(), key=lambda x: -x[1])),
            }
        )
    rows.sort(key=lambda r: r["self_rate"])
    return rows


def weak_evidence_rate() -> dict[str, Any]:
    """M11：某类型的 admit 中，由「语境提及 + 单条证据」支撑的比例。

    语境句通常是「在 X 地发现」「来自 X 国」「藏于 X 馆」，X 即 place / institution。
    若某类型的 admit 主要靠这类句子，说明它是语境角色的默认归宿，而非章节真正讨论的对象。
    """
    path = INTAKE / "ch01.verdicts.yml"
    if not path.exists():
        return {"rows": [], "total_admit": 0}
    entries = load_yaml(path).get("entries", [])
    agg: dict[str, dict[str, int]] = {}
    for e in entries:
        if e.get("verdict") != "admit":
            continue
        leaf = str(e.get("expect") or "null")
        r = agg.setdefault(leaf, {"admit": 0, "weak": 0})
        r["admit"] += 1
        if e.get("role") == "context" and len(e.get("evidence") or []) <= 1:
            r["weak"] += 1
    rows = [
        {
            "leaf": k,
            "admit": v["admit"],
            "weak": v["weak"],
            "rate": round(v["weak"] / v["admit"], 3) if v["admit"] else 0.0,
        }
        for k, v in agg.items()
    ]
    rows.sort(key=lambda r: -r["rate"])
    return {"rows": rows, "total_admit": sum(r["admit"] for r in rows)}


def space_reality_mismatch(space: dict[str, Any], real: dict[str, Any]) -> dict[str, Any]:
    """M10：判据空间占比与现实占比的差值。

    正 = 该类型在判据空间里占得比现实多（前置闸门的典型特征）；
    负 = 现实承担超过判据空间（链尾类型的典型特征）。差值越大，说明判据顺序与现实分布越不匹配。
    """
    rows = []
    for leaf, cnt in space["counts"].items():
        s_share = cnt / space["total"]
        r_cnt = real["counts"].get(leaf, 0)
        r_share = r_cnt / real["total"] if real["total"] else 0.0
        rows.append(
            {
                "leaf": leaf,
                "space_share": round(s_share, 4),
                "real_share": round(r_share, 4),
                "gap_pp": round((r_share - s_share) * 100, 1),
                "real_count": r_cnt,
            }
        )
    rows.sort(key=lambda r: r["gap_pp"])
    return {"rows": rows}


def metric_validity(contrib: list[dict[str, Any]], space: dict[str, Any]) -> dict[str, Any]:
    """M8：指标效度自检。

    链式判定下，深度 d 的叶子其自身判据只占约 1/d 的边界。若实测 self_rate 与之高度吻合，
    说明 M7 不含独立信息，只是位置效应；只有显著偏离基线的类型才值得单独审查。
    """
    rows = []
    for r in contrib:
        d = space["depth"].get(r["leaf"], 0)
        base = 1.0 / d if d else 0.0
        rows.append(
            {
                "leaf": r["leaf"],
                "depth": d,
                "observed": r["self_rate"],
                "baseline_1_over_d": round(base, 3),
                "deviation_pp": round((r["self_rate"] - base) * 100, 1),
            }
        )
    devs = [abs(r["deviation_pp"]) for r in rows]
    return {
        "rows": rows,
        "max_abs_deviation_pp": max(devs) if devs else 0.0,
        "mean_abs_deviation_pp": round(sum(devs) / len(devs), 1) if devs else 0.0,
        "explained_by_position": (max(devs) if devs else 0.0) <= 5.0,
    }


def feature_activation(all_features: list[str] | None = None) -> dict[str, Any]:
    """M9：特征的现实激活率。判定为 true 的比例。

    恒为 false 的特征意味着它的分支在真实语料中永不触发；恒为 true 的特征意味着它没有区分力。
    """
    path = INTAKE / "ch01.verdicts.yml"
    if not path.exists():
        return {"total": 0, "rows": []}
    v = load_yaml(path)
    entries = v.get("entries", [])
    # 分母固定为全部对象：判定时未填的特征按闭世界当作 false（与 classify.py 的语义一致）。
    # 只按「已填」当分母会得到恒 100% 的假象。
    total = len(entries)
    true_cnt: dict[str, int] = {}
    filled_cnt: dict[str, int] = {}
    for e in entries:
        feats = e.get("features") or {}
        for k, val in feats.items():
            filled_cnt[k] = filled_cnt.get(k, 0) + 1
            if val:
                true_cnt[k] = true_cnt.get(k, 0) + 1
    # 必须覆盖判定树的全部特征，否则「从未被填过」的死特征不会出现在结果里。
    universe = set(all_features or []) | set(true_cnt) | set(filled_cnt)
    rows = []
    for k in sorted(universe):
        t = true_cnt.get(k, 0)
        rows.append(
            {
                "feature": k,
                "true_count": t,
                "filled": filled_cnt.get(k, 0),
                "total": total,
                "rate": round(t / total, 3) if total else 0.0,
            }
        )
    rows.sort(key=lambda r: r["rate"])
    spread = round(max((r["rate"] for r in rows), default=0.0), 3)
    return {"total": total, "rows": rows, "max_rate": spread}


def real_share() -> dict[str, Any]:
    """M4：真实语料的判定分布。只读 verdicts，不重算。"""
    path = INTAKE / "ch01.verdicts.yml"
    if not path.exists():
        return {"total": 0, "counts": {}, "source": None}
    v = load_yaml(path)
    entries = v.get("entries", [])
    counts: dict[str, int] = {}
    admits: dict[str, int] = {}
    for e in entries:
        exp = str(e.get("expect") or "")
        leaf = exp if exp else "null"
        counts[leaf] = counts.get(leaf, 0) + 1
        if e.get("verdict") == "admit":
            admits[leaf] = admits.get(leaf, 0) + 1
    # 两个口径必须分开：expect = 人工判定的类型归属；admit = 实际获得建卡资格。
    # 混用会把「判了类型但没建卡」的对象算成该类型的现实承担，制造假发现。
    return {
        "total": len(entries),
        "counts": counts,
        "admit_counts": admits,
        "admit_total": sum(admits.values()),
        "source": "第1章",
    }


def field_overlap(cfg: Config) -> list[dict[str, Any]]:
    """M5：两两专有字段 Jaccard。"""
    keys = {
        t: {f["key"] for f in cfg.type_fields.get(t, {}).get("fields", [])}
        for t in cfg.types
    }
    rows = []
    for a, b in itertools.combinations(keys, 2):
        union = keys[a] | keys[b]
        inter = keys[a] & keys[b]
        rows.append(
            {
                "pair": [a, b],
                "jaccard": round(len(inter) / len(union), 3) if union else 0.0,
                "intersection": sorted(inter),
            }
        )
    rows.sort(key=lambda r: -r["jaccard"])
    return rows


def gap_field_availability(cfg: Config, audit: dict[str, Any]) -> list[dict[str, Any]]:
    """M6：缺口所需概念里，有多少能在现有字段中找到承载位置。"""
    rows = []
    for code, spec in (audit.get("gap_field_need") or {}).items():
        needs = spec.get("needs", [])
        have = [n for n in needs if n.get("existing") not in (None, "none", "")]
        miss = [n for n in needs if n.get("existing") in (None, "none", "")]
        rows.append(
            {
                "gap": code,
                "zh": spec.get("zh"),
                "need_count": len(needs),
                "available": len(have),
                "rate": round(len(have) / len(needs), 3) if needs else 0.0,
                "missing_concepts": [n["concept"] for n in miss],
                "available_via": [
                    f"{n['concept']}→{n['existing']}" for n in have
                ],
            }
        )
    return rows


def structural_shape(space: dict[str, Any]) -> dict[str, Any]:
    """结构形态：所有叶子的判定路径是否构成单条前缀链。

    前缀链 = 取最长路径，其余每条路径都是它的前缀。这意味着类型之间只有先后，没有并列。
    """
    paths = space["sample_nodes"]
    longest = max(paths.values(), key=len)
    prefix_of_all = all(longest[: len(p)] == p for p in paths.values())
    not_prefix = {k: v for k, v in paths.items() if longest[: len(v)] != v}
    return {
        "path_lengths": {k: len(v) for k, v in paths.items()},
        "longest": len(longest),
        "is_prefix_chain": prefix_of_all,
        "counter_examples": sorted(not_prefix),
    }


def question_vs_ask(cfg: Config) -> list[dict[str, Any]]:
    """定义与判据的对照：type-registry 的 question/test 与判定树 ask 是否指向同一件事。"""
    node_of: dict[str, dict[str, Any]] = {}
    for n in cfg.tree.get("nodes", []):
        t = (n.get("if_true") or {})
        if isinstance(t, dict) and t.get("type"):
            node_of[t["type"]] = n
        if isinstance(t, dict) and t.get("gap"):
            node_of[f"gap:{t['gap']}"] = n
    rows = []
    for code, spec in cfg.types.items():
        n = node_of.get(code)
        rows.append(
            {
                "type": code,
                "registry_question": spec.get("question"),
                "registry_test": spec.get("test"),
                "tree_ask": n.get("ask") if n else None,
                "tree_step": n.get("step") if n else None,
                "has_leaf": n is not None,
            }
        )
    for code in cfg.gaps:
        n = node_of.get(f"gap:{code}")
        rows.append(
            {
                "type": f"gap:{code}",
                "registry_question": cfg.gaps[code].get("zh"),
                "registry_test": None,
                "tree_ask": n.get("ask") if n else None,
                "tree_step": n.get("step") if n else None,
                "has_leaf": n is not None,
            }
        )
    return rows


def audit() -> dict[str, Any]:
    cfg = Config()
    audit_cfg = load_yaml(DOMAIN / "boundary-audit.yml")
    space = enumerate_space(cfg)
    flip = flip_adjacency(cfg, space["keys"])
    real = real_share()
    fields = field_overlap(cfg)
    gaps = gap_field_availability(cfg, audit_cfg)
    shape = structural_shape(space)
    contrib = self_contribution(cfg, space, flip)
    validity = metric_validity(contrib, space)
    activation = feature_activation(sorted(cfg.feature_keys))
    mismatch = space_reality_mismatch(space, real)
    weak = weak_evidence_rate()
    qa = question_vs_ask(cfg)

    th = audit_cfg.get("thresholds", {})
    findings: list[dict[str, str]] = []

    # 硬问题：死类型 / 叶子缺失
    for code in cfg.types:
        leaf = f"type:{code}"
        if space["counts"].get(leaf, 0) <= th.get("dead_type_volume", 0):
            findings.append(
                {
                    "level": "error",
                    "code": "B0",
                    "msg": f"死类型：{code} 在全部 8192 组合中域体积为 0，判定树上不可能到达",
                }
            )
    for row in qa:
        if not row["has_leaf"]:
            findings.append(
                {
                    "level": "error",
                    "code": "B0",
                    "msg": f"{row['type']} 在判定树上无叶子节点，定义与判据脱节",
                }
            )

    # 疑似冗余：判据空间不小但现实 0 例
    for leaf, cnt in space["counts"].items():
        if not leaf.startswith("type:"):
            continue
        share = real["counts"].get(leaf, 0) / real["total"] if real["total"] else None
        if share is not None and share <= th.get("redundant_share", 0.0):
            findings.append(
                {
                    "level": "warn",
                    "code": "B1",
                    "msg": f"疑似冗余：{leaf} 判据空间占 {cnt / space['total']:.1%}，第1章 0 例。"
                    "不等于应删，可能是本章无该类对象，也可能是判据挡住了。需第二章复核。",
                }
            )

    # 边界自身贡献率 → 排除式边界（汇总为一条，逐条刷屏会稀释结论）
    excl = [r for r in contrib if r["total_edges"] and r["self_rate"] < th.get("exclusion_style_rate", 0.2)]
    if excl:
        parts = []
        for row in sorted(excl, key=lambda r: -real["counts"].get(r["leaf"], 0)):
            share = real["counts"].get(row["leaf"], 0) / real["total"] if real["total"] else 0.0
            parts.append(f"{row['leaf']}(自身 {row['self_rate']:.0%} / 现实 {share:.0%})")
        worst = max(
            excl,
            key=lambda r: (real["counts"].get(r["leaf"], 0) / real["total"] if real["total"] else 0)
            - r["self_rate"],
        )
        findings.append(
            {
                "level": "warn",
                "code": "B2",
                "msg": f"排除式边界（自身判据贡献 < {th.get('exclusion_style_rate', 0.2):.0%}）："
                + "、".join(parts)
                + f"。其中 {worst['leaf']} 的落差最大——自身判据只管住 {worst['self_rate']:.0%} 的边界，"
                "却承担了不成比例的现实对象。"
                "但须注意：单前缀链下自身贡献率约等于 1/深度（效度见 M8），这本身是结构必然，不是类型设计缺陷。"
                "真正的风险只落在「低贡献率 + 高现实份额」这一组合上。",
            }
        )

    # 正面定义的类型（对照组，证明指标有区分力）
    strong = [r for r in contrib if r["total_edges"] and r["self_rate"] >= th.get("exclusion_style_rate", 0.2)]
    if strong:
        findings.append(
            {
                "level": "info",
                "code": "B2b",
                "msg": "正面定义的类型：" + "、".join(
                    f"{r['leaf']}({r['self_rate']:.0%})" for r in strong
                ) + "。这些类型的主要边界由自身判据承担，改上游不会推翻它们。",
            }
        )

    # 字段区分度
    for row in fields:
        if row["jaccard"] >= th.get("field_collision", 0.5):
            findings.append(
                {
                    "level": "warn",
                    "code": "B4",
                    "msg": f"字段无法区分：{row['pair'][0]} × {row['pair'][1]} Jaccard={row['jaccard']}，"
                    "边界全压在判据上",
                }
            )
    top_j = fields[0]["jaccard"] if fields else 0.0
    if top_j < th.get("field_collision", 0.5):
        findings.append(
            {
                "level": "info",
                "code": "B4b",
                "msg": f"最高字段重叠仅 J={top_j}，远低于 {th.get('field_collision')} 阈值。"
                "结论：8 类的字段层几乎不重叠，边界完全由判定树承担，判定树质量即全部质量。",
            }
        )

    # 缺口字段可用率
    for row in gaps:
        verdict = (
            "宜扩字段"
            if row["rate"] >= th.get("gap_extend_field", 0.6)
            else "现有 8 类装不下，宜新建类型"
        )
        findings.append(
            {
                "level": "info",
                "code": "B5",
                "msg": f"缺口 {row['gap']}：{row['available']}/{row['need_count']} 项需求可在现有字段找到承载"
                f"（可用率 {row['rate']}），{verdict}。缺口概念：{', '.join(row['missing_concepts'])}",
            }
        )

    # 结构形态
    if shape["is_prefix_chain"]:
        findings.append(
            {
                "level": "warn",
                "code": "B6",
                "msg": f"判定体系是单条前缀链：{shape['longest']} 个节点，全部叶子路径互为前缀，无并列分支。"
                "后果一：任意两类型不可能同时成立，「既是 A 又是 B」的对象只能二选一。"
                "后果二：新类型只能插在链上某一位，不能作为独立维度并存。"
                "后果三：链越靠后，类型越像排除法的剩余项（见 M7）。",
            }
        )
    elif shape["counter_examples"]:
        findings.append(
            {
                "level": "info",
                "code": "B6",
                "msg": f"判定体系含并列分支：{', '.join(shape['counter_examples'])} 的路径不是最长路径的前缀。",
            }
        )

    # 全覆盖：null 出口是否形同虚设
    null_cnt = space["counts"].get("null", 0)
    null_share = null_cnt / space["total"]
    if null_share <= (th.get("null_ceiling") or 0.01):
        findings.append(
            {
                "level": "warn",
                "code": "B7",
                "msg": f"「全树未命中」出口只占判据空间 {null_share:.2%}（{null_cnt}/{space['total']}），"
                f"现实 {real['counts'].get('null', 0)} 例。分类接近全函数：任何对象都会被归入某类。"
                "真正的「装不下」只能靠 gap 闸门显式表达；闸门漏掉的对象不会报未命中，而是被静默归入链尾类型。",
            }
        )

    # M8 效度
    if validity["explained_by_position"]:
        findings.append(
            {
                "level": "info",
                "code": "B8",
                "msg": f"指标效度：M7 与 1/深度 的偏差最大仅 {validity['max_abs_deviation_pp']}pp"
                f"（均值 {validity['mean_abs_deviation_pp']}pp），全部可由位置解释。"
                "结论：M7 不含独立信息，不可当作「类型设计质量」评分使用；它只证明了一件事——"
                "在链式判定中，越靠后的类型越必然是排除法的剩余项。",
            }
        )
    else:
        worst = max(validity["rows"], key=lambda r: abs(r["deviation_pp"]))
        findings.append(
            {
                "level": "warn",
                "code": "B8",
                "msg": f"指标效度：M7 偏离 1/深度 基线最大的是 {worst['leaf']}"
                f"（实测 {worst['observed']:.0%} vs 基线 {worst['baseline_1_over_d']:.0%}，"
                f"{worst['deviation_pp']:+.1f}pp），此处存在位置之外的因素，需单独审查。",
            }
        )

    # M9 特征激活率
    dead = [r for r in activation["rows"] if r["true_count"] == 0]
    never = [r["feature"] for r in dead if r["filled"] == 0]
    allfalse = [r["feature"] for r in dead if r["filled"] > 0]
    if dead:
        msg = f"死特征（{len(dead)} 个）："
        if never:
            msg += f"{', '.join(never)} 在 {activation['total']} 个对象中一次都没被填过；"
        if allfalse:
            msg += f"{', '.join(allfalse)} 填过但全为 false；"
        msg += "对应分支在真实语料中从未触发。不等于应删（本章可能无该类对象），但第二章须复核。"
        findings.append({"level": "warn", "code": "B9", "msg": msg})
    lopsided = [
        f"{r['feature']}({r['true_count']}/{r['seen']})"
        for r in activation["rows"]
        if r["rate"] >= 0.5
    ]
    if lopsided:
        findings.append(
            {
                "level": "info",
                "code": "B9b",
                "msg": f"近似恒真特征：{'、'.join(lopsided)}。区分力弱，单靠它们无法把对象分开。",
            }
        )

    # M10 错配
    over = [r for r in mismatch["rows"] if r["gap_pp"] >= 10]   # 现实多于空间
    under = [r for r in mismatch["rows"] if r["gap_pp"] <= -10]  # 空间多于现实
    if over or under:
        findings.append(
            {
                "level": "warn",
                "code": "B10",
                "msg": "判据顺序与现实分布错配："
                + ("现实承担远超判据空间的 " + "、".join(
                    f"{r['leaf']}(空间 {r['space_share']:.1%} / 现实 {r['real_share']:.0%}，{r['gap_pp']:+.1f}pp)"
                    for r in over
                ) + "；" if over else "")
                + ("判据空间远大于现实需求的 " + "、".join(
                    f"{r['leaf']}(空间 {r['space_share']:.1%} / 现实 {r['real_share']:.0%}，{r['gap_pp']:+.1f}pp)"
                    for r in under
                ) + "。" if under else "")
                + "前者是链尾类型的兜底负担，后者是前置闸门的位置红利。"
                "注意：判据空间按 2^−深度 几何衰减，所以错配度天然受深度影响；"
                "它衡量的是「现实分布偏离几何衰减的程度」，不是类型对错。",
            }
        )

    # M11 弱证据
    hot = [r for r in weak["rows"] if r["rate"] >= (th.get("weak_evidence") or 0.5)]
    if hot:
        findings.append(
            {
                "level": "warn",
                "code": "B11",
                "msg": f"弱证据建卡：{'、'.join(f'{r[chr(108)+chr(101)+chr(97)+chr(102)]}({r[chr(119)+chr(101)+chr(97)+chr(107)]}/{r[chr(97)+chr(100)+chr(109)+chr(105)+chr(116)]}, {r[chr(114)+chr(97)+chr(116)+chr(101)]:.0%})' for r in hot)}"
                " 的 admit 全部由「语境提及 + 单条证据」支撑。"
                "语境句多为「在 X 地发现」「来自 X 国」「藏于 X 馆」，这两类因此成为语境角色的默认归宿。"
                "不等于该类型的判定错，但准入层缺一条「证据强度」判据，是否建卡目前全靠人工取舍。",
            }
        )

    return {
        "space": space,
        "flip": flip,
        "real": real,
        "fields": fields,
        "gaps": gaps,
        "shape": shape,
        "contrib": contrib,
        "validity": validity,
        "activation": activation,
        "mismatch": mismatch,
        "weak": weak,
        "question_vs_ask": qa,
        "findings": findings,
        "thresholds": th,
    }


# ────────────────────────── 输出 ──────────────────────────

def fmt_report(r: dict[str, Any]) -> str:
    sp, fl, real = r["space"], r["flip"], r["real"]
    L: list[str] = []
    a = L.append

    a("# 类型边界审查报告")
    a("")
    a("> 本文件由 `python scripts/boundary_audit.py --report` 生成，勿手改。")
    a("> 审查对象是类型体系本身，不是知识元。指标定义见 `01-domain/boundary-audit.yml`。")
    a("")
    a(f"- 判据空间：{sp['feature_count']} 个布尔特征，全枚举 {sp['total']} 种组合")
    a(f"- 现实语料：第1章 {real['total']} 个判定对象")
    sh = r["shape"]
    a(f"- 判定体系形态：{'单条前缀链（无并列分支）' if sh['is_prefix_chain'] else '含并列分支'}，最长路径 {sh['longest']} 个节点")
    a("- M2（上游判定数）与 M4（现实比例）不单独成表，并入 M1 表的两列。")
    a("")

    a("## M1 判据域体积")
    a("")
    a("「判据空间占比」= 在全部 8192 种特征赋值中，落入该叶子的比例。这是判据覆盖面，不是现实占比。")
    a("")
    a("| 叶子 | 判据空间 | 占比 | 上游判定数 | 判定例数 | 判定占比 | admit 例数 |")
    a("|---|---:|---:|---:|---:|---:|---:|")
    order = sorted(sp["counts"], key=lambda k: -sp["counts"][k])
    for leaf in order:
        cnt = sp["counts"][leaf]
        rc = real["counts"].get(leaf, 0)
        rs = f"{rc / real['total']:.0%}" if real["total"] else "-"
        ac = real.get("admit_counts", {}).get(leaf, 0)
        a(f"| `{leaf}` | {cnt} | {cnt / sp['total']:.1%} | {sp['depth'].get(leaf, '-')} | {rc} | {rs} | {ac} |")
    a(f"| **合计** | **{sp['total']}** | **100%** | | **{real['total']}** | **100%** | "
      f"**{real.get('admit_total', 0)}** |")
    a("")
    a("`判定例数` 含 pending 与 reject；`admit 例数` 只是获得建卡资格者。两个口径不可混用。")
    a("")

    a("代表路径（每个叶子取第一个命中组合的判定链）：")
    a("")
    a("```")
    for leaf in order:
        a(f"{leaf:<28}{' → '.join(sp['sample_trail'].get(leaf, []))}")
    a("```")
    a("")

    a("## M3 翻转邻接（类型间共享边界）")
    a("")
    a("翻转单个特征就会改判的边。面积集中在单一特征 = 单点依赖。")
    a("")
    a("| 从 | 到 | 边数 | 触发特征（按贡献） |")
    a("|---|---|---:|---|")
    for k, c in list(fl["edges"].items())[:20]:
        feats = fl["by_feature"].get(k, {})
        ftxt = "、".join(f"{f}×{n}" for f, n in sorted(feats.items(), key=lambda x: -x[1]))
        a_, b_ = k.split("->")
        a(f"| `{a_}` | `{b_}` | {c} | {ftxt} |")
    a("")

    a("## M5 字段区分度")
    a("")
    a("两类型专有字段集合的 Jaccard。越接近 0，说明字段层越无法区分，边界越依赖判据。")
    a("")
    a("| 类型对 | Jaccard | 交集字段 |")
    a("|---|---:|---|")
    for row in r["fields"][:10]:
        a(f"| {row['pair'][0]} × {row['pair'][1]} | {row['jaccard']} | "
          f"{', '.join(row['intersection']) or '无'} |")
    a("")

    a("## M6 缺口字段可用率")
    a("")
    a("「可用率」= 缺口所需概念中，能在现有 8 类字段里找到承载位置的占比。这是「扩字段 vs 新建类型」的量化依据。")
    a("")
    a("| 缺口 | 需求项 | 可承载 | 可用率 | 无承载的概念 |")
    a("|---|---:|---:|---:|---|")
    for row in r["gaps"]:
        a(f"| {row['gap']} | {row['need_count']} | {row['available']} | {row['rate']} | "
          f"{', '.join(row['missing_concepts'])} |")
    a("")
    for row in r["gaps"]:
        a(f"- **{row['gap']}** 可承载项：" + ("、".join(row["available_via"]) or "无"))
    a("")

    a("## M7 边界自身贡献率")
    a("")
    a("该类型的翻转边中，由它自己的判据特征触发的比例。低于阈值的类型属**排除式定义**——它的身份主要是「前面都不是」。")
    a("")
    a("| 叶子 | 自身判据 | 自身边 | 总边 | 自身贡献率 | 主要前置特征 | 判读 |")
    a("|---|---|---:|---:|---:|---|---|")
    for row in r["contrib"]:
        others = [(f, c) for f, c in row["by_feature"].items() if f != row["self_feature"]][:2]
        otxt = "、".join(f"{f}×{c}" for f, c in others) or "—"
        rate = row["self_rate"]
        tag = "排除式" if rate < r["thresholds"].get("exclusion_style_rate", 0.2) else "正面定义"
        a(f"| `{row['leaf']}` | {row['self_feature']} | {row['self_edges']} | {row['total_edges']} | "
          f"{rate:.0%} | {otxt} | {tag} |")
    a("")

    a("## M8 指标效度自检")
    a("")
    a("检验 M7 是否只是 1/深度 的换写。若全部吻合，M7 不含独立信息，只能用于说明结构事实，不能当质量评分。")
    a("")
    a("| 叶子 | 深度 d | 实测自身贡献率 | 基线 1/d | 偏差 |")
    a("|---|---:|---:|---:|---:|")
    for row in sorted(r["validity"]["rows"], key=lambda x: x["depth"]):
        a(f"| `{row['leaf']}` | {row['depth']} | {row['observed']:.0%} | "
          f"{row['baseline_1_over_d']:.0%} | {row['deviation_pp']:+.1f}pp |")
    a("")
    a(f"最大偏差 {r['validity']['max_abs_deviation_pp']}pp，"
      f"均值 {r['validity']['mean_abs_deviation_pp']}pp。"
      + ("**结论：M7 完全由位置解释。**" if r["validity"]["explained_by_position"] else "**存在位置之外的因素。**"))
    a("")

    a("## M9 特征现实激活率")
    a("")
    a(f"第1章 {r['activation']['total']} 个对象中该特征判为 true 的比例。分母为全部对象，未填按闭世界算 false"
      "（与判定器语义一致）。")
    a("")
    a("| 特征 | 判 true | 曾填 | 激活率 | 判读 |")
    a("|---|---:|---:|---:|---|")
    for row in r["activation"]["rows"]:
        tag = "死特征：分支永不触发" if row["true_count"] == 0 else ("近乎恒真：无区分力" if row["rate"] >= 0.5 else "")
        a(f"| `{row['feature']}` | {row['true_count']} | {row['filled']} | {row['rate']:.0%} | {tag} |")
    a("")
    a(f"最高激活率 {r['activation']['max_rate']:.0%}。没有任何单一特征能覆盖多数对象，"
      "说明现实对象是多峰分布，不是少数几类占多数。")
    a("")

    a("## M10 判据空间与现实分布的错配")
    a("")
    a("`错配 = 现实占比 − 判据空间占比`。正值为「判据空间小、现实承担多」，负值为「判据空间大、现实用得少」。")
    a("")
    a("| 叶子 | 判据空间占比 | 现实占比 | 错配 | 现实例数 |")
    a("|---|---:|---:|---:|---:|")
    for row in r["mismatch"]["rows"]:
        a(f"| `{row['leaf']}` | {row['space_share']:.1%} | {row['real_share']:.0%} | "
          f"{row['gap_pp']:+.1f}pp | {row['real_count']} |")
    a("")

    a("## M11 弱证据建卡率")
    a("")
    a("某类型的 admit 中，由「语境提及（role=context）+ 单条证据」支撑的比例。")
    a("")
    a("| 类型 | admit | 弱证据 | 弱证据率 | 判读 |")
    a("|---|---:|---:|---:|---|")
    for row in r["weak"]["rows"]:
        tag = "语境默认归宿" if row["rate"] >= r["thresholds"].get("weak_evidence", 0.5) else ""
        a(f"| `{row['leaf']}` | {row['admit']} | {row['weak']} | {row['rate']:.0%} | {tag} |")
    a("")

    a("## 定义与判据对照")
    a("")
    a("| 类型 | 判定树 ask | registry question | 有叶子 |")
    a("|---|---|---|---|")
    for row in r["question_vs_ask"]:
        a(f"| `{row['type']}` | {row['tree_ask'] or '—'} | {row['registry_question'] or '—'} | "
          f"{'是' if row['has_leaf'] else '**否**'} |")
    a("")

    a("## 审查结论（机械部分）")
    a("")
    level_icon = {"error": "✗", "warn": "!", "info": "·"}
    for f in r["findings"]:
        a(f"- {level_icon.get(f['level'], '·')} **{f['code']}** {f['msg']}")
    a("")
    a(f"共 {len(r['findings'])} 条，其中 error {sum(1 for f in r['findings'] if f['level'] == 'error')} 条、"
      f"warn {sum(1 for f in r['findings'] if f['level'] == 'warn')} 条。")
    a("")
    a("语义层的审查结论不在本文件：见 `04-runtime/boundary-findings.md`（人工撰写，逐条带证据与处置建议）。")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="类型边界审查器")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true", help="只报 error 级问题，有则退出 1")
    ap.add_argument("--report", help="把人读报告写入该路径")
    args = ap.parse_args()

    r = audit()

    if args.check:
        errs = [f for f in r["findings"] if f["level"] == "error"]
        for f in errs:
            print(f"[{f['code']}] {f['msg']}")
        print(f"边界硬问题：{len(errs)} 条")
        return 1 if errs else 0

    if args.report:
        p = Path(args.report)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(fmt_report(r), encoding="utf-8")
        print(f"已写入 {p}")

    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif not args.report:
        print(fmt_report(r))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
