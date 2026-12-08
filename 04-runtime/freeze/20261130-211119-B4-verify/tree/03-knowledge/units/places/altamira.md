---
title: 阿尔塔米拉
name_en: Altamira
name_original: Altamira
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116，六处并列句中的第五项；与卡斯蒂约共用「西班牙北部」限定"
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
tags: [史前, 旧石器晚期, 洞穴岩画, 西班牙]
---

# 阿尔塔米拉

## 界定

六处岩画地点之一，是其中**唯一在原文里明确带国别限定的两处之一**（另一处是卡斯蒂约）。

原文：「……和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」。
「西班牙北部的」是前置定语，管到「卡斯蒂约」为止，即**同时修饰两处**；「地区」是两处的合称，
不是第三个对象。

## 原文陈述

- 「这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的
  阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」（L116）。
- 「学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前 40000 年到公元前 10000 年」（L116）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 阿尔塔米拉（Altamira） | L116 |
| place_type | 岩画地点 | L116 并列句 |
| country | 西班牙 | L116「西班牙北部的」 |
| spatial_scope | 西班牙北部 | L116，与卡斯蒂约共用这一条限定 |
| historical_context | 图画起源归于旧石器时代晚期，约公元前 40000–10000 年 | L116 |
| administrative_context | 未核对 | 「北部」是方位，不是行政区划 |
| coordinates | 未核对 | 原文未给 |
| subregions | 未核对 | 原文未给 |
| historical_names | 未核对 | 原文只给一个名称 |
| period_active | 未核对 | 图画年代不等于该地使用期 |
| related_events | 未核对 | 原文未给 |
| associated_persons | 未核对 | 原文只说「学者们」 |
| associated_works | 未核对 | 无单独作品卡 |
| academic_significance | 未核对 | 「获得最多关注」只属瓦隆蓬达尔克 |
| data_context | 未核对 | 原文未给 |
| map_boundary | 未核对 | 原文未给 |

## 为什么「北部」进 spatial_scope 而不进 administrative_context

「西班牙北部」是方位描述，不是建制名称——它不对应任何省、自治区或市镇。
若填进 `administrative_context`，就等于把方位升格为行政区划，以后按行政区划检索会误命中。
`spatial_scope` 是「空间范围」，方位放这里才对。`administrative_context` 因此留空。

## 一条限定，不是两条证据

本卡与 `el-castillo` 的 `country` 引的是**同一串文字**。原文只有一条限定，
两卡各写一次只是为了各自可读；合起来仍只等于原文一句话。

因此：本卡与卡斯蒂约之间**不存在**「两条独立证据互相印证」这回事。
`independence_group` 两卡相同，就是防止有人把它当成双重印证。

也不能为了制造独立性去改换引用切片（本卡引前半、卡斯蒂约引后半）。那样做会得出
「两处的地理归属由两条独立证据支持」的假结论——实际上是一条定语管了两个人。

## 关系

无正式关系。与其余五处并列。
与卡斯蒂约的关系是「共受一条定语修饰」，这不是本体关系，谓词表里没有对应项，不建边。

## 验证状态

L6：仅本章一句。国别出自原书，未核到地理志。`confidence: low`。
