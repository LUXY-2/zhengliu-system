# 证据表：三时代系统（three-age-system）

- ku_id：`three-age-system`（`03-knowledge/units/terms/three-age-system.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡是**术语**，指以石／青铜／铁三种原材料划分史前史的**分期体系**，
  不是「石器时代」这一单个时期（后者另有 `stone-age` 卡），也不是奥杜韦／阿舍利这类**工具类型**。
- 契约：`01-domain/evidence-schema.yml`

## 取材范围与两处陷阱

原文对本术语的陈述分散在四处，且**三处不能顺手互证**：

1. **L16 给判据，L81 给提出者**，两句相隔六十余行、分属「简介」与「最早的工具」两节。
   两处合起来才构成「这是一个按材料划分、由托姆森总结的体系」，单引任一处都不完整。
2. **L81 与 L83 是同一套体系的两个层次**：L81 讲三个大时代，L83 讲石器时代内部的再三、
   以及年代区间不可普适。把 L83 的区间写成「三时代系统的年代」是错位——那些区间只属石器时代一段。
3. **L126 那句不得引用**。原文在同一段有错接（见 `01-domain/transcription-gaps.yml`），
   该段前半句「以便证实……的据富有想象力的形式组合而来」不成立，不能作为任何陈述的依据。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-three-age-system-001 | three-age-system | term_zh | ch01-prehistory | L81 | 以三时代系统为依据 | entity_identity_only | book_design-history-zh | — |
| evd-three-age-system-002 | three-age-system | definition | ch01-prehistory | L16 | 这个系统以石头、青铜、铁三种原材料的使用进行划分 | source_claim | book_design-history-zh | — |
| evd-three-age-system-003 | three-age-system | proposed_by | ch01-prehistory | L81 | 石器时代是丹麦考古学家、克里斯蒂安斯泰恩森·托姆森（Jurgensen Thomsen, 1788—1865年）于19世纪初系统总结的三个时代之一 | source_claim | book_design-history-zh | — |
| evd-three-age-system-004 | three-age-system | narrower_terms | ch01-prehistory | L81 | 另两个时代是青铜时代和铁器时代 | source_claim | book_design-history-zh | — |
| evd-three-age-system-005 | three-age-system | historical_context | ch01-prehistory | L81 | 托姆森的目的是找到一个为不同地区、不同时代制造的史前古器物进行分类的体系 | source_claim | book_design-history-zh | — |
| evd-three-age-system-006 | three-age-system | characteristics | ch01-prehistory | L81 | 这种体系让他能够基于外观、材料和其他因素将相似的史前古器物联系起来 | source_claim | book_design-history-zh | — |
| evd-three-age-system-007 | three-age-system | characteristics | ch01-prehistory | L81 | 按年代顺序排列群组的方法不仅实现了按照工具制造的时代特征归类 | source_claim | book_design-history-zh | — |
| evd-three-age-system-008 | three-age-system | applications | ch01-prehistory | L81 | 在苏格兰，考古学家丹尼尔·威尔逊(Daniel Wilson, 1816—1892年)以三时代系统为依据 | source_claim | book_design-history-zh | — |
| evd-three-age-system-009 | three-age-system | narrower_terms | ch01-prehistory | L83 | 学者们将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 | source_claim | book_design-history-zh | — |
| evd-three-age-system-010 | three-age-system | reading_method | ch01-prehistory | L83 | 然而，应该注意到这些时期在世界各个地方延续了数千年的时间，各个地区的社会和科技特点各不相同 | source_claim | book_design-history-zh | — |
| evd-three-age-system-011 | three-age-system | examples | ch01-prehistory | L75 | 奥杜韦和阿舍利工具都是在石器时代制造的 | source_claim | book_design-history-zh | — |
| evd-three-age-system-012 | three-age-system | related_terms | ch01-prehistory | L16 | 石器时代的结束在时间上大致与可称为“文明”社会的出现是一致的 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| `proposed_period` | 19 世纪初 | 由 evd-003 同句支撑（「于19世纪初系统总结」），不另立证据行 |
| `broader_terms` | 未核对 | 原文没有给这套体系所属的上位框架名 |
| `critiques` | 未核对 | 原文没有具名批评者，只有 L83 一句方法论保留，已计入 `reading_method` |
| `theoretical_lineage` | 未核对 | 原文未给托姆森的思想来源 |
| `source_interpretation` | 未核对 | 原文未讨论本术语的史学解释史 |
| `distinctions` 的「非原文」部分 | 见下 | 与 Mode 1–5 的关系是**本系统的比较判断**，原文只是分两处写、没有给出对应表 |

## 一处必须改正的旧标注

卡上 `examples` 原记依据「L40」，但 **L40 通篇讲奥杜韦文化（Mode 1）的工具制造与传播，
没有一句说奥杜韦／阿舍利属石器时代**。真正的出处是 L75 开头：
「奥杜韦和阿舍利工具都是在石器时代制造的，而石器时代还有另外三种工具制造的技术。」
本轮据此把 `examples` 的来源改为 L75（evd-three-age-system-011）。
这不是挑剔：若照旧标注，回查者会在 L40 找不到依据，从而误判整卡为编造。

## 与石器时代卡的分工

`stone-age` 卡管**一个时期**（起止、内部三段、结束标志）；本卡管**一套分期体系**
（判据、提出者、用途、适用限度）。两卡共用 L81–L83，但字段不重叠：
本卡有 `proposed_by` / `characteristics` / `applications`，`stone-age` 卡没有。合并会同时丢掉两类字段。
