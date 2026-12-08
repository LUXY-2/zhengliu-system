# 证据表：复合式工具（composite-tool）

- ku_id：`composite-tool`（`03-knowledge/units/terms/composite-tool.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：定义句在 L79，实例在 L79 / L98 / L100。三行同属一书，**不构成独立印证**，整卡封顶 `source_backed`。
- 与 `works` 类不同的一点：术语的证据不是「一处描述」，而是**一处定义 + 多处用例 + 一处反例边界**。单靠 L79 的定义句，判不出「扁斧为什么同时是器类和复合工具」。
- 契约：`01-domain/evidence-schema.yml`

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-composite-tool-001 | composite-tool | definition | ch01-prehistory | L79 | 矛和箭头被认为是复合式工具，因为它们是由两种不同材料结合在一起组成的 | source_claim | book_design-history-zh | — |
| evd-composite-tool-002 | composite-tool | characteristics | ch01-prehistory | L79 | 被树脂、动物的筋或皮条制成的捆绑物固定在木条、骨头等其他杆状物体上 | basic_fact | book_design-history-zh | — |
| evd-composite-tool-003 | composite-tool | characteristics | ch01-prehistory | L79 | 因为它们是由两种不同材料结合在一起组成的 | basic_fact | book_design-history-zh | — |
| evd-composite-tool-004 | composite-tool | examples | ch01-prehistory | L79 | 矛和箭头被认为是复合式工具 | basic_fact | book_design-history-zh | — |
| evd-composite-tool-005 | composite-tool | examples | ch01-prehistory | L98 | 新时期时代典型的扁斧是复合型工具，斧子头部由像玄武岩的磨制石器制成，斧子杆是木制的 | basic_fact | book_design-history-zh | — |
| evd-composite-tool-006 | composite-tool | scope_note | ch01-prehistory | L79 | 因为它们是由两种不同材料结合在一起组成的 | interpretive_claim | book_design-history-zh | — |
| evd-composite-tool-007 | composite-tool | distinctions | ch01-prehistory | L98 | 扁斧是带有横向石片的斧子，用来磨平或雕刻纹路粗糙的木头 | source_claim | book_design-history-zh | — |
| evd-composite-tool-008 | composite-tool | related_terms | ch01-prehistory | L79 | 即一种细石器 | entity_identity_only | book_design-history-zh | — |
| evd-composite-tool-009 | composite-tool | historical_context | ch01-prehistory | L98 | 新时期时代典型的扁斧是复合型工具 | basic_fact | book_design-history-zh | — |
| evd-composite-tool-010 | composite-tool | source_interpretation | ch01-prehistory | L79 | 一些学者认为弓和箭是第一种复合的抛射武器 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| broader_terms / narrower_terms | 未核对 | 原文未给上位／下位概念 |
| proposed_by / proposed_period | 未核对 | 原文未给提出者与术语形成期 |
| critiques | 未核对 | 原文未给 |
| theoretical_lineage | 无 | 原文未给理论谱系 |
| term_original | composite tool | **编目补全**：原文未给这个术语的英文名（只给了 Oldowan / Mode 1 / Acheulean / Levallois 等别的术语的英文）。卡上原已自标「推断」，此处照实判 `unverifiable` |
| reading_method | 见下文「跨两类的术语」 | **字段值是内部交叉引用，不是方法说明**。这一格填错了位：`reading_method` 问的是「读这类词要注意什么」，不是「看本卡哪一节」 |
| term_zh / term_original_language / academic_translation_status | 复合式工具 / en / provisional | 公共元数据，不属类型专有字段，不参与派生 |

## 反例边界（L110，未进证据表，理由写在这里）

陶罐被原文明确排除在「行动延伸」之外：「并不像矛、弓箭或者扁斧一样是人类行动的延伸，而是一个装盛器皿」。
这是**对照依据**，不是本术语的定义证据——用它撑 `definition` 会把「不是复合工具」写成「是复合工具」的反面证据。
卡上把它写成「反例边界」放在正文里，位置是对的；未建证据行，也不该建。
| evd-composite-tool-011 | composite-tool | term_zh | ch01-prehistory | L79 | 复合式工具 | entity_identity_only | book_design-history-zh | — |
