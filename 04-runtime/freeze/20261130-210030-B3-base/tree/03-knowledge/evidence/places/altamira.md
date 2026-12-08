# 证据表：阿尔塔米拉（altamira）

- ku_id：`altamira`（`03-knowledge/units/places/altamira.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L116 一句。本卡与卡斯蒂约共用「西班牙北部」这一限定。
- 契约：`01-domain/evidence-schema.yml`

## 「西班牙北部」怎么分？——本批最容易判错的一处

原文是：

    西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区

「西班牙北部的」是一个前置定语，管到「卡斯蒂约（El Castillo）」为止，即**同时修饰两处**；
「地区」是这两处的合称，不是第三处对象。

判读结论：
- 阿尔塔米拉 → `country: 西班牙`（依据整串限定）
- 卡斯蒂约 → `country: 西班牙`（同一条限定，不是各给一条独立断言）
- 两卡的这一行证据必须引用**同一串文字**，且在 stance 里说明「限定为两处共用」。

不能做的事：给两处各写一句「阿尔塔米拉位于西班牙北部」「卡斯蒂约位于西班牙北部」，
然后当作两条独立事实。原文只有一条限定，拆成两条就是把一句话记成两句、凭空提高印证度。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-altamira-001 | altamira | modern_name | ch01-prehistory | L116 | 阿尔塔米拉（Altamira） | entity_identity_only | book_design-history-zh | — |
| evd-altamira-002 | altamira | place_type | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-altamira-003 | altamira | country | ch01-prehistory | L116 | 西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo） | basic_fact | book_design-history-zh | — |
| evd-altamira-004 | altamira | spatial_scope | ch01-prehistory | L116 | 西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo） | basic_fact | book_design-history-zh | — |
| evd-altamira-005 | altamira | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-altamira-006 | altamira | historical_context | ch01-prehistory | L116 | 更准确地说要追溯到大约公元前40000年到公元前10000年 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| coordinates / subregions / administrative_context | 未核对 | 原文只到「西班牙北部」这一方位；「北部」不是行政区划名，故不给 administrative_context 取值 |
| place_type 的细化 | — | 只证到「岩画地点」；原文未称其为洞穴 |
| academic_significance | 未核对 | 「获得最多关注」只属瓦隆蓬达尔克 |
| period_active | 未核对 | 图画年代不等于地点使用期 |
| historical_names / related_events / associated_persons / associated_works / data_context / map_boundary | 未核对 | 原文未给 |

## 一处必须守住的边界

`country` 填「西班牙」、`administrative_context` 填「西班牙北部」，两行引的是**同一串文字**。
后者不是独立的地理层级信息（原文没有省、自治区、市镇），只是把同一条限定的方位部分单独记下，
便于与人读的行政区划字段对齐。两行合起来只等于原文一句话，不得计作两次印证。
