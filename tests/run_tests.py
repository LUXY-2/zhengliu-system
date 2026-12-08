#!/usr/bin/env python3
"""一键回归：正例全绿 + 负例必须报错。

正例 = 13 个类型已知对象（含 1 个故意要求「未命中」的家族），来自 INFO-KU / PNP-KU 真实条目。
负例 = 故意构造的非法输入，脚本必须拒绝。
端到端 = 设计史第1章原文 → 断裂检测 → 引文反查 → 判定 → 建卡体检。\n边界审查 = 类型体系本身的结构指标（勿删，删了等于放弃对配置漂移的监控）。

用法：python tests/run_tests.py
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import yaml
from pathlib import Path

# Child CLI output is decoded as UTF-8 by this runner.
os.environ["PYTHONUTF8"] = "1"

ROOT = Path(__file__).resolve().parent.parent
CLI = [sys.executable, str(ROOT / "scripts" / "classify.py")]
FIXTURES = ROOT / "tests" / "fixtures" / "cases.jsonl"
ADAPTER = [sys.executable, str(ROOT / "scripts" / "adapt_card.py")]
INTAKE = [sys.executable, str(ROOT / "scripts" / "intake.py")]
VERDICTS = [sys.executable, str(ROOT / "scripts" / "verdicts.py")]
CHECKCARD = [sys.executable, str(ROOT / "scripts" / "check_card.py")]
CH01 = ROOT / "02-sources" / "ch01-prehistory" / "ch01-prehistory.md"
CH01_V = ROOT / "03-knowledge" / "intake" / "ch01.verdicts.yml"
BOUNDARY = [sys.executable, str(ROOT / "scripts" / "boundary_audit.py")]
PIPELINE = [sys.executable, str(ROOT / "scripts" / "pipeline_check.py")]
GAP_AUDIT = ROOT / "04-runtime" / "pipeline-gap-audit.md"
STATUSS = [sys.executable, str(ROOT / "scripts" / "status.py")]
INDEXS = [sys.executable, str(ROOT / "scripts" / "index.py")]
PIPECHK = [sys.executable, str(ROOT / "scripts" / "check_pipeline.py")]
QUOTES = [sys.executable, str(ROOT / "scripts" / "check_quotes.py")]
MIGRATE = [sys.executable, str(ROOT / "scripts" / "migrate_source_ref.py")]
LEDGER = [sys.executable, str(ROOT / "scripts" / "ledger.py")]
BATCH = [sys.executable, str(ROOT / "scripts" / "batch.py")]

# (说明, 参数, 期望退出码, 期望出现在输出里的关键词)
NEGATIVE = [
    ("禁止角色 given admit", ["--name", "X", "--feature", "single_natural_person=true",
                            "--role", "apparatus", "--verdict", "admit"], 1, "禁止建卡角色"),
    ("非法子类", ["--name", "X", "--feature", "collective=true",
                "--feature", "charter_or_office_based=true",
                "--sub-type", "brand", "--verdict", "admit"], 1, "不在 institution 的受控子类表"),
    ("非法结论", ["--name", "X", "--feature", "single_natural_person=true",
                "--verdict", "maybe"], 1, "非法"),
    ("特征名拼错", ["--name", "X", "--feature", "definable_word=true"], 2, "未知特征名"),
]


def run(args: list[str]) -> tuple[int, str]:
    p = subprocess.run(CLI + args, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def run_any(cmd: list[str]) -> tuple[int, str]:
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def run_adapt(args: list[str]) -> tuple[int, str]:
    p = subprocess.run(ADAPTER + args, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main() -> int:
    failures = 0

    code, out = run(["--check-config"])
    if code != 0:
        print("[FAIL] 配置自检未通过")
        print(out)
        failures += 1
    else:
        print("[PASS] 配置自检")

    code, out = run(["--batch", str(FIXTURES), "--json"])
    try:
        results = json.loads(out)
    except json.JSONDecodeError:
        print("[FAIL] 批量输出不是合法 JSON")
        print(out)
        return 1

    ok = 0
    for r in results:
        if r.get("match") is True and not r["errors"]:
            ok += 1
        else:
            failures += 1
            print(f"[FAIL] {r['name']}: 期望 {r.get('expected')} 实得 {r['type']}")
            for e in r["errors"]:
                print("       ", e)
    print(f"[{'PASS' if ok == len(results) else 'PART'}] 正例 {ok}/{len(results)}")

    for label, args, want_code, want_text in NEGATIVE:
        code, out = run(args)
        good = code == want_code and want_text in out
        print(f"[{'PASS' if good else 'FAIL'}] 负例：{label}")
        if not good:
            failures += 1
            print(f"       exit={code}（期望 {want_code}），输出未包含「{want_text}」")

    # 卡片体检器：结构完整的样例应过，故意造错的样例必须被拒
    checker = [sys.executable, str(ROOT / "scripts" / "check_card.py")]
    p = subprocess.run(checker + [str(ROOT / "tests" / "fixtures" / "card-ok.md")],
                       capture_output=True, text=True, encoding="utf-8")
    good = p.returncode == 0
    print(f"[{'PASS' if good else 'FAIL'}] 体检器：结构完整样例通过")
    if not good:
        failures += 1
        print(p.stdout or p.stderr)

    p = subprocess.run(checker + [str(ROOT / "tests" / "fixtures" / "card-bad.md")],
                       capture_output=True, text=True, encoding="utf-8")
    out = p.stdout or ""
    good = (
        p.returncode == 1
        and "缺公共必填字段 updated" in out
        and "候选类型" in out
        and "confidence" in out
        and "source_count" in out
    )
    print(f"[{'PASS' if good else 'FAIL'}] 体检器：四类错误全部拦下")
    if not good:
        failures += 1
        print(f"       exit={p.returncode}")
        print(out or p.stderr)

    # 适配器：外来键必须被识别且原样保留，正文必须逐字附着
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        code, out = run_adapt([str(ROOT / "tests" / "fixtures" / "card-foreign.md"), "--json"])
        try:
            row = json.loads(out)[0]
        except Exception:  # noqa: BLE001
            row = {}
        good = (
            code == 0
            and row.get("system") == "pnp_ku"
            and "process_ref" in (row.get("foreign") or [])
            and len(row.get("src_foreign") or []) == 3
            and len(row.get("rel_foreign") or []) == 2
            and len(row.get("missing_required") or []) == 6
        )
        print(f"[{'PASS' if good else 'FAIL'}] 适配器：外来键识别与计数")
        if not good:
            failures += 1
            print("       ", out[:400])

        run_adapt([str(ROOT / "tests" / "fixtures" / "card-foreign.md"), "--draft", td])
        draft = Path(td) / "pnp_ku" / "card-foreign.md"
        text = draft.read_text(encoding="utf-8") if draft.exists() else ""
        good = (
            draft.exists()
            and "x_foreign" in text
            and "sentence_summary" in text
            and "测试用正文，验证原样保留。" in text
            and "role" in text
        )
        print(f"[{'PASS' if good else 'FAIL'}] 适配器：草稿保留外来键与原文正文")
        if not good:
            failures += 1
            print("       草稿存在：", draft.exists())

    # ── 第1章端到端：原文 → 断裂检测 → 引文反查 → 判定 → 建卡体检 ──
    if CH01.exists() and CH01_V.exists():
        code, out = run_any(INTAKE + [str(CH01), "--damage"])
        good = code == 0 and "合计 4 处" in out
        print(f"[{'PASS' if good else 'FAIL'}] 端到端：断裂检测命中 4 处已知缺陷")
        if not good:
            failures += 1
            print("       ", out[-300:])

        code, out = run_any(VERDICTS + [str(CH01_V), "--check-quotes", str(CH01)])
        good = code == 0 and "全部逐字命中原文" in out
        print(f"[{'PASS' if good else 'FAIL'}] 端到端：82 条引文逐字反查通过")
        if not good:
            failures += 1
            print("       ", out[-400:])

        code, out = run_any(VERDICTS + [str(CH01_V), "--summary", "--json"])
        try:
            st = json.loads(out[out.index("{"):])
        except Exception:  # noqa: BLE001
            st = {}
        good = (code == 0 and st.get("total") == 79
                and st.get("by_gap") == {"species": 5, "archaeological_culture": 5, "artifact_type": 6}
                and st.get("by_verdict", {}).get("reject") == 5)
        print(f"[{'PASS' if good else 'FAIL'}] 端到端：判定表 79 项、缺口 16、拒绝 5")
        if not good:
            failures += 1
            print("       ", st)

        code, out = run_any(CLI + ["--batch", str(ROOT / "03-knowledge" / "intake" / "ch01.cases.jsonl")])
        good = code == 0 and "✗" not in out
        print(f"[{'PASS' if good else 'FAIL'}] 端到端：79 条判定与期望全一致")
        if not good:
            failures += 1
            print("       ", "\n".join(l for l in out.splitlines() if "✗" in l)[:400])

        cards = sorted((ROOT / "03-knowledge" / "units").glob("*/*.md"))
        # 卡数过千时 Windows 命令行会超长，改由体检器自己 glob（--all）
        code, out = run_any(CHECKCARD + ["--all", "--source-root", str(ROOT)])
        good = code == 0 and f"合计 {len(cards)} 张，0 张有错误" in out
        print(f"[{'PASS' if good else 'FAIL'}] 端到端：{len(cards)} 张单元卡体检 0 错误")
        if not good:
            failures += 1
            print("       ", out[-400:])

    # 缺口对象必须返回 3，且不得被 admit
    code, out = run(["--name", "手斧", "--feature", "artifact_class=true"])
    good = code == 3 and "不得建卡" in out
    print(f"[{'PASS' if good else 'FAIL'}] 缺口：命中 gap 返回 3 且标注不得建卡")
    if not good:
        failures += 1
        print("       exit=", code)

    code, out = run(["--name", "能人", "--feature", "species_or_population=true",
                     "--verdict", "admit"])
    good = code == 1 and "不得给出 admit" in out
    print(f"[{'PASS' if good else 'FAIL'}] 缺口：缺口对象给 admit 必须被拦")
    if not good:
        failures += 1
        print("       ", out[-300:])

    # ── 边界审查：把第四步的结论锁住，防止配置漂移后数字静默变化 ──
    code, out = run_any(BOUNDARY + ["--check"])
    good = code == 0 and "边界硬问题：0 条" in out
    print(f"[{'PASS' if good else 'FAIL'}] 边界：无死类型、无脱节叶子")
    if not good:
        failures += 1
        print("       ", out[-300:])

    code, out = run_any(BOUNDARY + ["--json"])
    try:
        bj = json.loads(out[out.index("{"):])
    except Exception:  # noqa: BLE001
        bj = {}
    sp = bj.get("space", {})
    good = sp.get("feature_count") == 13 and sp.get("total") == 8192 and len(sp.get("counts", {})) == 12
    print(f"[{'PASS' if good else 'FAIL'}] 边界：13 特征 / 8192 组合 / 12 个叶子（8 类 + 3 缺口 + 未命中）")
    if not good:
        failures += 1
        print("       ", {k: sp.get(k) for k in ("feature_count", "total")}, len(sp.get("counts", {})))

    # place 是最末端的兜底位：判据空间极小、深度极大
    good = sp.get("counts", {}).get("type:place") == 48 and sp.get("depth", {}).get("type:place") == 8
    print(f"[{'PASS' if good else 'FAIL'}] 边界：place 判据空间 48、深度 8")
    if not good:
        failures += 1
        print("       ", sp.get("counts", {}).get("type:place"), sp.get("depth", {}).get("type:place"))

    # 指标效度：M7 必须能被 1/深度 解释，否则说明结构变了
    good = bj.get("validity", {}).get("explained_by_position") is True
    print(f"[{'PASS' if good else 'FAIL'}] 边界：M7 由位置解释（<5pp）")
    if not good:
        failures += 1
        print("       ", bj.get("validity", {}).get("max_abs_deviation_pp"))

    # 死特征：第一章唯一一个是 one_time_occurrence
    dead = [r["feature"] for r in bj.get("activation", {}).get("rows", []) if r["true_count"] == 0]
    good = dead == ["one_time_occurrence"]
    print(f"[{'PASS' if good else 'FAIL'}] 边界：死特征恰为 one_time_occurrence（{dead}）")
    if not good:
        failures += 1

    # 弱证据：place 100%、term 0%，两类必须分开
    weak = {r["leaf"]: r["rate"] for r in bj.get("weak", {}).get("rows", [])}
    good = weak.get("type:place") == 1.0 and weak.get("type:term") == 0.0
    print(f"[{'PASS' if good else 'FAIL'}] 边界：弱证据率 place=100% / term=0%")
    if not good:
        failures += 1
        print("       ", weak)

    # 缺口字段可用率必须低于扩字段阈值，否则「宜新建类型」的结论不成立
    rates = {r["gap"]: r["rate"] for r in bj.get("gaps", [])}
    good = rates and all(v < 0.6 for v in rates.values())
    print(f"[{'PASS' if good else 'FAIL'}] 边界：三个缺口可用率均 < 0.6（{rates}）")
    if not good:
        failures += 1

    # ── 新门禁负例：三项门禁都必须真的会红，不能只判「文件在不在」──
    import importlib.util
    import shutil
    import tempfile

    def _mod(name: str):
        spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    # 1) mention 池漏一人：从表里删掉最后一项，check 必须报「表里没有」
    mm = _mod("mentions")
    pool = mm.load()
    pool["entries"] = pool["entries"][:-1]
    tmp = Path(tempfile.mkdtemp()) / "mentions.yml"
    tmp.write_text(yaml.safe_dump(pool, allow_unicode=True, sort_keys=False), encoding="utf-8")
    keep_out = mm.OUT
    mm.OUT = tmp
    ok, msg = mm.check()
    mm.OUT = keep_out
    shutil.rmtree(tmp.parent, ignore_errors=True)
    good = (not ok) and "没有" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：mention 池漏一人必须报错")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # 2) 陈述改过一个字：指纹应立刻失效（这是 G.2 唯一的实质判据）
    sr = _mod("semantic_review")
    d = sr.collect()
    cid = sorted(d["claims"])[0]
    before = d["claims"][cid]["claim_text"]
    d["claims"][cid]["claim_text"] = before + "（补）"
    r = sr.review(d)
    stale_kinds = [p for p in r["problems"] if p["kind"] == "判读过期"]
    good = r["totals"]["stale"] == 1 and len(stale_kinds) == 1
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：陈述改一字 → 判读过期（{cid}）")
    if not good:
        failures += 1
        print("       ", r["totals"], stale_kinds[:1])

    # 3) 覆盖报告里有漏段未登记：登记表只剩一条，报告两条 → 必须报「未登记」
    pc = _mod("pipeline_check")
    td = Path(tempfile.mkdtemp())
    (td / "04-runtime").mkdir()
    (td / "01-domain").mkdir()
    shutil.copy(ROOT / "04-runtime" / "transcription-coverage.json", td / "04-runtime")
    gaps = yaml.safe_load((ROOT / "01-domain" / "transcription-gaps.yml").read_text(encoding="utf-8"))
    gaps["sources"]["ch01-prehistory"]["missing"] = gaps["sources"]["ch01-prehistory"]["missing"][:1]
    (td / "01-domain" / "transcription-gaps.yml").write_text(
        yaml.safe_dump(gaps, allow_unicode=True, sort_keys=False), encoding="utf-8")
    keep_root = pc.ROOT
    pc.ROOT = td
    ok, msg = pc._probe_transcription_coverage([])
    pc.ROOT = keep_root
    shutil.rmtree(td, ignore_errors=True)
    good = (not ok) and "未登记" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：漏段未登记必须报错")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # 4) 结构层：主题成员被手改掉一个，必须报「与重算不符」
    st = _mod("structure")
    tps = st.topics()
    first = tps[0]
    victim = st.declared_members(first["body"])[0]
    first["body"] = first["body"].replace(f"| {victim} |", "| 已删 |", 1)
    keep_topics = st.topics
    st.topics = lambda: tps
    ok, msg = st.check()
    st.topics = keep_topics
    good = (not ok) and "成员与重算不符" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：主题成员被手改必须报错（{victim}）")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # 5) 结构层：override 没写理由，必须报「override 缺 reason」
    tps2 = [dict(t, overrides=[{k: v for k, v in o.items() if k != "reason"}
                               for o in t["overrides"]]) if t["overrides"] else t
            for t in st.topics()]
    st.topics = lambda: tps2
    ok, msg = st.check()
    st.topics = keep_topics
    good = (not ok) and "override 缺 reason" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：override 无理由必须报错")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # 6) 结构层：待定池丢失，未归属的卡必须被抓出来（防「悄悄漏掉几张卡」）
    td2 = Path(tempfile.mkdtemp()) / "nope.yml"
    keep_pending = st.PENDING
    st.PENDING = td2
    ok, msg = st.check()
    st.PENDING = keep_pending
    shutil.rmtree(td2.parent, ignore_errors=True)
    good = (not ok) and "未归属且未登记" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：待定池丢失必须报错")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # 7) 结构层：单 KU 的分节立不成主题（≥2 门槛）
    one = {"path": ROOT / "x.md", "topic_id": "thin", "question": "试",
           "section": "ch01-prehistory::语言的发端", "status": "provisional", "overrides": [],
           "body": f"{st.AUTO_OPEN}\n| ku | 名称 | 类型 | 证据行 | 本卡证据分布 |\n"
                   f"|---|---|---|---:|---|\n| writing-system | 书写系统 | term | 3 | 语言的发端 3 |\n"
                   f"{st.AUTO_CLOSE}\n"}
    st.topics = lambda: [one]
    ok, msg = st.check()
    st.topics = keep_topics
    good = (not ok) and "门槛" in msg
    print(f"[{'PASS' if good else 'FAIL'}] 门禁负例：单 KU 分节不成主题")
    if not good:
        failures += 1
        print("       ", ok, msg)

    # ── 管道覆盖：手册九层的落地台账（补齐一层就必须改基线，不许静默变绿）──
    code, out = run_any(PIPELINE + ["--json"])
    try:
        pj = json.loads(out[out.index("{"):])
    except Exception:  # noqa: BLE001
        pj = {}
    layers = pj.get("layers", [])
    ids = [l.get("id") for l in layers]
    all_items = [i for l in layers for i in l.get("items", [])]
    good = ids == ["L1", "L2", "L3", "L4", "L5", "L6", "L7", "L8", "L9", "G"] and len(all_items) == 32
    print(f"[{'PASS' if good else 'FAIL'}] 覆盖：九层齐备、32 项物证（{len(layers)} 层 / {len(all_items)} 项）")
    if not good:
        failures += 1
        print("       ", ids, len(all_items))

    have = sum(1 for i in all_items if i.get("ok"))
    good = have == 32
    print(f"[{'PASS' if good else 'FAIL'}] 覆盖：当前基线 32/32 具备（补齐后请同步改此基线）")
    if not good:
        failures += 1
        print("       ", have, [i["id"] for i in all_items if not i.get("ok")])

    # 结构层（L8）反过来锁：现在必须真的建起来，而且不许是空壳。
    # 三条同时成立才算数：① structure 四层目录在；② 主题成员能被重算（不是手写名单）；
    # ③ 休眠的层写了苏醒条件（空目录不算休眠）。
    l8 = next((l for l in layers if l["id"] == "L8"), {})
    l8_items = {i["id"]: i.get("ok") for i in l8.get("items", [])}
    base = ROOT / "03-knowledge" / "structure"
    dorm_ok = all((base / d / "_dormant.yml").is_file()
                  for d in ("themes", "dimensions", "domains"))
    good = (l8_items.get("L8.1") is True and l8_items.get("L8.3") is True
            and base.is_dir() and dorm_ok and st.check()[0])
    print(f"[{'PASS' if good else 'FAIL'}] 覆盖：L8 已建且非空壳（四层目录 / 成员可重算 / 休眠有苏醒条件）")
    if not good:
        failures += 1
        print("       ", l8_items, dorm_ok, st.check())

    # 有缺项时 --strict 必须非零；无缺项时必须为零 —— 两个方向都要锁，
    # 否则「永远退 1」也能骗过上面那条
    code, out = run_any(PIPELINE + ["--strict"])
    good = code == 0 and "缺 0 项" in out
    print(f"[{'PASS' if good else 'FAIL'}] 覆盖：--strict 无缺项返回 0")
    if not good:
        failures += 1
        print("       exit=", code)

    # 防止「补了几项忘了改结论」：审计报告里的数字必须与实跑一致
    text = GAP_AUDIT.read_text(encoding="utf-8") if GAP_AUDIT.is_file() else ""
    claimed = None
    for line in text.splitlines():
        if "项物证，具备" in line:
            digits = [int(s) for s in re.findall(r"\d+", line)]
            if len(digits) >= 2:
                claimed = (digits[0], digits[1])
            break
    good = claimed == (32, have)
    print(f"[{'PASS' if good else 'FAIL'}] 覆盖：审计报告数字与实跑一致（报告 {claimed} / 实跑 (32, {have})）")
    if not good:
        failures += 1
        print("       ", "请更新 04-runtime/pipeline-gap-audit.md")

    # ── 单卡竖井：L4 证据 → L5 判读 → L6 状态 → L7 关系 → L9 派生 ──
    code, out = run_any(STATUSS)
    good = code == 0 and "差异 0" in out
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：状态派生与卡上一致（差异 0）")
    if not good:
        failures += 1
        print("       ", out[-300:])

    code, out = run_any(INDEXS + ["--check"])
    good = code == 0 and "过期 0" in out
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：索引/关系/图谱均未过期")
    if not good:
        failures += 1
        print("       ", out[-300:])

    # 数字不再写死：改验「脚本报的数 == 磁盘上的实数」。
    # 这样每建一批不会因为基线变化而误报，但统计与磁盘脱节（或删了证据）会立刻暴露。
    code, out = run_any(PIPECHK)
    m_ev = re.search(r"证据 (\d+) 行", out)
    m_cl = re.search(r"陈述 (\d+) 条", out)
    real_ev = sum(
        len([l for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("| evd-")])
        for p in (ROOT / "03-knowledge" / "evidence").glob("*/*.md")
    )
    real_cl = sum(
        len([l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()])
        for p in (ROOT / "03-knowledge" / "evidence").glob("*/*.claims.jsonl")
    )
    good = (code == 0 and "机械错误 0 项" in out and m_ev is not None and m_cl is not None
            and int(m_ev.group(1)) == real_ev and int(m_cl.group(1)) == real_cl)
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：统一检查 0 错误，行数自洽（{real_ev} 证据 / {real_cl} 陈述）")
    if not good:
        failures += 1
        print("       ", out[-500:])

    # 引文逐字回查：全库唯一能发现「编造引文」的检查，必须常绿。
    # 它同时是外部复核方独立验证据层的入口，所以不能只在我这边跑。
    code_q, out_q = run_any(QUOTES + ["--strict"])
    good = code_q == 0 and "0 个问题" in out_q
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：引文逐字回查 0 问题")
    if not good:
        failures += 1
        print("       ", out_q[-500:])

    # --semantic 是严格模式：要求每条陈述 supported。
    # 本系统采用「无据不写」：原文未给的值一律「未核对」，不建 unverifiable 陈述占位，
    # 故 --semantic 应 0 条失败。
    code, out = run_any(PIPECHK + ["--semantic"])
    expect_unsupported = set()
    flagged = {c.strip().split(":")[0] for c in re.findall(r"✗ (clm-[\w-]+):", out)}
    good = code == 0 and flagged == expect_unsupported
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：--semantic 0 条失败（无据不写，{sorted(flagged)}）")
    if not good:
        failures += 1
        print("       ", "期望", sorted(expect_unsupported), "实得", sorted(flagged))
        print("       ", out[-300:])

    code, out = run_any(MIGRATE + ["--check"])
    good = code == 0 and "待迁 0" in out
    print(f"[{'PASS' if good else 'FAIL'}] 竖井：来源引用迁移已收敛（待迁 0）")
    if not good:
        failures += 1
        print("       ", out[-300:])

    # ── 分类账：逐对象可查，且必须能从磁盘重算（手改账本必被抓）──
    code, out = run_any(LEDGER + ["--check"])
    good = code == 0
    print(f"[{'PASS' if good else 'FAIL'}] 账本：与磁盘一致（python scripts/ledger.py --check）")
    if not good:
        failures += 1
        print("       ", out[-300:])

    code, out = run_any(LEDGER + ["--json"])
    try:
        ledger_data = json.loads(out[out.index("{"):])
    except Exception:  # noqa: BLE001
        ledger_data = {}
    counts = (ledger_data.get("meta") or {}).get("counts") or {}
    # 准入判定与对象总数是硬的：变了就是有人动了判定标准或删了对象。
    # 12 章合计（第5章已补齐）：判定标准未变，只是语料扩充。
    want = {"total": 2647, "admit": 685, "pending": 70, "reject": 1892, "gap": 57}
    # 已建卡数只设下界。原先写死快照数字（曾为 9 / 32），每建一批就要改一次测试，
    # 改到后面这条断言只剩形式意义。下界同样能拦住「误删卡」与「准入倒退」，
    # 又不会因为正常建卡而变红；上限由 admit 本身约束（已建 + 待建 == admit）。
    floor = {"admit_with_card": 685}
    good = (all(counts.get(k) == v for k, v in want.items())
            and all(counts.get(k, -1) >= v for k, v in floor.items())
            and counts.get("admit_with_card", 0) + counts.get("admit_without_card", 0)
            == counts.get("admit", -1))
    print(f"[{'PASS' if good else 'FAIL'}] 账本：2647 对象 / 685 admit / "
          f"已建 {counts.get('admit_with_card')}（下界 685）/ 待建 {counts.get('admit_without_card')}")
    if not good:
        failures += 1
        print("       ", {k: counts.get(k) for k in list(want) + list(floor)})

    # 账本的 status 必须等于卡上 evidence_status：两处说法不一致就是有人手改过一边
    mismatch = []
    for o in ledger_data.get("objects") or []:
        if not o.get("card"):
            continue
        fm = yaml.safe_load((ROOT / o["card"]).read_text(encoding="utf-8").split("---")[1]) or {}
        if o.get("status") != fm.get("evidence_status"):
            mismatch.append(o["name"])
    good = not mismatch
    print(f"[{'PASS' if good else 'FAIL'}] 账本：status 与卡上一致（{mismatch or '一致'}）")
    if not good:
        failures += 1

    # ── 判读分卡：全局三件套不许复活，一卡一份（拆回去就又会互相覆盖）──
    evdir = ROOT / "03-knowledge" / "evidence"
    ghosts = [n for n in ("_review.yml", "_claim_reviews.jsonl", "_support_bundles.yml")
              if (evdir / n).exists()]
    good = not ghosts
    print(f"[{'PASS' if good else 'FAIL'}] 分卡：旧的全局判读文件已不存在（{ghosts or '确认'}）")
    if not good:
        failures += 1

    n_rev = len(list(evdir.glob("*/*.review.yml")))
    n_ev = len(list(evdir.glob("*/*.md")))
    good = n_rev == n_ev and n_rev >= 5
    print(f"[{'PASS' if good else 'FAIL'}] 分卡：有证据表的卡 {n_ev} 张，就有 {n_rev} 份行级判读")
    if not good:
        failures += 1

    # 关系判读仍是全局，正因为全局，重复 edge_id 必须被拦
    code, out = run_any(INDEXS + ["--check"])
    good = code == 0 and "重复" not in out
    print(f"[{'PASS' if good else 'FAIL'}] 分卡：关系判读无重复 edge_id")
    if not good:
        failures += 1

    # 匹配不许凑：每个对象要么命中一张真卡，要么 matched_by=none 且无卡
    bad_match = [o["name"] for o in ledger_data.get("objects") or []
                 if bool(o.get("card")) != (o.get("matched_by") != "none") ]
    good = not bad_match
    print(f"[{'PASS' if good else 'FAIL'}] 账本：有卡必有匹配依据（{bad_match or '一致'}）")
    if not good:
        failures += 1

    # 负例：违禁谓词必须被卡片体检拦下（手册 §7.1）
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "bad-card.md"
        bad.write_text(
            "---\ntitle: 测试卡\nname_en: test\ntype: person\n"
            "sources:\n  - citation: x\n    location: L1\n    doc_id: ch01-prehistory\n"
            "source_count: 1\ncreated: 2026-01-01\nupdated: 2026-01-01\nconfidence: low\n"
            "consensus: tentative\nlast_verified: 2026-01-01\nreview_due: 2027-01-01\nversion: 1\n"
            "relations:\n  - relation_type: associated_with\n    target: ../places/x.md\n"
            "    target_type: place\n---\n\n正文\n",
            encoding="utf-8")
        code, out = run_any(CHECKCARD + [str(bad)])
    good = code == 1 and "associated_with" in out and "未列入" in out
    print(f"[{'PASS' if good else 'FAIL'}] 负例：泛关联 associated_with 被谓词表拦下")
    if not good:
        failures += 1
        print("       ", out[-300:])

    # 负例：一张卡 frontmatter 坏掉，三个扫卡脚本都必须「报出文件名」而不是抛 traceback。
    # 这条是补出来的：曾经把 name_en 的英文冒号漏了引号，ledger / 覆盖 / 索引一起崩，
    # 报错里只有 YAML 片段、没有文件名，结果 14 项检查同时误报，看起来像整库被清空。
    victim = ROOT / "03-knowledge" / "units" / "publications" / "the-visual-arts-a-history.md"
    if victim.is_file():
        original = victim.read_text(encoding="utf-8")
        broken = original.replace('name_en: "The Visual Arts: A History"',
                                  "name_en: The Visual Arts: A History", 1)
        try:
            assert broken != original
            victim.write_text(broken, encoding="utf-8")
            results = {}
            for script in ("ledger.py --check", "pipeline_check.py", "index.py"):
                args = script.split()
                c, o = run_any([sys.executable, str(ROOT / "scripts" / args[0])] + args[1:])
                results[args[0]] = (c, o)
        finally:
            victim.write_text(original, encoding="utf-8")
        good = all(c != 0 and ("frontmatter" in o and "the-visual-arts-a-history" in o
                              and "Traceback" not in o)
                   for c, o in results.values())
        print(f"[{'PASS' if good else 'FAIL'}] 负例：坏 card frontmatter 三脚本均报文件名且不抛栈")
        if not good:
            failures += 1
            print("       ", {k: (c, o[-160:]) for k, (c, o) in results.items()})
    else:
        print("[SKIP] 负例：坏 card frontmatter（找不到受测文件）")

    # 负例：引文改一个字就必须查不到（「逐字」不是「大致对」）
    spec = __import__("importlib.util", fromlist=["util"]).spec_from_file_location(
        "cp", ROOT / "scripts" / "check_pipeline.py")
    cp = __import__("importlib.util", fromlist=["util"]).module_from_spec(spec)
    spec.loader.exec_module(cp)
    src = (ROOT / "02-sources" / "ch01-prehistory" / "ch01-prehistory.md").read_text(encoding="utf-8")
    block = cp.span_lines(src, "L79") or ""
    good = ("现存最古老完好的弓" in block) and ("现存最古老且完好的弓" not in block)
    print(f"[{'PASS' if good else 'FAIL'}] 负例：引文改动一字即不通过（逐字反查有效）")
    if not good:
        failures += 1

    # ── 分批建卡：42 个对象 7 批，与 ledger 待建集合互等（不重不漏）──
    code, out = run_any(BATCH + ["--check"])
    good = code == 0 and "42 个对象 / 7 批" in out
    print(f"[{'PASS' if good else 'FAIL'}] 分批：42 对象 / 7 批，与 ledger 待建集合互等")
    if not good:
        failures += 1
        print("       ", out[:400])

    # 批次合计数必须等于 ledger 的 admit_without_card，不许两处各算各的
    plan = yaml.safe_load((ROOT / "01-domain" / "batch-plan.yml").read_text(encoding="utf-8"))
    lg = yaml.safe_load((ROOT / "03-knowledge" / "ledger.yml").read_text(encoding="utf-8"))
    # 批次合计数必须等于 ledger 的 admit_without_card，不许两处各算各的。
    # 已完成批次的对象仍在计划里（计划是全集），所以只能拿「未完成批次之和」去对 ledger 待建。
    n_plan = sum(len(b["objects"]) for b in plan["batches"])
    n_open = sum(len(b["objects"]) for b in plan["batches"]
                 if (b.get("status") or "").strip() != "done")
    n_ledger = lg["meta"]["counts"]["admit_without_card"]
    good = n_open == n_ledger and n_plan == 42
    print(f"[{'PASS' if good else 'FAIL'}] 分批：计划 {n_plan} 对象，未完成批 {n_open} = ledger 待建 {n_ledger}")
    if not good:
        failures += 1

    # 提示词必须能整段复制：不许带代码围栏，否则粘贴过去会把围栏一起带进去
    prompts = sorted((ROOT / "05-handoff" / "batches").glob("*.md"))
    fenced = [p.name for p in prompts if "```" in p.read_text(encoding="utf-8")]
    good = bool(prompts) and not fenced
    print(f"[{'PASS' if good else 'FAIL'}] 分批：提示词 {len(prompts)} 份，无代码围栏（{fenced or '确认'}）")
    if not good:
        failures += 1

    # 每份提示词都得写清本批对象，否则对方模型拿到手不知道建哪几张
    hollow = [p.name for p in prompts
              if not any(s in p.read_text(encoding="utf-8") for s in ("slug", "本批"))]
    good = not hollow
    print(f"[{'PASS' if good else 'FAIL'}] 分批：每份提示词都点了本批对象（{hollow or '确认'}）")
    if not good:
        failures += 1

    # ── 图谱页：可视化是派生物，必须能从库重算，且不许自带一套数据 ──
    ex = ROOT / "06-viz" / "knowledge-graph.html"
    gd = ROOT / "06-viz" / "_graph_data.json"
    if not ex.is_file() or not gd.is_file():
        print("[FAIL] 图谱页：knowledge-graph.html 或 _graph_data.json 缺失，跑 scripts/build_explorer.py")
        failures += 1
    else:
        import json as _json
        html = ex.read_text(encoding="utf-8")
        data = _json.loads(gd.read_text(encoding="utf-8"))
        # 卡数必须等于 unit 卡数：拿别的数据源渲图，图就不再是库的样子
        n_cards = len(list((ROOT / "03-knowledge" / "units").glob("*/*.md")))
        good = data["stats"]["cards"] == n_cards and '"stats":' in html.replace(" ", "")
        print(f"[{'PASS' if good else 'FAIL'}] 图谱页：内联数据与卡数一致（{n_cards} 张）")
        if not good:
            failures += 1
        # 语义边只许来自关系判读，不许出现卡头里有、门禁里没有的边
        rel = _json.loads((ROOT / "03-knowledge" / "relations.json").read_text(encoding="utf-8"))
        good = data["stats"]["semantic_edges"] == rel["count"]
        print(f"[{'PASS' if good else 'FAIL'}] 图谱页：语义边数取自 relations.json（{rel['count']} 条）")
        if not good:
            failures += 1
        # 归属边只许来自结构层 members:auto，不许页面自己编归属
        claimed = sum(1 for n in data["nodes"] if n["type"] != "topic" and n.get("topics"))
        good = data["stats"]["structure_edges"] == claimed
        print(f"[{'PASS' if good else 'FAIL'}] 图谱页：归属边取自结构层成员表（{claimed} 条）")
        if not good:
            failures += 1
        # 主题归属必须标成编目推断，否则读者会把导航当断言
        good = "不代表原文断言" in html and "主题归属" in html
        print(f"[{'PASS' if good else 'FAIL'}] 图谱页：主题归属已标注为编目推断（非原文断言）")
        if not good:
            failures += 1

    print()
    print("全部通过" if failures == 0 else f"{failures} 项失败")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
