# 证据表：阿纳姆地（arnhem-land）

- ku_id：`arnhem-land`（`03-knowledge/units/places/arnhem-land.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L114 一句。本卡是 B4 里**唯一有数量描述**的卡，也是最容易被当成统计数字的一张。
- 契约：`01-domain/evidence-schema.yml`

## 数量表述必须先读语气

    澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的
    数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画。

三处不能当数字用：

1. **「不夸张地说」** 是原文自带的修辞标记。它承认这句话本身是夸张修辞，作者在声明「这不是我在夸口」，
   而不是在给统计数据。把它读成「已确认上千幅」是把修辞当测量。
2. **「数百处遗迹」与「上千幅图画」单位不同**：前者是遗址点数，后者是图像数。二者不可相加，
   也不能互相换算（不存在「每处平均几幅」这种原文没给的比值）。
3. **「其中大多数都是绘画」** 意味着**少数不是绘画**。这与 L114 开头「不是所有的早期图像都是绘画，
   有些是石刻」正好呼应——同一段里，绘画与石刻是并存的，不存在「阿纳姆地只有绘画」。

## 证据

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-arnhem-land-001 | arnhem-land | modern_name | ch01-prehistory | L114 | 澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富 | entity_identity_only | book_design-history-zh | — |
| evd-arnhem-land-002 | arnhem-land | country | ch01-prehistory | L114 | 澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富 | basic_fact | book_design-history-zh | — |
| evd-arnhem-land-003 | arnhem-land | spatial_scope | ch01-prehistory | L114 | 澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富 | basic_fact | book_design-history-zh | — |
| evd-arnhem-land-004 | arnhem-land | place_type | ch01-prehistory | L114 | 澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富 | source_claim | book_design-history-zh | — |
| evd-arnhem-land-005 | arnhem-land | historical_context | ch01-prehistory | L114 | 在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画 | basic_fact | book_design-history-zh | — |
| evd-arnhem-land-006 | arnhem-land | associated_persons | ch01-prehistory | L114 | 在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画 | source_claim | book_design-history-zh | — |
| evd-arnhem-land-007 | arnhem-land | academic_significance | ch01-prehistory | L114 | 澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富 | source_claim | book_design-history-zh | — |
| evd-arnhem-land-008 | arnhem-land | data_context | ch01-prehistory | L114 | 在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| period_active | 未核对 | 原文未给任何年代，连相对年代也没有 |
| coordinates | 未核对 | 原文只到「澳大利亚北部」 |
| administrative_context | 未核对 | 原文未给领地或州名 |
| subregions | 未核对 | 原文未给次级分区 |
| historical_names | 未核对 | 原文只有一个译名与一个英文括注 |
| associated_works | 未核对 | 原文只说「遗迹」「图画」，未指称具体作品 |
| related_events | 未核对 | 未系于任何事件 |
| map_boundary | 未核对 | 无边界描述 |
| associated_persons | — | 已取证（006）：「原住民艺术家」是群体指称，不是具名人物 |
