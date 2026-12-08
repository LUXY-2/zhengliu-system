#!/usr/bin/env python3
"""外部卡片适配器 v0.1 —— 把别的知识库卡片机械重排成本系统的字段契约。

职责边界（硬约束）：
- 只搬键，不改值。原值是「未核对」就还是「未核对」，不会因为换成我们的字段名变成事实。
- 只映射结构。不判类型、不判关系方向、不补缺值、不合并重复卡。
- 判不了的留 pending：外来键进 x_foreign 原样保留，标注状态与建议，等人工裁决。
- 缺的公共必填不填占位值。缺就是缺，写进报告头部注释，禁止用「待补」冒充有值。

用法：
    python scripts/adapt_card.py <卡片.md>                     # 只报告
    python scripts/adapt_card.py <卡片.md> --draft out/        # 另存草稿
    python scripts/adapt_card.py --dir <语料目录> --report r.md --draft out/

退出码：0 完成（存在待裁决项也返回 0） / 1 输入错误
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = ROOT / "01-domain"
SCHEMA = yaml.safe_load((DOMAIN / "field-schema.yml").read_text(encoding="utf-8"))
REGISTRY = yaml.safe_load((DOMAIN / "type-registry.yml").read_text(encoding="utf-8"))
FMAP = yaml.safe_load((DOMAIN / "foreign-map.yml").read_text(encoding="utf-8"))

CORE = {t["code"] for t in REGISTRY["types"]}
CANDIDATES = {c["code"] for c in REGISTRY.get("candidates", [])}
REQUIRED = [f["key"] for f in SCHEMA["public_required"]]
COMMON = (
    set(REQUIRED)
    | {f["key"] for f in SCHEMA["public_conditional"]}
    | {f["key"] for f in SCHEMA["legacy"]}
)
CANON_SRC_KEYS = {"citation", "location", "url", "evidence_ref"}
CANON_REF_KEYS = {s["key"].split(".", 1)[1] for s in SCHEMA["nested"]["sources"]["subfields"] if s["key"].startswith("evidence_ref.")}
CANON_REL_KEYS = {s["key"].split(".", 1)[-1] for s in SCHEMA["nested"]["relations"]["subfields"] if not s["key"].startswith("evidence_ref.")}
TARGET_BODY = FMAP["meta"]["target_body"]["sections"]

# 子键说明：从 foreign-map 的两张子键表里取，报告直接引用，不另写一份
SUB_NOTE: dict[str, str] = {}
for _sys in FMAP["systems"].values():
    for _k in (_sys.get("sources_sub") or {}).get("foreign_only", []) or []:
        SUB_NOTE[f"sources[].{_k['key']}"] = _k.get("proposal", "")
    for _k in (_sys.get("relations_sub") or {}).get("foreign_only", []) or []:
        SUB_NOTE[f"relations[].{_k['key']}"] = _k.get("proposal", "")
        SUB_NOTE.setdefault(f"sources[].{_k['key']}", _k.get("proposal", ""))



def split_doc(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("frontmatter 未闭合")
    return yaml.safe_load(parts[1]) or {}, parts[2]


def detect(fm: dict, body: str) -> str:
    for name, spec in FMAP["systems"].items():
        if name == "unknown":
            continue
        det = spec.get("detect") or {}
        if any(m in body for m in det.get("body_any", [])) or any(k in fm for k in det.get("fm_any", [])):
            return name
    return "unknown"


def body_sections(body: str) -> list[tuple[int, str]]:
    out = []
    for m in re.finditer(r"^(#{2,3})\s+(.+)$", body, re.M):
        out.append((len(m.group(1)), m.group(2).strip()))
    return out


def adapt(path: Path) -> dict:
    fm, body = split_doc(path.read_text(encoding="utf-8"))
    sysname = detect(fm, body)
    spec = FMAP["systems"][sysname]
    alias = spec.get("alias") or {}
    fonly = {x["key"]: x for x in (spec.get("foreign_only") or [])}
    ssub = spec.get("sources_sub") or {}
    rsub = spec.get("relations_sub") or {}

    tcode = fm.get("type")
    type_keys = {f["key"] for f in SCHEMA["types"].get(tcode or "", {}).get("fields", [])}
    allowed = COMMON | type_keys

    mapped: dict = {}
    foreign: dict = {}
    renamed: list[str] = []
    for k, v in fm.items():
        key = alias.get(k, k)
        if key != k:
            renamed.append(f"{k}→{key}")
        if key in allowed:
            mapped[key] = v
        else:
            foreign[key] = v

    # sources 子键收口
    src_out, src_foreign = [], []
    for i, s in enumerate(fm.get("sources") or [], 1):
        if not isinstance(s, dict):
            src_foreign.append(f"sources[{i}] 非对象，原样保留")
            continue
        keep, extra = {}, {}
        for k, v in s.items():
            if k in CANON_SRC_KEYS:
                if k == "evidence_ref" and isinstance(v, dict):
                    ref_keep, ref_extra = {}, {}
                    for rk, rv in v.items():
                        (ref_keep if rk in CANON_REF_KEYS else ref_extra)[rk] = rv
                    keep[k] = ref_keep
                    for rk, rv in ref_extra.items():
                        extra[f"evidence_ref.{rk}"] = rv
                else:
                    keep[k] = v
            else:
                extra[k] = v
        if extra:
            keep["x_foreign"] = extra  # 原样保留，不删内容
        src_out.append(keep)
        for k in extra:
            src_foreign.append(f"sources[].{k}")
    if "sources" in mapped:
        mapped["sources"] = src_out

    # relations 子键收口
    rel_out, rel_foreign = [], []
    for i, r in enumerate(fm.get("relations") or [], 1):
        if not isinstance(r, dict):
            rel_foreign.append(f"relations[{i}] 非对象")
            continue
        keep, extra = {}, {}
        for k, v in r.items():
            if k in CANON_REL_KEYS:
                keep[k] = v
            elif k == "evidence_ref" and isinstance(v, dict):
                ref_keep, ref_extra = {}, {}
                for rk, rv in v.items():
                    (ref_keep if rk in CANON_REF_KEYS else ref_extra)[rk] = rv
                keep[k] = ref_keep
                for rk, rv in ref_extra.items():
                    extra[f"evidence_ref.{rk}"] = rv
            else:
                extra[k] = v
        if extra:
            keep["x_foreign"] = extra
        rel_out.append(keep)
        for k in extra:
            rel_foreign.append(f"relations[].{k}")
    if "relations" in mapped:
        mapped["relations"] = rel_out

    # 正文段落对照
    bmap = spec.get("body_map") or {}
    coarse = bool(spec.get("coarse"))
    secs = body_sections(body)
    sec_pairs = []
    for lvl, name in secs:
        target = bmap.get(name)
        sec_pairs.append({"level": lvl, "name": name, "target": target, "coarse": bool(coarse and target)})

    missing = [k for k in REQUIRED if k not in mapped or mapped.get(k) in (None, "", [], {})]

    if tcode in CORE:
        type_state = "core"
    elif tcode in CANDIDATES:
        type_state = "candidate"
    else:
        type_state = "unknown"

    return {
        "file": str(path),
        "name": path.name,
        "system": sysname,
        "type": tcode,
        "type_state": type_state,
        "mapped_keys": sorted(mapped),
        "mapped_count": len(mapped),
        "foreign": sorted(foreign),
        "foreign_detail": {k: fonly.get(k, {"status": "unknown", "reason": "映射表未登记", "proposal": "人工判断"}) for k in foreign},
        "renamed": renamed,
        "src_foreign": sorted(set(src_foreign)),
        "rel_foreign": sorted(set(rel_foreign)),
        "missing_required": missing,
        "sections": sec_pairs,
        "unmapped_sections": [s["name"] for s in sec_pairs if s["level"] == 2 and not s["target"]],
        "unmapped_subsections": [s["name"] for s in sec_pairs if s["level"] == 3 and not s["target"]],
        "fm_out": mapped,
        "foreign_out": foreign,
        "body": body,
    }


def draft_md(r: dict) -> str:
    stamp = dt.date.today().isoformat()
    head = [
        "---",
        f"# 由 scripts/adapt_card.py 生成于 {stamp}，未经人工裁决，不得直接当正式卡使用",
        f"# 来源：{r['file']}（体系 {r['system']}，原类型 {r['type']} / {r['type_state']}）",
    ]
    if r["missing_required"]:
        head.append(f"# 缺公共必填（原文无此值，禁止自动填）：{', '.join(r['missing_required'])}")
    if r["foreign"]:
        head.append(f"# 待裁决外来键（原样保留于 x_foreign）：{', '.join(r['foreign'])}")
    if r["src_foreign"]:
        head.append(f"# 待裁决来源子键（已存在 sources[].x_foreign 内）：{', '.join(r['src_foreign'])}")
    if r["rel_foreign"]:
        head.append(f"# 待裁决关系子键（已存在 relations[].x_foreign 内）：{', '.join(r['rel_foreign'])}")
    if r["unmapped_sections"]:
        head.append(f"# 无法对应的正文段落：{', '.join(r['unmapped_sections'])}")
    head.append("# 正文原样附在文末，未改写、未删节")
    body_yaml = yaml.safe_dump(r["fm_out"], allow_unicode=True, sort_keys=False, default_flow_style=False).rstrip()
    out = "\n".join(head) + "\n" + body_yaml + "\n"
    if r["foreign_out"]:
        out += "x_foreign:  # 映射表未覆盖的字段，原样保留\n"
        out += yaml.safe_dump(r["foreign_out"], allow_unicode=True, sort_keys=False, default_flow_style=False).replace(
            "\n", "\n  "
        ).rstrip() + "\n"
    out += "---\n\n"
    out += "<!-- 建议段落对应：\n"
    for s in r["sections"]:
        mark = f"→ {s['target']}" if s["target"] else "→ 〔待人工归类〕"
        out += f"  {'  ' * (s['level'] - 2)}{s['name']} {mark}\n"
    out += "-->\n\n"
    out += "## 原始正文（未改写）\n" + r["body"].rstrip() + "\n"
    return out


def report_md(rows: list[dict]) -> str:
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "# 适配报告",
        "",
        f"生成时间：{stamp}　生成器：`scripts/adapt_card.py`",
        "",
        "本报告只记机械结果，不含任何语义判断。表内计数来自实际文件，未做估计。",
        "",
        "| 文件 | 体系 | 原类型 | 12 项必填 | 直通字段 | 待裁决外来键 | 正文段落命中 | 段落粗映射 |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        top = [s for s in r["sections"] if s["level"] == 2]
        hit = len([s for s in top if s["target"]])
        coarse = len([s for s in top if s["target"] and s["coarse"]])
        lines.append(
            f"| {r['name']} | {r['system']} | {r['type'] or '-'}（{r['type_state']}） | "
            f"{12 - len(r['missing_required'])}/12 | {r['mapped_count']} | "
            f"{len(r['foreign']) + len(r['src_foreign']) + len(r['rel_foreign'])} | "
            f"{hit}/{len(top)} | {coarse} |"
        )

    lines += ["", "## 共性缺口", ""]
    all_missing: dict[str, int] = {}
    all_foreign: dict[str, int] = {}
    for r in rows:
        for k in r["missing_required"]:
            all_missing[k] = all_missing.get(k, 0) + 1
        for k in r["foreign"] + r["src_foreign"] + r["rel_foreign"]:
            key = re.sub(r"\[\d+\]", "[]", k)
            all_foreign[key] = all_foreign.get(key, 0) + 1
    n = len(rows)
    lines.append("| 缺的必填项 | 涉及卡片数 |")
    lines.append("|---|---:|")
    for k, v in sorted(all_missing.items(), key=lambda x: -x[1]):
        lines.append(f"| {k} | {v}/{n} |")
    lines += ["", "| 待裁决外来键 | 涉及卡片数 | 说明 |", "|---|---:|---|"]
    seen = set()
    for r in rows:
        for k in r["foreign"]:
            if k in seen:
                continue
            seen.add(k)
            d = r["foreign_detail"].get(k, {})
            lines.append(f"| {k} | {all_foreign.get(k, 0)}/{n} | {d.get('proposal', '人工判断')} |")
    for k, v in sorted(all_foreign.items(), key=lambda x: -x[1]):
        if "[]" in k:
            lines.append(f"| {k} | {v}/{n} | {SUB_NOTE.get(k, '见 foreign-map.yml')} |")

    lines += [
        "",
        "## 不得由脚本代劳的四件事",
        "",
        "1. 补 12 项必填里的缺值：`confidence`、`consensus`、`last_verified` 等必须有人判过才能写。",
        "2. 判定外来键去留：`sentence_summary`、`original_quotes`、`role`、`scope` 是改契约的事，不是搬键。",
        "3. 把粗映射的正文段落重排成九节：PNP 的三级标题有 20 余种，机械归类会丢论证结构。",
        "4. 决定候选类型（family / archive 等）是否转正：本适配器只标注，不建卡。",
        "",
    ]
    return "\n".join(lines)


def collect(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return sorted(p for p in target.rglob("*.md") if p.is_file())


def main() -> int:
    ap = argparse.ArgumentParser(description="外部卡片适配器")
    ap.add_argument("cards", nargs="*", help="卡片文件")
    ap.add_argument("--dir", action="append", default=[], help="语料目录，可重复")
    ap.add_argument("--draft", help="草稿输出目录")
    ap.add_argument("--report", help="报告输出文件（markdown）")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    paths: list[Path] = [Path(p) for p in args.cards]
    for d in args.dir:
        paths += collect(Path(d))
    if not paths:
        ap.error("需要至少一个卡片路径，或用 --dir 指定语料目录")

    rows = []
    for p in paths:
        try:
            rows.append(adapt(p))
        except Exception as exc:  # noqa: BLE001
            print(f"[跳过] {p}: {exc}", file=sys.stderr)

    if args.json:
        import json

        slim = [{k: v for k, v in r.items() if k not in ("fm_out", "foreign_out", "body")} for r in rows]
        print(json.dumps(slim, ensure_ascii=False, indent=2))
    else:
        print(f"{'文件':<46}{'体系':<10}{'类型':<12}{'必填':<7}{'外来':<6}{'段落'}")
        for r in rows:
            top = [s for s in r["sections"] if s["level"] == 2]
            hit = len([s for s in top if s["target"]])
            print(
                f"{r['name'][:44]:<46}{r['system']:<10}{(r['type'] or '-')[:10]:<12}"
                f"{12 - len(r['missing_required'])}/12  "
                f"{len(r['foreign']) + len(r['src_foreign']) + len(r['rel_foreign']):<6}"
                f"{hit}/{len(top)}"
            )

    if args.draft:
        outdir = Path(args.draft)
        for r in rows:
            sub = outdir / r["system"]
            sub.mkdir(parents=True, exist_ok=True)
            (sub / r["name"]).write_text(draft_md(r), encoding="utf-8")
        print(f"\n草稿已写入 {outdir}（共 {len(rows)} 张，未裁决，勿当正式卡）")

    if args.report:
        Path(args.report).write_text(report_md(rows), encoding="utf-8")
        print(f"报告已写入 {args.report}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
