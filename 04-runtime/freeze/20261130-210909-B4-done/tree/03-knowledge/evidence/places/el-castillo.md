# 证据表：卡斯蒂约（el-castillo）

- ku_id：`el-castillo`（`03-knowledge/units/places/el-castillo.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L116 一句。与阿尔塔米拉共用「西班牙北部」限定。
- 契约：`01-domain/evidence-schema.yml`

## 与阿尔塔米拉的分工

原文只给了一条地理限定：「西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区」。
本条限定同时覆盖本卡与 `altamira`，因此：

- 两卡 `country` 都写「西班牙」，但**只有一条原文依据**，不是两条。
- 两卡证据行引用同一串文字，`independence_group` 相同，合证不提高印证度。
- 不得为凑独立性而改换引用切片（例如本卡引「及卡斯蒂约（El Castillo）地区」、
  阿尔塔米拉引「西班牙北部的阿尔塔米拉（Altamira）」），那会制造出「两条独立证据」的假象。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-el-castillo-001 | el-castillo | modern_name | ch01-prehistory | L116 | 卡斯蒂约（El Castillo） | entity_identity_only | book_design-history-zh | — |
| evd-el-castillo-002 | el-castillo | place_type | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-el-castillo-003 | el-castillo | country | ch01-prehistory | L116 | 西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo） | basic_fact | book_design-history-zh | — |
| evd-el-castillo-004 | el-castillo | spatial_scope | ch01-prehistory | L116 | 西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo） | basic_fact | book_design-history-zh | — |
| evd-el-castillo-005 | el-castillo | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-el-castillo-006 | el-castillo | historical_context | ch01-prehistory | L116 | 更准确地说要追溯到大约公元前40000年到公元前10000年 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| coordinates / subregions / administrative_context | 未核对 | 原文只到「西班牙北部」这一方位；「北部」不是行政区划名，故不给 administrative_context 取值 |
| place_type 的细化 | — | 只证到「岩画地点」；原文未称其为洞穴 |
| academic_significance | 未核对 | 「获得最多关注」只属瓦隆蓬达尔克 |
| period_active | 未核对 | 图画年代不等于地点使用期 |
| historical_names / related_events / associated_persons / associated_works / data_context / map_boundary | 未核对 | 原文未给 |

## 一处容易搞错

原文的「地区」是阿尔塔米拉与卡斯蒂约的合称，**不是第三个地点**。
不得据此新建一个名为「阿尔塔米拉及卡斯蒂约地区」的对象——那会把一条并列限定实体化成新知识元。
本卡的 `subregions` 也因此留空：原文没说卡斯蒂约在阿尔塔米拉之内或之外。
