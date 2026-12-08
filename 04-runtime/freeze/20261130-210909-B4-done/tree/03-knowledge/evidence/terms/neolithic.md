# 证据表：新石器时代（neolithic）

- ku_id：`neolithic`（`03-knowledge/units/terms/neolithic.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`）
- 说明：六张时代词里唯一有真正定义句的一张——L96 首句直接说「它是从 A 到 B 的转换时期」，这是原文自己给的定义，不是归纳。但紧接着 L96 第二句就把这个定义收窄了（第一个定居社会不出现在此时期内），**两句必须一起读**，只写前一句会把新石器时代说成定居社会的起点，原文明确否认了这一点。
- 年代的寄存：term 契约无「所指年代」字段，年代并入 `definition` 的限定语（L83），证据行 field 也记 `definition`，与 L96 的定义句合成两条证据支撑同一字段。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-neolithic-001 | neolithic | definition | ch01-prehistory | L96 | 新石器时代非常重要，因为它是从狩猎和采集者的游牧群体到以耕作粮食、驯养动物和建造固定居所的定居社群的转换时期。 | source_claim | book_design-history-zh | — |
| evd-neolithic-002 | neolithic | definition | ch01-prehistory | L83 | 新石器时代为公元前7000年到公元前2300年 | source_claim | book_design-history-zh | — |
| evd-neolithic-003 | neolithic | characteristics | ch01-prehistory | L96 | 以耕作粮食、驯养动物和建造固定居所的定居社群 | basic_fact | book_design-history-zh | — |
| evd-neolithic-004 | neolithic | characteristics | ch01-prehistory | L98 | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光。 | basic_fact | book_design-history-zh | — |
| evd-neolithic-005 | neolithic | characteristics | ch01-prehistory | L100 | 在新石器时代末期，无论是用来敲击或捣碎的锤子状物品，抑或是狩猎所用的箭头等火石工具都很普遍 | basic_fact | book_design-history-zh | — |
| evd-neolithic-006 | neolithic | characteristics | ch01-prehistory | L110 | 在这个时期陶器也几乎是很普遍的，而各个文化的技艺、材料和装饰都各有不同。 | basic_fact | book_design-history-zh | — |
| evd-neolithic-007 | neolithic | historical_context | ch01-prehistory | L96 | 这种转变是人类历史上的一次重大变革。它为农业的诸多发展和生活方式的创新开辟了道路 | source_claim | book_design-history-zh | — |
| evd-neolithic-008 | neolithic | historical_context | ch01-prehistory | L96 | 这种生活方式也是后来城市空间组织的先例 | source_claim | book_design-history-zh | — |
| evd-neolithic-009 | neolithic | scope_note | ch01-prehistory | L96 | 然而，第一个定居社会并不是出现在此时期内，原因是在旧石器时代晚期就已经存在一些分散的定居者。 | source_claim | book_design-history-zh | — |
| evd-neolithic-010 | neolithic | scope_note | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间，各个地区的社会和科技特点各不相同。 | source_claim | book_design-history-zh | — |
| evd-neolithic-011 | neolithic | broader_terms | ch01-prehistory | L83 | 学者们将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 | source_claim | book_design-history-zh | — |
| evd-neolithic-012 | neolithic | related_terms | ch01-prehistory | L110 | 这表明与中石器时代和新石器时代紧密相关的陶器历史比之前想象的还要悠久 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| term_original / term_original_language | 未核对 | 原文未给 Neolithic 括注 |
| academic_translation_status | 未核对 | 原文未议译名 |
| domain | 未核对 | 原文未给学科归属 |
| proposed_by / proposed_period | 未核对 | 原文只作「学者们」，未具名 |
| narrower_terms | 未核对 | 原文未再分本时期 |
| examples | 未核对 | 原文未把任何一处遗址或器物群明说为「新石器时代的实例」。兰代尔派克只有图注年代（L89），正文未说它属新石器 |
| applications | 未核对 | 原文未给使用场景 |
| theoretical_lineage | 未核对 | 原文未给谱系 |
| critiques | 未核对 | 原文未给具名批评 |
| reading_method | 未核对 | 属本系统产出，写在正文「必须注意」 |
| source_interpretation | 未核对 | 原文对本时期的解释已全部落在 historical_context 两行 |

## 一处必须避开的错字

L98 有一句「新时期时代典型的扁斧是复合型工具」，「新时期」是「新石器」之误（同段前文两处均作「新石器时代」）。该句属扁斧（pending）与复合式工具（已建卡），**本卡不取**，故不涉及引文；但若日后取用，必须照录「新时期」并登记于 `batch-plan.yml` 的 known_source_errors 第 7 条。
