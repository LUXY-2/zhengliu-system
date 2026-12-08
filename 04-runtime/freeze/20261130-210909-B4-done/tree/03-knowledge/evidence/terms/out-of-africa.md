# 证据表：走出非洲（out-of-africa）

- ku_id：`out-of-africa`（`03-knowledge/units/terms/out-of-africa.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`）
- 说明：本卡是六张里唯一「提出者具名 + 英文名有括注」的一张，材料全在 L30 一段。但 L30 里有三个不同的说话人，必须分清：
  - 该理论的内容与提出者（斯特林格）
  - 与之对抗的另一理论（沃尔波夫，**原文未给该理论名**）
  - 研究人员的 DNA 结论（支持该理论，但这是研究结论，不是理论本身的一部分）
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-out-of-africa-001 | out-of-africa | term_original | ch01-prehistory | L30 | 克里斯托弗·斯特林格（Christopher Stringer）的“走出非洲”（Out of Africa）理论得到了最广泛的支持 | entity_identity_only | book_design-history-zh | — |
| evd-out-of-africa-002 | out-of-africa | definition | ch01-prehistory | L30 | 该理论推定，现代人类起源于100,000多年前的非洲，然后在100,000至50,000年期间迁移至大陆内外。 | source_claim | book_design-history-zh | — |
| evd-out-of-africa-003 | out-of-africa | proposed_by | ch01-prehistory | L30 | 克里斯托弗·斯特林格（Christopher Stringer）的“走出非洲”（Out of Africa）理论 | source_claim | book_design-history-zh | — |
| evd-out-of-africa-004 | out-of-africa | characteristics | ch01-prehistory | L30 | 理论得到了最广泛的支持 | source_claim | book_design-history-zh | — |
| evd-out-of-africa-005 | out-of-africa | distinctions | ch01-prehistory | L30 | 米尔福德·沃尔波夫（Milford Wolpoff）发表的与之对抗的理论宣称，人类在世界各地相互独立地由早期物种进化而来。 | source_claim | book_design-history-zh | — |
| evd-out-of-africa-006 | out-of-africa | characteristics | ch01-prehistory | L30 | 研究人员用澳大利亚和美拉尼西亚土著人的DNA样本比较50,000年前从非洲移民来的早期人类遗传特征后称：“走出非洲”理论具有真实性 | source_claim | book_design-history-zh | — |
| evd-out-of-africa-007 | out-of-africa | historical_context | ch01-prehistory | L30 | 并总结说智人是从非洲移民出来到世界各地居住的物种，没有与居住在这些地方的早期物种有基因的混合 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| academic_translation_status | 未核对 | 原文直接把译名写在正文里并附英文括注，未议译名是否通行 |
| scope_note | 未核对 | 原文未给该理论的适用边界 |
| domain | 未核对 | 原文未给学科归属（虽属人类起源研究，但原文未言） |
| proposed_period | 未核对 | 原文未给理论提出时间 |
| broader_terms / narrower_terms | 未核对 | 原文未给上位／下位概念 |
| related_terms | 未核对 | 与沃尔波夫理论的关系已入 `distinctions`，不重复 |
| examples | 未核对 | 原文未给实例 |
| applications | 未核对 | 原文未给使用场景 |
| theoretical_lineage | 未核对 | 原文未给该理论的前身与后续版本 |
| critiques | 未核对 | 沃尔波夫的是**对抗理论**，不是对它的具名批评，故入 `distinctions` 不入此处 |
| reading_method | 未核对 | 属本系统产出，写在正文「必须注意」 |
| source_interpretation | 未核对 | 原文对理论本身无额外解释 |

## 两条不许合并的表述

1. 「起源于 100,000 多年前」与「100,000 至 50,000 年期间迁移」是两件事。写成「10 万至 5 万年前起源于非洲」是错的。
2. 沃尔波夫的理论原文没有名字。写「多地区起源说」是自造专名。
