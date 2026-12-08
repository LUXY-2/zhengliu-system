# 证据表：石器时代（stone-age）

- ku_id：`stone-age`（`03-knowledge/units/terms/stone-age.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡的材料只有两处——L81 给它的体系位置与总结者，L83 给它内部再三分的理由与对年代的限定。**原文没有一句「石器时代是……」式的定义**，定义只能由它在三时代系统中的位置给出，故 `definition` 判 `source_claim` 而非 `basic_fact`。
- 与 `terms/three-age-system.md` 的分工：那张卡写体系的建立（托姆森的目的、威尔逊重排、1851 年出书），本卡只写「它是三者之一」。同一句 L81 在两卡各取一个断面，不是一证两用。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-stone-age-001 | stone-age | definition | ch01-prehistory | L81 | 石器时代是丹麦考古学家、克里斯蒂安斯泰恩森·托姆森（Jurgensen Thomsen, 1788—1865年）于19世纪初系统总结的三个时代之一，另两个时代是青铜时代和铁器时代。 | source_claim | book_design-history-zh | — |
| evd-stone-age-002 | stone-age | characteristics | ch01-prehistory | L83 | 考虑到石器时代比其后两个时代持续的时间长很多 | source_claim | book_design-history-zh | — |
| evd-stone-age-003 | stone-age | narrower_terms | ch01-prehistory | L83 | 学者们将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 | source_claim | book_design-history-zh | — |
| evd-stone-age-004 | stone-age | scope_note | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间，各个地区的社会和科技特点各不相同。 | source_claim | book_design-history-zh | — |
| evd-stone-age-005 | stone-age | scope_note | ch01-prehistory | L83 | 另外，可以说各个地区并不是在同一时间脱离石器时代，一些地方落后于其他地区几千年才开始使用金属制造工具。 | source_claim | book_design-history-zh | — |
| evd-stone-age-006 | stone-age | related_terms | ch01-prehistory | L16 | 石器时代的结束在时间上大致与可称为“文明”社会的出现是一致的。 | source_claim | book_design-history-zh | — |
| evd-stone-age-007 | stone-age | source_interpretation | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间 | interpretive_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| term_original / term_original_language | 未核对 | 原文只给中文「石器时代」，未给英文名，也未给括注 |
| academic_translation_status | 未核对 | 原文未议译名 |
| domain | 未核对 | 原文未给学科归属 |
| distinctions | 未核对 | 与 Mode 1–5 的两套分期之别已由 `three-age-system.md` 取证，本卡不重复挂证据，只在正文指路 |
| examples | 未核对 | 原文未把任何具体工具群明说为「石器时代的实例」。奥杜韦、阿舍利属石器时代是推断，不写 |
| applications | 未核对 | 原文未给该术语的使用场景 |
| theoretical_lineage | 未核对 | 原文未给概念谱系 |
| critiques | 未核对 | 原文未给具名批评 |
| historical_context | 未核对 | 19 世纪初丹麦的语境属于三时代系统这个体系，不属于「石器时代」这一成员；见 `three-age-system.md` |
| reading_method | 未核对 | 阅读提示是本系统产出，无原文依据；相关提醒写在正文「必须注意」 |
