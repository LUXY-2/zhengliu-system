# 证据表：旧石器时代（palaeolithic）

- ku_id：`palaeolithic`（`03-knowledge/units/terms/palaeolithic.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`）
- 说明：本卡材料全部落在 L83，另借 L96 一句作边界。L83 是三句连排：第一句给三分结构，第二句给三个年代，第三句给限定。**本卡只取与旧石器有关的那一个分号片段**，不整句复制（整句同时被三张卡需要，复制四次即一证四用）。
- 年代的寄存：term 契约没有「所指年代」字段，`proposed_period` 是概念形成期而非时期跨度，故年代并入 `definition` 的限定语，证据行 field 也记 `definition`。此缺口已在 B2 交回第 8 项登记。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-palaeolithic-001 | palaeolithic | definition | ch01-prehistory | L83 | 旧石器时代从200万年前一直延伸到公元前10000年 | source_claim | book_design-history-zh | — |
| evd-palaeolithic-002 | palaeolithic | narrower_terms | ch01-prehistory | L83 | 而旧石器时代又分为早期、中期和晚期 | source_claim | book_design-history-zh | — |
| evd-palaeolithic-003 | palaeolithic | broader_terms | ch01-prehistory | L83 | 学者们将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 | source_claim | book_design-history-zh | — |
| evd-palaeolithic-004 | palaeolithic | characteristics | ch01-prehistory | L96 | 然而，第一个定居社会并不是出现在此时期内，原因是在旧石器时代晚期就已经存在一些分散的定居者。 | source_claim | book_design-history-zh | — |
| evd-palaeolithic-005 | palaeolithic | scope_note | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间，各个地区的社会和科技特点各不相同。 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| term_original / term_original_language | 未核对 | 原文只给中文，未给 Palaeolithic 括注 |
| academic_translation_status | 未核对 | 原文未议译名 |
| domain | 未核对 | 原文未给学科归属 |
| proposed_by | 未核对 | 原文只作「学者们」，未具名。**不许填托姆森**——他总结的是石／青铜／铁三个时代，不是旧／中／新三分 |
| proposed_period | 未核对 | 同上；且此字段是概念形成期，装不下年代跨度 |
| related_terms | 未核对 | 与本时期并列的中石器、新石器已进 `narrower_terms` 的同一层级，不另立邻近概念 |
| examples | 未核对 | 原文未把任何工具群明说为旧石器时代的实例 |
| applications | 未核对 | 原文未给使用场景 |
| theoretical_lineage | 未核对 | 原文未给谱系 |
| critiques | 未核对 | 原文未给具名批评 |
| historical_context | 未核对 | 原文未给该术语的形成语境 |
| reading_method | 未核对 | 属本系统产出，写在正文「必须注意」 |
| source_interpretation | 未核对 | 原文对本时期无额外解释，只给年代与分段 |
