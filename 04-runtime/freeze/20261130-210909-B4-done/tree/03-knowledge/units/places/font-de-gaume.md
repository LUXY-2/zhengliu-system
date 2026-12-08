---
title: 哥姆洞穴
name_en: Font-de-Gaume
name_original: Font-de-Gaume
aliases:
  - 丰德戈姆洞（通行译名，非原文所给，未采用）
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116，六处并列句中的第三项"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 116
    line_end: 116
created: 2026-11-30
updated: 2026-11-30
confidence: low
consensus: tentative
source_count: 1
last_verified: 2026-11-30
review_due: 2027-05-30
version: 1
evidence_status: source_backed
status_source: derived
verification_level: L6
tags: [史前, 旧石器晚期, 洞穴岩画, 译名问题]
---

# 哥姆洞穴

## 界定

原文所列六处岩画地点之一。名称在本批里最特殊：**中文名与英文括注不对应。**

原文作「哥姆洞穴（Font-de-Gaume）」。「哥姆」只是 Font-de-Gaume 音节的一个残片，
「洞穴」是译者加的类名，不在原名里。通行译名是「丰德戈姆洞」，但原文没这么译。

## 译名处理（按纪律，不擅自改）

- 中文名**照录**「哥姆洞穴」，`title` 不改。
- 括注**照录**进 `name_en` / `name_original`。
- 通行译名「丰德戈姆洞」写入 `aliases` 并标注「非原文所给，未采用」——**记录不等于采用**。
- 该问题已登记在 `01-domain/batch-plan.yml` 的 `known_source_errors`（第 6 条）。
- 改名须等 P4 统一裁决。在此之前，任何一张卡、任何一条断言都不得使用「丰德戈姆洞」作为指称。

## 原文陈述

- 「这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的
  阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」（L116）。
- 「学者们将它们的起源归于旧石器时代晚期」（L116）。
- 「远早于新石器时代定居文化的开始」（L116）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 哥姆洞穴（Font-de-Gaume） | L116，中文名与括注不对应，照录 |
| place_type | 洞穴／岩画地点 | 「洞穴」来自译名用字；「岩画地点」来自并列句 |
| historical_context | 图画起源归于旧石器时代晚期，远早于新石器时代定居文化 | L116 |
| country | 未核对 | 「法国西南部」只修饰瓦隆蓬达尔克 |
| spatial_scope | 未核对 | 原文未给方位 |
| historical_names | 未核对 | 原名与译名同处给出，无更早名称 |
| coordinates | 未核对 | 原文未给 |
| administrative_context | 未核对 | 原文未给 |
| subregions | 未核对 | 原文未给 |
| period_active | 未核对 | 图画年代不等于该地使用期 |
| related_events | 未核对 | 原文未给 |
| associated_persons | 未核对 | 原文只说「学者们」 |
| associated_works | 未核对 | 无单独作品卡 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| data_context | 未核对 | 原文未给 |
| map_boundary | 未核对 | 原文未给 |

## 名称用字不等于类型判定

本卡 `place_type` 写「洞穴」，依据是**译名里的两个字**，不是原文的地貌描述——原文只称这些地方
「发现了首批岩画」，从没说它们是洞穴。因此：

- 写「洞穴」可以（名称用它），写「洞穴遗址」不行（那是考古类型判定）。
- `sub_type` 取「岩画地点」而不取「洞穴遗址」，同理。
- `scope` 上这条依据在证据行里被判为 `partially_supports`，不是 `supports`——因为它一半来自
  名称、一半来自并列句，两个来源不同性质。

## 关系

无正式关系。与其余五处并列。

## 验证状态

L6：仅本章一句。`confidence: low` — 4 条证据，其中 2 条同字段、同句。
译名问题属原文缺陷，不属本卡缺陷，但会影响任何基于本卡名称的检索与对齐，故单独记在此。
