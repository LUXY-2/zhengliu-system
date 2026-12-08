# 证据表：撒哈拉沙漠（sahara）

- ku_id：`sahara`（`03-knowledge/units/places/sahara.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：证据出自 L126。**L126 的前半句是损坏的译文**（见 `batch-plan.yml` 的 `known_source_errors` 第 8 条），
  本表只取从「欧洲旧石器时代的洞穴壁画之后」起的可读部分。
- 契约：`01-domain/evidence-schema.yml`

## 两处必须先分清

**一：最好例子在阿杰尔高原，不在沙漠整体。**

    欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子

「特别是」是限定词：撒哈拉是范围，阿杰尔高原是其中被点出的那一处。所以：

- 撒哈拉卡写「在此范围可找到这类绘画」，**不能**写「最好的例子在撒哈拉」——那会与高原卡抢同一句断言，
  而且抹掉了原文的层级。
- 两卡的 `associated_works`、`historical_context` 会引**同一串文字**。这是共用证据，不是两条独立证据，
  独立性组相同，合证不提高印证度。

**二：年代属于绘画，不属于沙漠。**

`它们可以追溯到公元前2500年至公元前1500年`——「它们」指上句的「这些绘画」。故 `period_active` 留空。

## 一处不许做的比较

L114 的中央邦礼堂洞穴是 290,000 年，本卡是公元前 2500—1500 年，相差两个数量级。
但这是两个不同对象（印度石刻／北非畜牧图像）的年代，原文**没有**比较过它们。
原文给出的唯一时序判断是「欧洲旧石器时代的洞穴壁画**之后**」，比较项是欧洲洞穴壁画，不是印度石刻。
把三者排成一条时间线，是本库读者最容易犯的错，卡上必须写明这不是原文的断言。

## 证据

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-sahara-001 | sahara | modern_name | ch01-prehistory | L126 | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | entity_identity_only | book_design-history-zh | — |
| evd-sahara-002 | sahara | spatial_scope | ch01-prehistory | L126 | 因为到这时，畜牧是北非该地区的重要活动 | basic_fact | book_design-history-zh | — |
| evd-sahara-003 | sahara | place_type | ch01-prehistory | L126 | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | source_claim | book_design-history-zh | — |
| evd-sahara-004 | sahara | historical_context | ch01-prehistory | L126 | 它们可以追溯到公元前2500年至公元前1500年 | source_claim | book_design-history-zh | — |
| evd-sahara-005 | sahara | historical_context | ch01-prehistory | L126 | 但是它们表现的是人类畜牧的情景而不是狩猎的情景 | source_claim | book_design-history-zh | — |
| evd-sahara-006 | sahara | historical_context | ch01-prehistory | L126 | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | source_claim | book_design-history-zh | — |
| evd-sahara-007 | sahara | associated_works | ch01-prehistory | L126 | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | 撒哈拉跨多国，原文只说「北非该地区」，未指任何国家 |
| period_active | 未核对 | 原文给的是绘画年代，不是沙漠作为地点的活跃期（见上节） |
| coordinates | 未核对 | 原文未给经纬度 |
| administrative_context | 未核对 | 原文未给任何建制 |
| subregions | 未核对 | 原文只点出阿杰尔高原一处，未给分区体系；该处另建卡，不在此列 |
| historical_names | 未核对 | 原文只有一个译名 |
| associated_persons | 未核对 | 原文未给任何创作者 |
| related_events | 未核对 | 未系于任何事件 |
| map_boundary | 未核对 | 无边界描述 |
