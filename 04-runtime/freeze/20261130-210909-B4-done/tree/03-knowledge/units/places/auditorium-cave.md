---
title: 中央邦礼堂洞穴
name_en: Auditorium Cave
name_original: Auditorium Cave
type: place
sub_type: 岩石艺术地点（石刻）
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L114，本段唯一带数量级年代主张的一处；括注把洞名与邦名连写"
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
tags: [史前, 岩石艺术, 石刻, 印度]
---

# 中央邦礼堂洞穴

## 界定

原文在讨论「最古老的岩石文化」时提出的地点。它是 B4 五处里唯一带**数量级年代主张**的一处，
也是唯一在原文括注中被给出行政层级的一处。

但它同时也是最容易被读错的一处：**原文的年代主张，主语是「石刻」，不是这个洞穴。**

## 原文陈述

- 「在洞穴和岩石上描绘的日常生活尤其是狩猎的叙事性描述，被认为是人类制作的首批图像」（L114）。
- 「然而不是所有的早期图像都是绘画，有些是石刻」（L114）。
- 「许多学者称最古老的岩石文化是中央邦礼堂洞穴（Auditorium Cave state of Madhya Pradesh）的石刻」（L114）。
- 「他们认为这些石刻至少有290,000年的历史，并推断随着碳年代测定技术的精确化，其历史可能达到700,000年」（L114）。
- 「关于第一个史前岩石艺术的时代和位置，考古学家们仍然有争议」（L114）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 中央邦礼堂洞穴（Auditorium Cave） | L114 括注连写，译名据此合成 |
| historical_names | 未核对 | 原文只有一个中文译名与一个连写英文括注 |
| place_type | 岩石文化（石刻）的所在地 | L114 述语是「最古老的岩石文化是……的石刻」，未描述地貌 |
| country | 未核对 | 括注只到邦名，未言国别 |
| coordinates | 未核对 | 原文未给 |
| spatial_scope | 未核对 | 原文未给更大方位 |
| administrative_context | 中央邦（Madhya Pradesh） | L114 括注 state of Madhya Pradesh |
| subregions | 未核对 | 原文未给次级分区 |
| historical_context | 许多学者认为其石刻至少 290,000 年，并推断可能达 700,000 年 | L114，主语为石刻 |
| period_active | 未核对 | 原文给的是石刻年代，不是地点活跃期 |
| related_events | 未核对 | 原文未系于任何事件 |
| associated_persons | 未核对 | 原文只说「许多学者」，无具名人物 |
| associated_works | 未核对 | 原文只说「石刻」，未点名作品 |
| data_context | 年代主张处于争议中；原文同时说明首个史前岩石艺术的时代与位置仍有争议 | L114 |
| map_boundary | 未核对 | 原文无边界描述 |
| academic_significance | 许多学者称其为最古老的岩石文化所在 | L114 |

## 最容易犯的错：把 29 万年写成这个洞穴的年龄

原文的两个数字都是**石刻**的：

    他们认为这些石刻至少有290,000年的历史，并推断……其历史可能达到700,000年。

所以：

- 不能写「该洞穴有 29 万年历史」。洞穴的年龄（地质年龄）原文一字未提，而且与石刻年代无关。
- 不能写「该地岩画创作始于 29 万年前」。原文说的是石刻本身的年龄，没说创作起于何时。
- 不能把 70 万年写成事实。「并推断」+「随着……精确化」是两个未完成的条件，它是推测。

`period_active` 因此留空。这一栏空着不是没查，是**填进去就会变成主体错位**。

第二层限制同样要紧：29 万年是「许多学者」的主张，不是定论。原文紧接着自己交代了这批数据的处境——
「考古学家们仍然有争议」。所以本卡这一条只能到 `source_claim`。

## 关系

无正式关系。它与其他四处早期岩画地点是并列举例关系，原文未在它们之间建立任何归属或时序。

## 验证状态

L6：仅本章一段。`confidence: low` — 全卡 7 条证据中，4 条落在同一句（001–003、006），
且均来自同一段的前后两个分句，`independence_group` 相同，合证不提高印证度。
