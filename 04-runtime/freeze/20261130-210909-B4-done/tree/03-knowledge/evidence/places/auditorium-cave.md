# 证据表：中央邦礼堂洞穴（auditorium-cave）

- ku_id：`auditorium-cave`（`03-knowledge/units/places/auditorium-cave.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L114 一段。本卡是 B4 里唯一带**数量级年代主张**的卡。
- 契约：`01-domain/evidence-schema.yml`

## 本卡最要紧的一处错位：年代属于石刻，不属于洞穴

原文的 290,000 年与 700,000 年，主语是「这些**石刻**」，不是这个洞穴：

    许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻。
    他们认为这些石刻至少有290,000年的历史，并推断随着碳年代测定技术的精确化，其历史可能达到700,000年。

因此：

- `period_active`（该地活跃期）**留空**。把石刻年代填进去，等于把作品年代当地点活跃期，
  而这个洞穴作为地点被使用、被居住的时段，原文一个字没给。
- 年代一律记 `historical_context`，且断言的措辞里必须保留「石刻」二字，不许省成「该地有 29 万年历史」。
- 这也不支持「该地岩画创作始于 29 万年前」这类转写：原文说的是石刻的年龄，没有说创作始于何时。

## 第二条错位：说话人不是作者

「许多学者称」「他们认为」「并推断」——三个动作都有归属。29 万年是**学者的主张**，
70 万年是**学者的推断**，两者都不是原文的定论。原文随后自己交代了这一段的性质：

    关于第一个史前岩石艺术的时代和位置，考古学家们仍然有争议。

所以 29 万年这一条在本库里只能到 `source_claim`，不能升格为 `basic_fact`。

## 证据

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-auditorium-cave-001 | auditorium-cave | modern_name | ch01-prehistory | L114 | 许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻 | entity_identity_only | book_design-history-zh | — |
| evd-auditorium-cave-002 | auditorium-cave | place_type | ch01-prehistory | L114 | 许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻 | source_claim | book_design-history-zh | — |
| evd-auditorium-cave-003 | auditorium-cave | administrative_context | ch01-prehistory | L114 | 许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻 | basic_fact | book_design-history-zh | — |
| evd-auditorium-cave-004 | auditorium-cave | historical_context | ch01-prehistory | L114 | 他们认为这些石刻至少有290,000年的历史 | source_claim | book_design-history-zh | — |
| evd-auditorium-cave-005 | auditorium-cave | historical_context | ch01-prehistory | L114 | 随着碳年代测定技术的精确化，其历史可能达到700,000年 | source_claim | book_design-history-zh | — |
| evd-auditorium-cave-006 | auditorium-cave | academic_significance | ch01-prehistory | L114 | 许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻 | source_claim | book_design-history-zh | — |
| evd-auditorium-cave-007 | auditorium-cave | data_context | ch01-prehistory | L114 | 关于第一个史前岩石艺术的时代和位置，考古学家们仍然有争议。 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | 原文括注只到邦名（state of Madhya Pradesh），未言国别。L116「印度、澳大利亚和南非」是三国泛指，不构成本处国别的直接断言；由「中央邦属印度」推出国别属外部常识，不写入 |
| period_active | 未核对 | 原文给的是石刻年代，不是洞穴作为地点的活跃期（见上节） |
| coordinates | 未核对 | 原文未给经纬度 |
| subregions | 未核对 | 原文未给次级分区 |
| historical_names | 未核对 | 原文只有一个中文译名与一个连写的英文括注 |
| associated_works | 未核对 | 原文只说「石刻」，未指称具体作品名 |
| associated_persons | 未核对 | 原文未给任何具名人物，只说「许多学者」 |
| related_events | 未核对 | 原文未系于任何事件 |
| map_boundary | 未核对 | 原文无边界描述 |
| data_context | — | 已取证（007），记录该段所处争议状态 |
