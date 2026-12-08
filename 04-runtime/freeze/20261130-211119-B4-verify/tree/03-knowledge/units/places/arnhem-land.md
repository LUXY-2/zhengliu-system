---
title: 阿纳姆地
name_en: Arnhem Land
name_original: Arnhem Land
type: place
sub_type: 岩石艺术富集区
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L114，本段末句；数量表述带「不夸张地说」这一修辞标记"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 114
    line_end: 114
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
tags: [史前, 岩石艺术, 原住民, 澳大利亚]
---

# 阿纳姆地

## 界定

澳大利亚北部岩石艺术富集的地区，是 L114 里描述最具体的一处——也是全部 B4 对象中
唯一给出**数量**的一处。

数量正是它的风险所在：原文用了一个自带的修辞标记，提醒读者这不是测量。

## 原文陈述

- 「澳大利亚北部阿纳姆地（Arnhem Land）的岩石艺术尤其丰富」（L114）。
- 「在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画」（L114）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 阿纳姆地（Arnhem Land） | L114 括注，一对一 |
| historical_names | 未核对 | 原文只有一个译名与一个英文括注 |
| place_type | 岩石艺术富集区 | L114「岩石艺术尤其丰富」 |
| country | 澳大利亚 | L114「澳大利亚北部」 |
| coordinates | 未核对 | 原文只到「北部」 |
| spatial_scope | 澳大利亚北部 | L114 |
| administrative_context | 未核对 | 原文未给领地或州名 |
| subregions | 未核对 | 原文未给次级分区 |
| historical_context | 发现数百处遗迹、上千幅图画，其中大多数是绘画 | L114 |
| period_active | 未核对 | 原文未给任何年代，连相对年代也没有 |
| related_events | 未核对 | 原文未系于任何事件 |
| associated_persons | 原住民艺术家（群体指称） | L114，原文未给族属名或具名人物 |
| associated_works | 未核对 | 原文只说「遗迹」「图画」，未点名作品 |
| data_context | 数量表述带「不夸张地说」这一修辞标记，属修辞而非统计 | L114 |
| map_boundary | 未核对 | 原文无边界描述 |
| academic_significance | 原文称其岩石艺术尤其丰富 | L114 |

## 最容易犯的错：把「上千幅」当成统计数字

    在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画。

三处必须停手：

1. **「不夸张地说」** 是原文自带的修辞标记。作者是在声明「我这句是夸张说法、但请别当我在吹」，
   而不是在报告一个已清点的数字。把它当统计值引用，等于把修辞读成测量。
2. **「数百处遗迹」与「上千幅图画」单位不同**：前者是遗址点数，后者是图像数。二者不可相加，
   也不可相除得出「每处平均几幅」——原文没有给这个比值，算出来就是编的。
3. **「大多数都是绘画」意味着少数不是绘画。** 这与 L114 开头「不是所有的早期图像都是绘画，
   有些是石刻」正好对上：同一段里绘画与石刻并存。不能把阿纳姆地写成纯绘画区。

另有一条不显眼但必须守住的：「原住民艺术家们」是**群体指称**。原文没给任何族名、语族或人名，
本卡因此只记到群体层面，不生成人物卡，也不补族属。

## 关系

无正式关系。与中央邦礼堂洞穴、欧莱里并列举例，原文未在其间建立归属或时序。
「原住民艺术家」不是已入册对象，故不建 `created_by` 一类边。

## 验证状态

L6：仅本章一句两分句。`confidence: low` — 8 条证据中 4 条落在同一分句（005、006、008 与 004 同段同句），
`independence_group` 相同，合证不提高印证度。
