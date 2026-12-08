# 证据表：奥杜韦峡谷（olduvai-gorge）

- ku_id：`olduvai-gorge`（`03-knowledge/units/places/olduvai-gorge.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本章对遗址本身的记述只有 L38 一句（作为奥杜韦文化的命名地出现），另有一条图版说明（L56）可用于**排除**误挂。
- 一句话的性质要先说清：L38 的主语是「奥杜韦文化」，本遗址只是它的命名地。**这是「被提及的位置」，不是「被描述的对象」。**
  因此有六列证据支持的是「原文在此提到过它并说了什么」，而不是「这个遗址的地理实况」。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-olduvai-gorge-001 | olduvai-gorge | modern_name | ch01-prehistory | L38 | 该文化得名于坦桑尼亚的奥杜韦峡谷 | entity_identity_only | book_design-history-zh | — |
| evd-olduvai-gorge-002 | olduvai-gorge | place_type | ch01-prehistory | L38 | 坦桑尼亚的奥杜韦峡谷 | entity_identity_only | book_design-history-zh | — |
| evd-olduvai-gorge-003 | olduvai-gorge | country | ch01-prehistory | L38 | 坦桑尼亚的奥杜韦峡谷 | basic_fact | book_design-history-zh | — |
| evd-olduvai-gorge-004 | olduvai-gorge | spatial_scope | ch01-prehistory | L38 | 坦桑尼亚的奥杜韦峡谷 | entity_identity_only | book_design-history-zh | — |
| evd-olduvai-gorge-005 | olduvai-gorge | historical_context | ch01-prehistory | L38 | 该文化得名于坦桑尼亚的奥杜韦峡谷 | source_claim | book_design-history-zh | — |
| evd-olduvai-gorge-006 | olduvai-gorge | associated_persons | ch01-prehistory | L38 | 考古学家路易斯·利基（Louis Leakey）于20世纪30年代发现第一批这种类型的工具 | basic_fact | book_design-history-zh | — |
| evd-olduvai-gorge-007 | olduvai-gorge | associated_works | ch01-prehistory | L56 | 玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚 | basic_fact | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| coordinates | 未核对 | 原文未给经纬度 |
| administrative_context | 未核对 | 原文只到国名 |
| subregions | 未核对 | 原文未给次级分区 |
| related_events | 未核对 | 「20 世纪 30 年代」无具体年份，不足以建 event 卡 |
| period_active | 未核对 | 原文给的是**文化**年代（260 万–170 万年前），不是遗址使用年代 |
| historical_names / data_context / map_boundary / academic_significance | 无 | 原文未给；本章未论及该遗址的学术地位 |
| national_context | 东非 | **契约外字段**（place 的 16 个专有字段里没有这一项），不参与派生。原文 L40 说的是「奥杜韦文化在东非繁盛」，不是本遗址的地域归属 |
| periods_active | 未核对 | **字段名不在契约内**（契约是 `period_active`），不参与派生。须改名或删除，另见 type-misfits |

## 一处必须写清的排除

图1.01 的砍斫器出土地是**埃塞俄比亚**玛卡龚杜雷，不是坦桑尼亚的奥杜韦峡谷。卡上 `associated_works` 记的是这条排除，证据用 L56。
若哪天有人把图1.01 挂到本卡，那就是把「同文化的器物」当成「同遗址的出土物」——这正是 `archaeological_culture` 缺口在起作用的证据。
