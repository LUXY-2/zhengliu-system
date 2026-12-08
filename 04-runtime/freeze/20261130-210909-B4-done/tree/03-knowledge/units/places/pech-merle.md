---
title: 佩什摩尔
name_en: Pech Merle
name_original: Pech Merle
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116，六处并列句中的第二项"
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
tags: [史前, 旧石器晚期, 洞穴岩画]
---

# 佩什摩尔

## 界定

原文所列六处岩画地点之一，在句中是**纯并列项**：除名称与「首批岩画」这一共同述语外，
原文没有给它任何单独属性——没有国别、没有方位、没有规模、没有单独的年代。

本卡因此是全批最薄的一张。**薄是实测结果，不是没查。**

## 原文陈述

- 「这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的
  阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」（L116）。
- 「这些地方的图画要比之前提到的其他地方的图画年代近得多」（L116）。
- 「学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前 40000 年到公元前 10000 年」（L116）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 佩什摩尔（Pech Merle） | L116 |
| place_type | 岩画地点 | L116 并列句 |
| historical_context | 图画起源归于旧石器时代晚期，约公元前 40000–10000 年，比上文诸地更晚 | L116 |
| country | 未核对 | 原文的「法国西南部」只修饰瓦隆蓬达尔克 |
| spatial_scope | 未核对 | 原文未给方位或范围 |
| historical_names | 未核对 | 原文只给一个名称与一个英文括注 |
| coordinates | 未核对 | 原文未给 |
| administrative_context | 未核对 | 原文未给 |
| subregions | 未核对 | 原文未给 |
| period_active | 未核对 | 图画年代不等于该地使用期 |
| related_events | 未核对 | 原文未给 |
| associated_persons | 未核对 | 原文只说「学者们」 |
| associated_works | 未核对 | 无单独作品卡，原文未点名作品 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| data_context | 未核对 | 原文未给 |
| map_boundary | 未核对 | 原文未给 |

## 最容易犯的错：给它补一个「法国」

佩什摩尔与瓦隆蓬达尔克并列出现，很自然会以为它也属法国西南部。但原句是：

    ……发现于法国西南部的瓦隆蓬达尔克（…）的岩画，这是佩什摩尔（…）、拉斯科（…）……

「法国西南部」这个定语挂在瓦隆蓬达尔克上，并列项只是被「这是……首批岩画」这一述语统摄。
把地理限定分给并列项，等于把一句话读成六句话。

真实的地理事实（佩什摩尔确在法国多尔多涅省）不构成本章的断言。本系统只记本章说了什么。
若日后引入外部地理源，应作为**另一个** `source_id` 的证据行补入，而不是在这里直接写「法国」。

## 关系

无正式关系。与其余五处并列，非包含、非从属。

## 验证状态

L6：仅本章一句。`confidence: low` — 全卡 5 条证据、3 条落在同一字段，且来自同一句的同两个分句，
合证不提高印证度（`independence_group` 相同）。
