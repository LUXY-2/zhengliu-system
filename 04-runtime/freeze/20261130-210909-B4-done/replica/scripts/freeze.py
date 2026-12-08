#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""交叉复核隔离：冻结不可变基线 + 生成干净复现根。

为什么需要它
------------
两个模型同时改同一棵目录，冲突一定发生，而且事后无法证明谁改了什么。
本脚本把「不冲突」变成文件系统层面的事实，而不是一句口头约定：

  1) tree/     全量只读快照，附 sha256 清单。复核方拿到的东西从此不可变，
               主库这边后续怎么改都污染不到它。
  2) replica/  干净复现根。01-domain / 02-sources / scripts / tests / intake 齐全，
               03-knowledge 里的卡片与判读全部为空。复核方从零重建，写也只写这里。
  3) verify    清单校验。tree 被改一个字节就能检出；不是靠自觉。
  4) status    主库与冻结树的漂移。主库改了哪些文件一目了然。

用法
----
  python scripts/freeze.py --snapshot B3-done        # 建立冻结基线与复现根
  python scripts/freeze.py --list                    # 列出所有冻结基线
  python scripts/freeze.py --verify <FREEZE_ID>      # 校验 tree 是否被动过
  python scripts/freeze.py --status <FREEZE_ID>      # 主库相对基线漂移了哪些文件
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FREEZE = ROOT / "04-runtime" / "freeze"

TYPES = ["terms", "places", "persons", "works", "publications",
         "procedures", "institutions", "events"]

# 不进快照的目录名（任意层级同名即跳过）
SKIP_DIRNAMES = {"__pycache__", ".git", ".tmp-test", ".pytest_cache", ".idea"}

# 复现根保留的顶层目录
REPLICA_KEEP = ["01-domain", "02-sources", "scripts", "tests"]


def should_skip(rel: Path) -> bool:
    parts = rel.parts
    if not parts:
        return False
    # 冻结目录自身不能进快照，否则递归
    if parts[0] == "04-runtime" and len(parts) >= 2 and parts[1] == "freeze":
        return True
    if any(p in SKIP_DIRNAMES for p in parts):
        return True
    return rel.suffix == ".pyc"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _force_rmtree(path: Path) -> None:
    """Windows 上只读文件会让 rmtree 抛 PermissionError，先去掉只读位。"""
    if not path.exists():
        return

    def _onexc(func, p, exc):
        try:
            os.chmod(p, stat.S_IWRITE | stat.S_IREAD)
            func(p)
        except Exception:
            pass

    shutil.rmtree(path, onexc=_onexc)


def _ignore_cb(dirpath, names):
    """按项目根相对路径判断，而不是仅按目录名——这样 04-runtime/freeze 能被精确排除。"""
    out = set()
    for n in names:
        if n in SKIP_DIRNAMES or n.endswith(".pyc"):
            out.add(n)
            continue
        try:
            rel = (Path(dirpath) / n).relative_to(ROOT)
        except ValueError:
            continue
        if should_skip(rel):
            out.add(n)
    return out


def scan(base: Path) -> dict:
    """返回 {相对路径: sha256}，相对路径统一用 / 分隔。"""
    out = {}
    for p in sorted(base.rglob("*")):
        if p.is_dir():
            continue
        rel = p.relative_to(base)
        if should_skip(rel):
            continue
        out[rel.as_posix()] = sha256_file(p)
    return out


def write_manifest(path: Path, man: dict) -> None:
    lines = [f"{v}  {k}" for k, v in sorted(man.items(), key=lambda kv: kv[0])]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_manifest(path: Path) -> dict:
    man = {}
    if not path.exists():
        return man
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        h, _, rel = ln.partition("  ")
        man[rel.strip()] = h.strip()
    return man


def stats(base: Path) -> dict:
    kn = base / "03-knowledge"
    units = kn / "units"
    ev = kn / "evidence"
    cards = sorted(units.glob("*/*.md")) if units.exists() else []
    tables = sorted(ev.glob("*/*.md")) if ev.exists() else []
    claims = sorted(ev.glob("*/*.claims.jsonl")) if ev.exists() else []
    n_claims = 0
    for f in claims:
        n_claims += len([l for l in f.read_text(encoding="utf-8").splitlines() if l.strip()])
    rr = ev / "_relation_reviews.jsonl"
    n_edge = len([l for l in rr.read_text(encoding="utf-8").splitlines() if l.strip()]) if rr.exists() else 0
    return {
        "cards": len(cards),
        "evidence_tables": len(tables),
        "claim_files": len(claims),
        "claims": n_claims,
        "edges": n_edge,
    }


# --------------------------------------------------------------------------
# snapshot
# --------------------------------------------------------------------------

def build_replica(tree: Path, replica: Path) -> None:
    replica.mkdir(parents=True)
    for name in REPLICA_KEEP:
        src = tree / name
        if not src.exists():
            continue
        shutil.copytree(src, replica / name,
                        ignore=shutil.ignore_patterns(*SKIP_DIRNAMES, "*.pyc"))
    readme = tree / "README.md"
    if readme.exists():
        shutil.copy2(readme, replica / "README.md")
    # 03-knowledge 只给输入（intake）与空骨架，不给任何卡片、判读、台账、索引
    kn = replica / "03-knowledge"
    intake = tree / "03-knowledge" / "intake"
    if intake.exists():
        shutil.copytree(intake, kn / "intake")
    for t in TYPES:
        (kn / "units" / t).mkdir(parents=True, exist_ok=True)
    (kn / "evidence").mkdir(parents=True, exist_ok=True)


REPLICA_README = """复现根（replica）——你可以随便写，写坏了也不影响主库
=====================================================

这个目录是从冻结基线里剥出来的干净起点：
  · 01-domain / 02-sources / scripts / tests / intake 齐全，是规矩与材料
  · 03-knowledge/units/*/  全部为空（8 个类型目录）
  · 03-knowledge/evidence/ 全部为空
  · 没有 ledger.yml / _index.json / relations.json / graph.* —— 那是产物，不是输入

启动顺序（第一次进来必须先做这三步）：
  python scripts/ledger.py          # 从 intake/ch01.cases.jsonl 重建 79 对象台账
  python scripts/index.py           # 建立空索引，之后每建完一批都要重跑
  python scripts/batch.py --check   # 此时应显示 42 个待建、0 已建

写在哪：
  卡片     03-knowledge/units/<类型复数>/<slug>.md
  证据表   03-knowledge/evidence/<类型复数>/<slug>.md
  判读     03-knowledge/evidence/<类型复数>/<slug>.review.yml / .claims.jsonl / .bundles.yml

绝对不要做的三件事：
  1. 不要往 ../tree/ 写任何东西（那是冻结基线，只读，改了 verify 会报错）
  2. 不要往绝对路径 D:/WorkBuddy1/2026-11-30-17-05-29/my-agent/ 写任何东西
  3. 不要为了让 pipeline_check 的数字好看而伪造物证文件（graph.html / _index.json 等）

你交回的是：逐卡状态表 + 与基线 tree/ 的逐文件差异清单 + 你判为错误的条目及依据。
"""


def cmd_snapshot(label: str, with_replica: bool, quiet: bool) -> int:
    if not label or "/" in label or "\\" in label:
        print("label 只能含字母数字与连字符", file=sys.stderr)
        return 2
    ts = time.strftime("%Y%m%d-%H%M%S")
    fid = f"{ts}-{label}"
    dst = FREEZE / fid
    if dst.exists():
        print(f"已存在：{dst}", file=sys.stderr)
        return 2

    # 在同一块盘上先复制到暂存目录，再 rename 进 dst。
    # 不能用系统临时目录：跨盘 move 会退化成复制+删除，遇只读文件即失败。
    dst.mkdir(parents=True)
    staging = FREEZE / f".staging-{ts}"
    if staging.exists():
        _force_rmtree(staging)
    staging.mkdir(parents=True)
    tmp_tree = staging / "tree"
    try:
        shutil.copytree(ROOT, tmp_tree, ignore=_ignore_cb,
                        ignore_dangling_symlinks=True)
        shutil.move(str(tmp_tree), str(dst / "tree"))
    except Exception:
        _force_rmtree(dst)
        raise
    finally:
        _force_rmtree(staging)

    tree = dst / "tree"
    man = scan(tree)
    write_manifest(dst / "tree.manifest.sha256", man)
    total_bytes = sum((tree / rel).stat().st_size for rel in man)

    rep_meta = {"built": False}
    if with_replica:
        replica = dst / "replica"
        build_replica(tree, replica)
        (replica / "README-复现根.txt").write_text(REPLICA_README, encoding="utf-8")
        rep_meta = {
            "built": True,
            "path": str(replica),
            "stats_at_birth": stats(replica),
        }

    meta = {
        "freeze_id": fid,
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source_root": str(ROOT),
        "files": len(man),
        "bytes": total_bytes,
        "stats": stats(tree),
        "replica": rep_meta,
        "excluded_from_tree": sorted(SKIP_DIRNAMES) + ["*.pyc", "04-runtime/freeze"],
        "not_copied_to_replica": [
            "03-knowledge/units/**（全部卡片）",
            "03-knowledge/evidence/**（全部证据表与判读）",
            "03-knowledge/ledger.yml",
            "03-knowledge/units/_index.json",
            "03-knowledge/relations.json",
            "03-knowledge/graph.json",
            "03-knowledge/graph.html",
            "03-knowledge/drafts/**（外来体系样本，非第1章对象）",
            "05-handoff/**（提示词与批次文档，由使用者另行提供）",
        ],
    }
    (dst / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not quiet:
        print(f"冻结完成 {fid}")
        print(f"  文件 {len(man)}  体积 {total_bytes/1024:.0f} KB")
        s = meta["stats"]
        print(f"  基线内容：卡 {s['cards']} / 证据表 {s['evidence_tables']} / "
              f"陈述 {s['claims']} / 边 {s['edges']}")
        if rep_meta["built"]:
            print(f"  复现根：replica/ （卡 0，待建 42）")
        print(f"  校验命令：python scripts/freeze.py --verify {fid}")
    else:
        print(fid)
    return 0


# --------------------------------------------------------------------------
# verify / status / list
# --------------------------------------------------------------------------

def resolve(fid: str) -> Path:
    d = FREEZE / fid
    if d.exists():
        return d
    cands = sorted([p for p in FREEZE.glob(f"*-{fid}") if p.is_dir()]) if FREEZE.exists() else []
    if len(cands) == 1:
        return cands[0]
    if len(cands) > 1:
        raise SystemExit(f"fid 有歧义：{[c.name for c in cands]}")
    raise SystemExit(f"找不到冻结基线：{fid}")


def cmd_verify(fid: str) -> int:
    d = resolve(fid)
    tree = d / "tree"
    man = read_manifest(d / "tree.manifest.sha256")
    if not man:
        print("清单缺失或为空", file=sys.stderr)
        return 2
    now = scan(tree)
    changed = [k for k in man if k in now and now[k] != man[k]]
    missing = [k for k in man if k not in now]
    added = [k for k in now if k not in man]
    ok = not (changed or missing or added)
    print(f"{'通过' if ok else '不通过'}  {d.name}")
    print(f"  清单 {len(man)} 项 / 当前 {len(now)} 项")
    if changed:
        print(f"  内容被改 {len(changed)}：")
        for k in changed[:10]:
            print(f"    ~ {k}")
    if missing:
        print(f"  被删 {len(missing)}：")
        for k in missing[:10]:
            print(f"    - {k}")
    if added:
        print(f"  被新增 {len(added)}：")
        for k in added[:10]:
            print(f"    + {k}")
    return 0 if ok else 1


def cmd_status(fid: str, limit: int) -> int:
    d = resolve(fid)
    man = read_manifest(d / "tree.manifest.sha256")
    now = scan(ROOT)
    changed = [k for k in man if k in now and now[k] != man[k]]
    missing = [k for k in man if k not in now]
    added = [k for k in now if k not in man]
    drift = len(changed) + len(missing) + len(added)
    print(f"{d.name}  →  主库漂移 {drift} 处")
    print(f"  基线 {len(man)} 项 / 主库当前 {len(now)} 项")
    if not drift:
        print("  一字未动。复核方手里的 tree/ 与主库完全一致。")
        return 0
    if changed:
        print(f"  改动 {len(changed)}：")
        for k in changed[:limit]:
            print(f"    ~ {k}")
    if added:
        print(f"  新增 {len(added)}：")
        for k in added[:limit]:
            print(f"    + {k}")
    if missing:
        print(f"  删除 {len(missing)}：")
        for k in missing[:limit]:
            print(f"    - {k}")
    return 0


def cmd_list() -> int:
    if not FREEZE.exists():
        print("尚无冻结基线")
        return 0
    rows = sorted([p for p in FREEZE.iterdir() if p.is_dir()])
    if not rows:
        print("尚无冻结基线")
        return 0
    print(f"{'FREEZE_ID':42}{'文件':>6}{'卡':>5}{'陈述':>6}{'复现根':>7}")
    for p in rows:
        mp = p / "meta.json"
        if not mp.exists():
            print(f"{p.name:42}{'?':>6}")
            continue
        m = json.loads(mp.read_text(encoding="utf-8"))
        s = m.get("stats", {})
        rep = "有" if (m.get("replica") or {}).get("built") else "—"
        print(f"{p.name:42}{m.get('files',0):>6}{s.get('cards',0):>5}"
              f"{s.get('claims',0):>6}{rep:>7}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="交叉复核隔离：冻结基线 + 干净复现根")
    ap.add_argument("--snapshot", metavar="LABEL", help="建立冻结基线与复现根")
    ap.add_argument("--verify", metavar="FREEZE_ID", help="校验 tree 是否被动过")
    ap.add_argument("--status", metavar="FREEZE_ID", help="主库相对基线的漂移")
    ap.add_argument("--list", action="store_true", help="列出所有冻结基线")
    ap.add_argument("--no-replica", action="store_true", help="只做只读快照，不建复现根")
    ap.add_argument("--quiet", action="store_true", help="只输出 FREEZE_ID")
    ap.add_argument("--limit", type=int, default=20, help="status 每类最多列几项")
    a = ap.parse_args(argv)

    if a.list:
        return cmd_list()
    if a.snapshot:
        return cmd_snapshot(a.snapshot, not a.no_replica, a.quiet)
    if a.verify:
        return cmd_verify(a.verify)
    if a.status:
        return cmd_status(a.status, a.limit)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
