# 证据表：拉斯科（lascaux）

- ku_id：`lascaux`（`03-knowledge/units/places/lascaux.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡是**地点**，与已建的作品卡 `03-knowledge/units/works/lascaux-cave-paintings.md` 是同一处的两个面。
- 契约：`01-domain/evidence-schema.yml`

## 两卡为什么必须分开

原文在 L116 说的是「拉斯科地区发现的首批岩画」——地点与画同时出场，但**能指认的对象有两个**：

- **地点**：拉斯科（Lascaux），岩画所在之处。→ 本卡。
- **作品**：洞窟内的壁画群，有题材、风格、年代、诠释争议（L118）。→ 已建 works 卡。

合并会毁掉两类事实：place 契约没有 `depicted_subject`、`visual_features`、`movability`；
work 契约没有 `country`、`administrative_context`。硬并成一张，必有一半字段是编造。

两卡之间由 `located_in` / `contains` 一对谓词相连（本卡写 `contains`，作品卡写 `located_in`）。
**注意 `located_in` 的 domain 不含 place**：原文没有说「拉斯科位于法国」，不能造 place→place 的边。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-lascaux-001 | lascaux | modern_name | ch01-prehistory | L116 | 拉斯科（Lascaux） | entity_identity_only | book_design-history-zh | — |
| evd-lascaux-002 | lascaux | place_type | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-lascaux-003 | lascaux | associated_works | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-lascaux-004 | lascaux | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-lascaux-005 | lascaux | historical_context | ch01-prehistory | L116 | 更准确地说要追溯到大约公元前40000年到公元前10000年 | source_claim | book_design-history-zh | — |
| evd-lascaux-006 | lascaux | historical_context | ch01-prehistory | L116 | 远早于新石器时代定居文化的开始 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | 「法国西南部」只修饰瓦隆蓬达尔克。拉斯科与它并列，但原文没有把该限定分给它 |
| coordinates / administrative_context / subregions | 未核对 | 原文未给 |
| place_type 的细化 | — | 只证到「岩画地点」。原文未称拉斯科为「洞穴」，名字括注 Lascaux 也不含地貌义 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| period_active | 未核对 | 图画年代不等于地点使用期 |
| historical_names / related_events / associated_persons / data_context / map_boundary | 未核对 | 原文未给 |

## 与作品卡的一处旧账，须一并修正

作品卡 `lascaux-cave-paintings` 的原文陈述里有一句：

> 拉斯科与佩什摩尔、哥姆洞穴同属**法国西南部瓦隆蓬达尔克一带**最早发现的一批岩画（L116）。

这句超出了原文：「法国西南部」在 L116 中只修饰瓦隆蓬达尔克，「一带」更是原文没有的空间关系。
建本卡时发现此问题，已在作品卡中改写为「原文将拉斯科与佩什摩尔、哥姆洞穴并列，与法国西南部的
瓦隆蓬达尔克同属首批发现的岩画」，只陈述并列，不共享地理限定。
`associated_works` 字段与本卡的 `contains` 边同指该作品，前者供人读，后者供图导。
