# 证据表：佩什摩尔（pech-merle）

- ku_id：`pech-merle`（`03-knowledge/units/places/pech-merle.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L116 一句，本表只取属于佩什摩尔的名词性并列分片。
- 契约：`01-domain/evidence-schema.yml`

## 本卡是全批最薄的一张，原因要说清

原文对佩什摩尔只有一处：作为「佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）
和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）」并列项之一出现，**没有单独给它任何属性**。

- 它有英文括注 → `modern_name` 可证。
- 它与其余四处同为「地区发现的首批岩画」→ `place_type` 可证。
- 「这些地方的图画」「它们的起源」是复数指称，覆盖它 → `historical_context` 可证。
- 「获得最多关注」「法国西南部」「西班牙北部」三个限定**都不覆盖它**：前者只属瓦隆蓬达尔克，
  后两者分别只属瓦隆蓬达尔克与阿尔塔米拉／卡斯蒂约。故本卡 `country` 必须留空。
  这是本章的实际厚度，不是本卡偷懒。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-pech-merle-001 | pech-merle | modern_name | ch01-prehistory | L116 | 佩什摩尔（Pech Merle） | entity_identity_only | book_design-history-zh | — |
| evd-pech-merle-002 | pech-merle | place_type | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-pech-merle-003 | pech-merle | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-pech-merle-004 | pech-merle | historical_context | ch01-prehistory | L116 | 更准确地说要追溯到大约公元前40000年到公元前10000年 | source_claim | book_design-history-zh | — |
| evd-pech-merle-005 | pech-merle | historical_context | ch01-prehistory | L116 | 这些地方的图画要比之前提到的其他地方的图画年代近得多 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | **原文的「法国西南部」只修饰瓦隆蓬达尔克**。佩什摩尔与它并列出现，不等于共享该限定。补「法国」要靠外部地理知识，不是本章给的 |
| coordinates / administrative_context / subregions | 未核对 | 原文未给 |
| place_type 的细化 | — | 只证到「岩画地点」，未证它是洞穴；名字里的 Pech Merle 是音译，不含地貌义 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| period_active | 未核对 | 原文给的是图画年代，不是该地使用期 |
| historical_names / related_events / associated_persons / associated_works / data_context / map_boundary | 未核对 | 原文未给 |

## 一处必须守住的边界

本卡共 5 行证据中有 3 行落在同一个字段 `historical_context`，且三条来自同一句的同两个分句。
三行不是三次独立印证，只是把「年代更近」「归旧石器晚期」「具体区间」拆开记账。
合证不提高印证度——`independence_group` 相同即说明这一点。
