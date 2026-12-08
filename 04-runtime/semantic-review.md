# 语义审阅覆盖（G.2）

- 生成日期：2026-12-01
- 脚本：`scripts/semantic_review.py`
- 指纹口径：`sha256(ku_id | claim_text | 排序后的 evidence_ids)` 前 12 位

| 指标 | 值 |
|---|---:|
| 卡片 | 51 |
| 陈述 | 286 |
| 已审阅（有 reviewer + reviewed_at） | 286 |
| 判读过期（指纹不符） | 0 |
| 结论非 supported | 0 |
| 硬问题 | 0 |
| 提示（证据未被引用等） | 0 |

## 硬问题

无。每条陈述都有审阅结论，且结论仍然对应当前这条陈述。

## 逐卡覆盖

「已判字段 / 有据字段」两列不等，说明某些字段判了但没证住（unverified）—— 那是 L4 的问题，在此列出只为一眼看出哪张卡薄。

| 卡 | 陈述 | supported | 已判字段 | 有据字段 | 过期 | 审阅日期 | 状态 |
|---|---:|---:|---:|---:|---:|---|---|
| altamira | 6 | 6 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| arnhem-land | 8 | 8 | 8 | 8 | 0 | 2026-11-30 | source_backed |
| art-history | 5 | 5 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| auditorium-cave | 7 | 7 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| aurignac | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| biface | 5 | 5 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| christian-jurgensen-thomsen | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| christopher-stringer | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
| civilization | 5 | 5 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| composite-tool | 10 | 10 | 10 | 10 | 0 | 2026-11-30 | source_backed |
| cord-marked-decoration | 1 | 1 | 1 | 1 | 0 | 2026-11-30 | source_backed |
| daniel-wilson | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| design | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| el-castillo | 6 | 6 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| english-lake-district | 5 | 5 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| font-de-gaume | 4 | 4 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| ground-and-polished-stone-tools | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| history | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| history-of-the-world | 5 | 5 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| holmgaard-bow | 10 | 10 | 9 | 9 | 0 | 2026-11-30 | source_backed |
| hunan | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| langdale-pike | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| lascaux | 6 | 6 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| lascaux-cave-paintings | 8 | 8 | 8 | 8 | 0 | 2026-11-30 | source_backed |
| levallois-technique | 11 | 11 | 11 | 11 | 0 | 2026-12-01 | source_backed |
| lewis-mumford | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
| louis-leakey | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| marek-kohn | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
| melka-kunture | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| mesolithic | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| milford-wolpoff | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
| national-museum-of-denmark | 7 | 7 | 6 | 6 | 0 | 2026-12-01 | source_backed |
| neolithic | 13 | 13 | 8 | 8 | 0 | 2026-11-30 | source_backed |
| olary | 7 | 7 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| olduvai-gorge | 7 | 7 | 7 | 7 | 0 | 2026-11-30 | source_backed |
| out-of-africa | 9 | 9 | 8 | 8 | 0 | 2026-11-30 | source_backed |
| palaeolithic | 7 | 7 | 7 | 7 | 0 | 2026-11-30 | source_backed |
| pech-merle | 5 | 5 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| prehistoric | 3 | 3 | 3 | 3 | 0 | 2026-11-30 | source_backed |
| prehistory | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| sahara | 8 | 8 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| saint-acheul | 4 | 4 | 4 | 4 | 0 | 2026-11-30 | source_backed |
| steven-mithen | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
| stone-age | 11 | 11 | 10 | 10 | 0 | 2026-11-30 | source_backed |
| tassili-n-ajjer | 6 | 6 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| the-transformations-of-man | 7 | 7 | 5 | 5 | 0 | 2026-12-01 | source_backed |
| the-visual-arts-a-history | 6 | 6 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| three-age-system | 16 | 16 | 14 | 14 | 0 | 2026-12-01 | source_backed |
| vallon-pont-d-arc | 8 | 8 | 6 | 6 | 0 | 2026-11-30 | source_backed |
| world-history-a-new-perspective | 5 | 5 | 5 | 5 | 0 | 2026-11-30 | source_backed |
| writing-system | 2 | 2 | 2 | 2 | 0 | 2026-11-30 | source_backed |
