#!/usr/bin/env bash
set -o pipefail
export PYTHONUTF8=1
# 批量验收：逐章引文反查 + 判定自洽，然后跑全库闸门。
# 用法：bash scripts/accept_chapters.sh
cd "$(dirname "$0")/.." || exit 1

src_of() {
  case "$1" in
    ch04) echo ch04-medieval-islam ;;
    ch05) echo ch05-asia-africa-americas ;;
    ch06) echo ch06-renaissance-ottoman ;;
    ch07) echo ch07-cultural-encounters ;;
    ch08) echo ch08-industrial-revolution ;;
    ch09) echo ch09-exhibition-britain ;;
    ch10) echo ch10-arts-and-crafts ;;
    ch11) echo ch11-exhibition-elsewhere ;;
    ch12) echo ch12-art-nouveau ;;
    *) echo "未知章节 $1" >&2; return 1 ;;
  esac
}

for ch in ch04 ch05 ch06 ch07 ch08 ch09 ch10 ch11 ch12; do
  src=$(src_of "$ch") || exit 1
  echo "=== $ch 引文反查 ==="
  python scripts/verdicts.py "03-knowledge/intake/$ch.verdicts.yml" \
    --check-quotes "02-sources/$src/$src.md" | tail -1 || exit 1
  echo "=== $ch 判定自洽 ==="
  python scripts/classify.py --batch "03-knowledge/intake/$ch.cases.jsonl" > /dev/null || exit 1
  echo "  0 错误"
done

python scripts/status.py --write | tail -2 || exit 1
python scripts/index.py | tail -2 || exit 1
python scripts/check_pipeline.py | tail -3 || exit 1
python scripts/semantic_review.py --check | tail -2 || exit 1
python scripts/check_card.py --all --source-root . | tail -2 || exit 1
python scripts/structure.py --check | tail -2 || exit 1
python scripts/ledger.py --check | tail -2 || exit 1
python scripts/build_explorer.py | tail -2 || exit 1
python scripts/build_explorer.py --check | tail -2 || exit 1
python tests/run_tests.py 2>&1 | tail -6 || exit 1
