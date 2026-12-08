# 证据表：哥姆洞穴（font-de-gaume）

- ku_id：`font-de-gaume`（`03-knowledge/units/places/font-de-gaume.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：全部证据出自 L116 一句，本表只取属于哥姆洞穴的分片。
- 契约：`01-domain/evidence-schema.yml`

## 名称问题（已登记，不许擅自修）

原文写作「哥姆洞穴（Font-de-Gaume）」。中文名与括注**不对应**：
「哥姆」只是 Font-de-Gaume 音节的一个残片，且「洞穴」是译者加的类名，不是原名的一部分。

- 按纪律：中文名**照录**，括注**照录**进 `name_en` 与 `aliases`，不改写成通行译名。
- 这条已登记在 `01-domain/batch-plan.yml` 的 `known_source_errors`（第 6 条）。
- 本卡因此在正文字段里写「原文作哥姆洞穴，括注 Font-de-Gaume；中文名与括注不对应，属译名残片」，
  而不是悄悄改成「丰德戈姆洞」。改名须等 P4 统一裁决。

## 本卡能证什么

原文对哥姆洞穴同样只有并列出现一处，「获得最多关注」「法国西南部」「西班牙北部」均不覆盖它。
唯一比佩什摩尔多出的一点：名称本身含「洞穴」，故 `place_type` 可写「洞穴」，
但依据是**名称用字**而非原文的地貌判定，须在证据行的 stance 里写明是部分支持。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-font-de-gaume-001 | font-de-gaume | modern_name | ch01-prehistory | L116 | 哥姆洞穴（Font-de-Gaume） | entity_identity_only | book_design-history-zh | — |
| evd-font-de-gaume-002 | font-de-gaume | place_type | ch01-prehistory | L116 | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | source_claim | book_design-history-zh | — |
| evd-font-de-gaume-003 | font-de-gaume | historical_context | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期 | source_claim | book_design-history-zh | — |
| evd-font-de-gaume-004 | font-de-gaume | historical_context | ch01-prehistory | L116 | 远早于新石器时代定居文化的开始 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| country | 未核对 | 「法国西南部」只修饰瓦隆蓬达尔克，不覆盖并列项 |
| coordinates / administrative_context / subregions | 未核对 | 原文未给 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| period_active | 未核对 | 图画年代不等于地点使用期 |
| related_events / associated_persons / associated_works / data_context / map_boundary | 未核对 | 原文未给 |

## 一处容易越界

「洞穴」不是原文对它的分类，只是中文译名里的一个字。若据此称它为「洞穴遗址」，
就从「名称用字」跳到了「考古类型判定」。本卡 `place_type` 只写「洞穴」，不写「洞穴遗址」「岩画洞窟」，
并在此注明依据来自名称而非判定。
