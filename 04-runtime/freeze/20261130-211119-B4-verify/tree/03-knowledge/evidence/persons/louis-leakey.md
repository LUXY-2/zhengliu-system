# 证据表：路易斯·利基（louis-leakey）

- ku_id：`louis-leakey`（`03-knowledge/units/persons/louis-leakey.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全章提到此人的只有 L38 一句（grep「利基」计数 1）。一句话里能接住的字段只有四个：原名、职业、主要作为、活动范围。同句多行**不构成独立印证**，整卡封顶 `source_backed`。
- 契约：`01-domain/evidence-schema.yml`（9 列照搬手册 §6.1）

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-louis-leakey-001 | louis-leakey | name_original | ch01-prehistory | L38 | 考古学家路易斯·利基（Louis Leakey） | entity_identity_only | book_design-history-zh | — |
| evd-louis-leakey-002 | louis-leakey | occupation | ch01-prehistory | L38 | 考古学家路易斯·利基（Louis Leakey） | basic_fact | book_design-history-zh | — |
| evd-louis-leakey-003 | louis-leakey | major_contributions | ch01-prehistory | L38 | 于20世纪30年代发现第一批这种类型的工具 | basic_fact | book_design-history-zh | — |
| evd-louis-leakey-004 | louis-leakey | contribution_scope | ch01-prehistory | L38 | 在那里，考古学家路易斯·利基（Louis Leakey）于20世纪30年代发现第一批这种类型的工具 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| birth_death | 未核对 | 原文未给生卒年 |
| nationality | 未核对 | 原文未给国籍（只给发现地坦桑尼亚，不是他的国籍） |
| birthplace / deathplace | 未核对 | 原文未给 |
| education / education_and_associations | 未核对 | 原文未给 |
| associated_institutions | 未核对 | 原文未给 |
| representative_works / key_publications | 未核对 | 原文未点名任何著作 |
| awards / family / influenced_by / influences | 未核对 | 原文未给 |
| aliases / period / domain | 无 | 原文未给；且 chapter 只覆盖 1930 年代一处活动，不足以定期 |
| research_boundary | — | 由 `contribution_scope` 承载，不单独取证 |

## 为什么这张卡能到 source_backed 而 place 卡不能

不是证据质量差异，是字段构成差异。此卡的四个有值字段全部是原文那一句直接给出的；
`olduvai-gorge` 的 `modern_name` 里带了原文没有的英文名，`composite-tool` 的 `term_original`
是编目补全，两卡因此各有一条 `unverifiable`，整卡按「取最低」落到 `unverified`。
详见 `04-runtime/type-misfits.md` §C2。
