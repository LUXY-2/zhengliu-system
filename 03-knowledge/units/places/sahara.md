---
title: 撒哈拉沙漠
name_en: 未核对（原文未给外文名）
type: place
sub_type: 岩画集中地
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L126 后半可读部分；前半句译文损坏，未采用"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 126
    line_end: 126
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
tags: [史前, 岩画, 北非, 畜牧]
relations:
  - relation_type: has_part
    target: ../places/tassili-n-ajjer.md
    target_type: place
    note: "撒哈拉沙漠含阿杰尔高原，原文以「特别是阿杰尔高原」标出这一突出部分"
    relation_source: inferred
    review_status: pending_relation
---

# 撒哈拉沙漠

## 界定

北非的沙漠地带，原文在此讨论欧洲旧石器洞穴壁画**之后**的绘画。
它是 B4 里唯一带明确历史时期（公元前 2500—1500）的一处，也是唯一给出题材判断（畜牧）的一处。

它的边界必须守住两点：**「最好的例子」不在沙漠整体，而在阿杰尔高原；年代属于绘画，不属于沙漠。**

## 原文陈述

- 「欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子」（L126）。
- 「它们可以追溯到公元前2500年至公元前1500年」（L126）。
- 「与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物，但是它们表现的是人类畜牧的情景而不是狩猎的情景」（L126）。
- 「因为到这时，畜牧是北非该地区的重要活动」（L126）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 撒哈拉沙漠 | L126，原文只给中文名 |
| historical_names | 未核对 | 原文只有一个译名 |
| place_type | 这类绘画「最好的例子」所在范围 | L126，评价对象是绘画而非地貌 |
| country | 未核对 | 撒哈拉跨多国，原文只说「北非该地区」 |
| coordinates | 未核对 | 原文未给 |
| spatial_scope | 北非 | L126「北非该地区」 |
| administrative_context | 未核对 | 原文未给任何建制 |
| subregions | 未核对 | 原文只点出阿杰尔高原一处，该处另建卡，不在此列 |
| historical_context | 其绘画可追溯到公元前 2500 年至公元前 1500 年；题材为畜牧情景而非狩猎情景 | L126，主语为绘画 |
| period_active | 未核对 | 原文给的是绘画年代，不是沙漠作为地点的活跃期 |
| related_events | 未核对 | 原文未系于任何事件 |
| associated_persons | 未核对 | 原文未给创作者 |
| associated_works | 其中「最好的例子」位于阿杰尔高原 | L126「特别是阿杰尔高原」 |
| data_context | 未核对 | 原文未交代材料或测年情况 |
| map_boundary | 未核对 | 原文无边界描述 |
| academic_significance | 原文称在此范围可找到这类绘画「最好的例子」 | L126 |

## 最容易犯的错之一：把「最好的例子」放在整个撒哈拉

原句是「在撒哈拉沙漠**特别是**阿杰尔高原可以找到这些绘画的最好的例子」。
「特别是」是限定词：撒哈拉是范围，阿杰尔高原是其中被点出的那一处。

- 写「最好的例子在撒哈拉沙漠」会与高原卡抢同一句断言，并且抹掉了原文的层级。
- 正确分工：本卡记「在此范围可找到这类绘画」，高原卡记「最好的例子在该处」。

## 最容易犯的错之二：把三个年代排成一条时间线

L114 的中央邦礼堂洞穴是 290,000 年，本卡是公元前 2500—1500 年，相差两个数量级。
但原文**没有**比较过这两者——它们分属两个不同对象（印度石刻／北非畜牧图像）。

原文给出的唯一时序判断是「欧洲旧石器时代的洞穴壁画**之后**」，比较项是欧洲洞穴壁画。
把印度石刻、欧洲洞穴壁画、撒哈拉绘画三者排成一条时间线，是本库读者最顺手的误读，
不是原文的断言。谓词表里 `precedes` 仍在 candidates 未启用，此处也不存在可建的边。

同样地，`period_active` 留空：公元前 2500—1500 是「它们」（绘画）的年代，不是这片沙漠的活跃期。

## 关系

- 与 `places/tassili-n-ajjer.md`：`has_part`（整体 → 部分）。2026-11-30 补建，谓词 `part_of / has_part` v0.2 新开。
  判读为 **pending**：原文「撒哈拉沙漠特别是阿杰尔高原」只给出语用预设，没有显式的包含陈述。
  理由与翻案条件写在阿杰尔高原卡的关系段，两卡不重复记两套判据。

## 验证状态

L6：仅本章一句四小句。`confidence: low` — 7 条证据全部出自同一句，`independence_group` 相同，
且与阿杰尔高原卡共用 004 那一串文字，两卡合证亦称不上两条独立来源。
