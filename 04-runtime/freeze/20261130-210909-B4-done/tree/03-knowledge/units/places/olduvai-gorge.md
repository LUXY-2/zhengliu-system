---
title: 奥杜韦峡谷
name_en: Olduvai Gorge
name_original: Olduvai Gorge
type: place
sub_type: 遗址
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L38，「最早的工具」节"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 38
    line_end: 38
created: 2026-11-30
updated: 2026-11-30
confidence: medium
consensus: tentative
source_count: 1
last_verified: 2026-11-30
review_due: 2027-05-30
version: 1
evidence_status: unverified
status_source: derived
verification_level: L6
tags: [史前, 坦桑尼亚, 考古遗址, 奥杜韦]
relations:
  - relation_type: discovery_site_of
    target: ../persons/louis-leakey.md
    target_type: person
    note: "利基在 20 世纪 30 年代于此发现第一批奥杜韦类型工具"
    relation_source: explicit
    review_status: evidence_backed_relation
---

# 奥杜韦峡谷

## 界定

坦桑尼亚境内的峡谷遗址。两个身份并存：**奥杜韦文化的命名地**，以及**第一批奥杜韦类型工具的发现地**。二者不是同一件事，本卡分别记录。

## 原文陈述

- 奥杜韦文化「得名于坦桑尼亚的奥杜韦峡谷」（L38）。
- 路易斯·利基 20 世纪 30 年代在此发现第一批该类型工具（L38）。
- 奥杜韦文化在东非繁盛后传播到南非；南亚、西南亚与欧洲多地亦发现同类工具（L40）——这是文化的分布，不是本遗址的范围，故不计入本卡 `spatial_scope`。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 奥杜韦峡谷（Olduvai Gorge） | L38 |
| place_type | 峡谷／考古遗址 | L38 称「峡谷」 |
| country | 坦桑尼亚 | L38 |
| national_context | 东非 | L40「在东非繁盛起来」 |
| spatial_scope | 未核对 | 原文只给「峡谷」，未给长度、面积或界线 |
| historical_context | 奥杜韦文化以此外观命名；同类工具在此首次被识别 | L38 |
| associated_persons | 路易斯·利基（发现者） | L38 |
| coordinates | 未核对 | 原文未给 |
| administrative_context | 未核对 | 原文只到国名 |
| subregions | 未核对 | 原文未给 |
| related_events | 未核对 | 1930 年代的发现无具体年份，不足以建 event 卡 |
| associated_works | 未核对 | 本遗址的关联作品原文未点名（图1.01 砍斫器出自埃塞俄比亚玛卡龚杜雷，与本遗址无关，见「容易搞错的一处」） |
| periods_active | 未核对 | 原文给的是文化年代（260 万–170 万年前），不是遗址使用年代 |

## 容易搞错的一处

本章把「奥杜韦」同时用于文化名、工具类型名、遗址名。三者不可互替：

- **奥杜韦文化**（Oldowan）：考古学文化 → 当前为缺口 `archaeological_culture`，不得建卡。
- **奥杜韦砍斫器**：器类 → 缺口 `artifact_type`，不得建卡。
- **奥杜韦峡谷**：地点 → 本卡。

图1.01 的实物出自埃塞俄比亚玛卡龚杜雷，与坦桑尼亚的命名遗址是两个地方。若把图1.01 挂到本卡，就是错的。

## 关系

- 与 `路易斯·利基`（person）：发现者关系，原文明确。
- 与 `奥杜韦文化`：命名关系。但该对象为缺口，无卡，故不写正式关系，只在正文记。

## 验证状态

L6：仅本章一处。国名与地名出自原书，未核到地理志或遗址登记。`consensus: tentative`。
