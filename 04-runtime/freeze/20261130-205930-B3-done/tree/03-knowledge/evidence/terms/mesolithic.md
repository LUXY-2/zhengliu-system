# 证据表：中石器时代（mesolithic）

- ku_id：`mesolithic`（`03-knowledge/units/terms/mesolithic.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`）
- 说明：**这是本批最短的一张证据表，只有三行，而且它是对的。** 原文对中石器时代只给了一个年代区间，别的一个字没有。把「过渡期」「细石器」「狩猎采集为主」写进来，都是拿考古学常识冒充原文。
- 另外两处提到本时期的句子为何不取：
  - L98「在中欧，扁斧从中石器时代后期一直被使用」——主语是扁斧，本时期只是时间状语，判 context_only 也撑不起任何字段，故不入表。
  - L110「与中石器时代和新石器时代紧密相关的陶器历史比之前想象的还要悠久」——主语是陶器，同上。
  两句都写在卡正文「必须注意」，说明「原文提过，但没给本时期任何属性」。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-mesolithic-001 | mesolithic | definition | ch01-prehistory | L83 | 中石器时代是从公元前10000年到公元前7000年 | source_claim | book_design-history-zh | — |
| evd-mesolithic-002 | mesolithic | broader_terms | ch01-prehistory | L83 | 学者们将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 | source_claim | book_design-history-zh | — |
| evd-mesolithic-003 | mesolithic | scope_note | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间，各个地区的社会和科技特点各不相同。 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| term_original / term_original_language | 未核对 | 原文未给 Mesolithic 括注 |
| academic_translation_status | 未核对 | 原文未议译名 |
| domain | 未核对 | 原文未给学科归属 |
| characteristics | 未核对 | **原文对本时期没有任何特征描述**。L98 与 L110 提到本时期，主语分别是扁斧与陶器 |
| proposed_by / proposed_period | 未核对 | 原文只作「学者们」，未具名 |
| narrower_terms | 未核对 | 原文未再分本时期 |
| related_terms | 未核对 | 并列的旧石器、新石器已在 `broader_terms` 的同句里，不另立邻近概念 |
| distinctions | 未核对 | 原文未给本时期与其他时期的区别 |
| examples | 未核对 | 原文未给实例 |
| applications | 未核对 | 原文未给使用场景 |
| theoretical_lineage | 未核对 | 原文未给谱系 |
| critiques | 未核对 | 原文未给具名批评 |
| historical_context | 未核对 | 原文未给形成语境 |
| reading_method | 未核对 | 属本系统产出，写在正文「必须注意」 |
| source_interpretation | 未核对 | 原文对本时期无解释 |
