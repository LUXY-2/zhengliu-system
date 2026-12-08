---
title: 丹麦国家博物馆
name_en: National Museum of Denmark
name_original: Nationalmuseet
type: institution
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L81，「最早的工具」节"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 81
    line_end: 81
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
tags: [博物馆, 丹麦, 三时代系统]
relations: []
---
# 丹麦国家博物馆

## 界定

哥本哈根的国立博物馆。本章只记一件事：19 世纪中叶，丹尼尔·威尔逊在此按三时代系统重排古器陈列。

## 一处推论，只作读法不入字段

原文说威尔逊「在丹麦国家博物馆模仿了托姆森的古器排列方式」。由此可以读出一层意思：
三时代系统在这里从**纸上的分类法**变成了**可观看的陈列次序**。这是本章唯一能看出
「知识以空间形式被组织」的地方。

但这句话**没有一句原文支撑**——原文既没说该馆的陈列有何意义，也没说它是「第一个」或「典范」。
按 `unknown_policy`，推论可写进正文当读法，不能写进字段当事实（字段值会被下游当断言引用）。
故 `academic_significance` 记「未核对」，本段保留作为阅读提示。

## 原文陈述

> 「在苏格兰，考古学家丹尼尔·威尔逊(Daniel Wilson, 1816—1892年)以三时代系统为依据，在丹麦国家博物馆模仿了托姆森的古器排列方式，并于1851年发表了一本专著。」（L81）

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| official_name | 未核对 | 原文只给中文译名 |
| name_zh | 丹麦国家博物馆 | L81 |
| institution_type | 博物馆 | 由名称「博物馆」字面析出，非原文断言 |
| location | 丹麦 | 由名称「丹麦」字面析出；原文未给所在城市 |
| functions | 按托姆森式排列方式陈列古器 | L81「模仿了托姆森的古器排列方式」 |
| collections | 古器（原文用语；上下文为史前古器物） | L81 |
| associated_persons | 丹尼尔·威尔逊（在此模仿托姆森排列方式）；托姆森（其排列方式被模仿） | L81 |
| founding_year | 未核对 | **原文未给** |
| active_period | 未核对 | 原文未给 |
| parent_institution | 未核对 | 原文未给 |
| representative_holdings | 未核对 | 原文未给具体藏品 |
| catalogue_identifiers | 未核对 | 原文未给 |
| publishing_roles | 未核对 | 原文未给 |
| access_conditions | 未核对 | 原文未给 |
| digital_access | 未核对 | 原文未给 |
| associated_works | 未核对 | 原文未说该馆藏有某件作品；威尔逊的专著是他所著，不是馆藏 |
| preservation_role | 未核对 | 原文未给 |
| geographic_boundary | 未核对 | 原文未给 |
| academic_significance | 未核对 | 原文只记威尔逊在此模仿托姆森排列方式，**未评价该馆的学术地位**；原值「分类法变成陈列法的场所」是推论，已降为下方正文 |

## 为什么 confidence 是 low

这张卡只有一个断言，且断言的对象是「威尔逊在此做了某事」，博物馆自身的历史（成立、馆藏、职能）一项都没有。按 `admission.yml` 的 Q1（来源是否作出超出「名字」的陈述），本卡勉强通过——有「重排陈列」这一陈述；但 Q3（与既有知识元是否可明确区分）只能靠名称区分。

因此判 `low` / `tentative`。若后续章节没有更多材料，这张卡应当合并进三时代系统卡，而不是独立存在。

## 关系

- **原有一条 `applies → 三时代系统` 已于 2026-11-30 撤下。** 关系判读当时给的结论是 pending，
  理由是方向误置：原文「丹尼尔·威尔逊……在丹麦国家博物馆模仿了托姆森的古器排列方式」里，
  施动者是威尔逊（个人），博物馆是**场所**不是施用者。已按判读建议改挂到人物侧
  （`persons/daniel-wilson.md` 的 `applies → three-age-system`），本卡不再持有该边。
  判读记录保留为 rejected，见 `03-knowledge/evidence/_relation_reviews.jsonl` 的同 edge_id 条。
  机构—陈列的关系（term → institution）已登记为候选谓词 `installed_in`，本章仅此一例，暂不开。

## 验证状态

L6：仅本章一处。馆名、成立年、馆藏范围均未核到官方来源。`consensus: tentative`。
