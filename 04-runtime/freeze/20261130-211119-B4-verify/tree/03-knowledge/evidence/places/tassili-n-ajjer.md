# 证据表：阿杰尔高原（tassili-n-ajjer）

- ku_id：`tassili-n-ajjer`（`03-knowledge/units/places/tassili-n-ajjer.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：证据出自 L126 后半句，与撒哈拉卡**同源同句**。L126 前半句损坏，不可用。
- 契约：`01-domain/evidence-schema.yml`

## 本卡唯一的立足点，就是「特别是」这三个字

原文没有给阿杰尔高原任何独立描述——没有位置细化、没有年代单列、没有形制清单。
它在 L126 里只以「撒哈拉沙漠特别是阿杰尔高原」的形式出现，作用是给「最好的例子」定位。

这意味着：

1. **本卡不能比撒哈拉卡多说什么。** 凡是撒哈拉卡没有的（面积、地质、行政归属、族群），本卡也没有。
   差别只在于：原文把「最好的例子」指到了高原，而不是沙漠整体。
2. **原文未给本名。** 「Tassili n'Ajjer」是通行外文名，属编目补全，**不填进任何正文字段**
   （`modern_name` 只填原文字面「阿杰尔高原」）。这一条与 `batch-plan.yml` 的 B4 note 一致。
3. **与撒哈拉的关系不建边。** 「高原在沙漠中」是 place→place 包含关系，而 `located_in` 的 domain
   只有 work（见 `predicates.yml` 的说明），`part_of` 仍在 candidates 未启用。故写进 `spatial_scope`
   文字，不建 relation。这不是遗漏，是谓词表当前不支持，已在 B4 交回中登记。

## 证据

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-tassili-n-ajjer-001 | tassili-n-ajjer | modern_name | ch01-prehistory | L126 | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | entity_identity_only | book_design-history-zh | — |
| evd-tassili-n-ajjer-002 | tassili-n-ajjer | spatial_scope | ch01-prehistory | L126 | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | basic_fact | book_design-history-zh | — |
| evd-tassili-n-ajjer-003 | tassili-n-ajjer | place_type | ch01-prehistory | L126 | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | source_claim | book_design-history-zh | — |
| evd-tassili-n-ajjer-004 | tassili-n-ajjer | historical_context | ch01-prehistory | L126 | 它们可以追溯到公元前2500年至公元前1500年 | source_claim | book_design-history-zh | — |
| evd-tassili-n-ajjer-005 | tassili-n-ajjer | associated_works | ch01-prehistory | L126 | 这些图画描绘了人类和动物 | source_claim | book_design-history-zh | — |
| evd-tassili-n-ajjer-006 | tassili-n-ajjer | academic_significance | ch01-prehistory | L126 | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | interpretive_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | 原文未给国别，只说它在撒哈拉沙漠中 |
| period_active | 未核对 | 原文给的是绘画年代，不属地点的活跃期 |
| coordinates | 未核对 | 原文未给经纬度 |
| administrative_context | 未核对 | 原文未给任何建制 |
| subregions | 未核对 | 原文未给次级分区 |
| historical_names | 未核对 | 原文只有中文名，且未给本名（见上节第 2 条） |
| associated_persons | 未核对 | 原文未给创作者，只说「这些图画」 |
| related_events | 未核对 | 未系于任何事件 |
| map_boundary | 未核对 | 无边界描述 |
