# 证据表：瓦隆蓬达尔克（vallon-pont-d-arc）

- ku_id：`vallon-pont-d-arc`（`03-knowledge/units/places/vallon-pont-d-arc.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L116 一句。**L116 是六处共用的同一句**，本表只取属于瓦隆蓬达尔克的分片。
- 契约：`01-domain/evidence-schema.yml`

## 这一句的语法结构，决定本卡能断言什么

L116 原句是一个带插入的同位结构：

    ……其中获得最多关注的是 [发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc）的岩画]，
    这是 [佩什摩尔、拉斯科、哥姆洞穴和西班牙北部的阿尔塔米拉及卡斯蒂约] 地区发现的首批岩画。

- 前半句主语是瓦隆蓬达尔克的岩画，是**全句焦点**，且只有它带「法国西南部」这个地理限定。
- 后半句的「这」在句法上指前半句，但语义上「瓦隆蓬达尔克的岩画是佩什摩尔等地发现的首批岩画」不通。
  本系统的判读：翻译导致主语错位，原意为「瓦隆蓬达尔克与所列各地同属首批发现的岩画地点」。
  **因此本卡只断言「原文把它与另外五处并列为首批岩画」，不据此推出任何地理或等级关系。**
- 「获得最多关注」实测只属于瓦隆蓬达尔克，不可下放到其余五处。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-vallon-pont-d-arc-001 | vallon-pont-d-arc | modern_name | ch01-prehistory | L116 | 发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc） | entity_identity_only | book_design-history-zh | — |
| evd-vallon-pont-d-arc-002 | vallon-pont-d-arc | place_type | ch01-prehistory | L116 | 其中获得最多关注的是发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc）的岩画 | source_claim | book_design-history-zh | — |
| evd-vallon-pont-d-arc-003 | vallon-pont-d-arc | country | ch01-prehistory | L116 | 发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc） | basic_fact | book_design-history-zh | — |
| evd-vallon-pont-d-arc-004 | vallon-pont-d-arc | spatial_scope | ch01-prehistory | L116 | 发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc） | basic_fact | book_design-history-zh | — |
| evd-vallon-pont-d-arc-005 | vallon-pont-d-arc | academic_significance | ch01-prehistory | L116 | 其中获得最多关注的是发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc）的岩画 | basic_fact | book_design-history-zh | — |
| evd-vallon-pont-d-arc-006 | vallon-pont-d-arc | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-vallon-pont-d-arc-007 | vallon-pont-d-arc | historical_context | ch01-prehistory | L116 | 更准确地说要追溯到大约公元前40000年到公元前10000年 | source_claim | book_design-history-zh | — |
| evd-vallon-pont-d-arc-008 | vallon-pont-d-arc | historical_context | ch01-prehistory | L116 | 远早于新石器时代定居文化的开始 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| coordinates | 未核对 | 原文未给经纬度 |
| administrative_context | 未核对 | 原文只到「法国西南部」，未给省区或市镇建制 |
| subregions | 未核对 | 原文未给次级分区 |
| modern_name | — | 无 |
| historical_names | 未核对 | 原文只给一个名称与一个英文括注 |
| period_active | 未核对 | 原文给的是**图画**的起源年代，不是该地的使用期。与 olduvai-gorge 同样的理由：文化/作品年代不得顶替地点年代 |
| related_events | 未核对 | 原文未给任何事件及其年份 |
| associated_persons | 未核对 | 原文只说「学者们」，未具名 |
| associated_works | 未核对 | 该地的岩画没有单独的作品卡；原文也未为某件作品命名 |
| data_context / map_boundary | 未核对 | 原文未给 |

## 一处必须守住的边界

「获得最多关注」是对**研究关注度**的判断，不是对艺术价值或年代先后的判断。
同段紧接着说「这些地方的图画要比之前提到的其他地方的图画年代近得多」——即六处同为「较晚」的一批，
瓦隆蓬达尔克并不因「最多关注」而另有年代或地位上的特殊性。这两句不可混读。
