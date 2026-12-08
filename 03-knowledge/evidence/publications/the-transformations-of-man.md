# 证据表：人类进化过程（the-transformations-of-man）

- ku_id：`the-transformations-of-man`（`03-knowledge/units/publications/the-transformations-of-man.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡是**著作**。原文对它只有 L16 一句，且是**转引**——本章没有引原书任何一句，
  只说芒福德在该书里如何定义文明与文化。
- 契约：`01-domain/evidence-schema.yml`

## 证据的性质：二手转述，不是原书

L16 全句：

> 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动
> 视作文明的表现，将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者
> 组成的小社会，而这些小社会在石器时代定居生活开始前就已消亡。

这句话能证的只有两类：

1. **书目身份**：作者、题名（中译名 + 英文括注）、著作形态（「一书」）。
2. **本章对它的转述**：两句定义。注意这里的主语可以是芒福德，也可以是本章作者在概括芒福德——
   中文「将……视作」「将……定义为」两处都是转述语气，不是引语（原文无引号、无页码）。
   因此这两条一律 `source_claim`（「来源里这样说了」），不是 `interpretive_claim`，
   更不是原书断言。

**证不到的**：出版者、出版地、出版年、版次、页码、原书语言。
`publication_year` 通行可查（1956），但本章没写，按 `unknown_policy` 不得补。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-the-transformations-of-man-001 | the-transformations-of-man | title_original | ch01-prehistory | L16 | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中 | bibliographic_fact | book_design-history-zh | — |
| evd-the-transformations-of-man-002 | the-transformations-of-man | author | ch01-prehistory | L16 | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中 | bibliographic_fact | book_design-history-zh | — |
| evd-the-transformations-of-man-003 | the-transformations-of-man | publication_type | ch01-prehistory | L16 | 一书中 | bibliographic_fact | book_design-history-zh | — |
| evd-the-transformations-of-man-004 | the-transformations-of-man | core_arguments | ch01-prehistory | L16 | 将早期文明相关的活动视作文明的表现 | source_claim | book_design-history-zh | — |
| evd-the-transformations-of-man-005 | the-transformations-of-man | core_arguments | ch01-prehistory | L16 | 将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者组成的小社会 | source_claim | book_design-history-zh | — |
| evd-the-transformations-of-man-006 | the-transformations-of-man | core_arguments | ch01-prehistory | L16 | 而这些小社会在石器时代定居生活开始前就已消亡 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| `publisher` / `publication_place` | 未核对 | 原文未给 |
| `publication_year` | 未核对 | **原文未给**。通行出版年为 1956，不得据常识补入 |
| `edition` / `volume_issue` / `pages` | 未核对 | 原文未给；转引无页码 |
| `language` | 未核对 | 本章是中译本转引，只说「一书」，未言原书语种 |
| `doi` / `isbn` / `worldcat` / `archive_url` | 未核对 | 无 |
| `contents` | 未核对 | 原文只提两句定义，未述全书结构 |
| `methodology` | 未核对 | 原文未提 |
| `impact` / `citation_count` | 未核对 | 原文未讨论接受史 |
| `chicago_citation` / `apa_citation` | 未核对 | 缺出版项，无法成引 |
| `related_ku` | 未核对 | 本卡与「文明」「文化」两张术语卡相关，但原文未自称对应，故不写成书目关系 |
| `chapter_contributor` | 未核对 | 原文未提 |
| 作者英文名 `Lewis Mumford` | — | 原文只给中文「刘易斯·芒福德」，英文为编目补全，见 evd-002 判读 |

## 这张卡为什么弱，且弱在哪里

判定树 ⑦ 要 `text_form` + `bibliographic_identity`。本卡的 `bibliographic_identity`
只有作者 + 题名两项，出版者与年份皆空——属**弱通过**。
若日后把 `bibliographic_identity` 收紧为「作者 + 出版者 + 年份三项齐全」，本卡会掉出 publication，
届时应降为 `term`（作为「文明／文化二分」的一个提法）或进 `_pending.yml`。
这条边界记在本卡正文与 `04-runtime/type-misfits.md`，不在本文件另立判定。
