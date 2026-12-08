---
title: 拉斯科
name_en: Lascaux
name_original: Lascaux
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116，六处并列句中的第四项"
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
tags: [史前, 旧石器晚期, 洞穴岩画, 法国]
relations:
  - relation_type: contains
    target: ../works/lascaux-cave-paintings.md
    target_type: work
    note: "该地点承载拉斯科洞窟壁画；壁画附着于洞壁，不可与其载体分离，故地点包含作品。两卡分建，不合并。"
    relation_source: explicit
    review_status: evidence_backed_relation
---

# 拉斯科

## 界定

**本卡是地点，不是作品。** 拉斯科（Lascaux）是岩画所在之处；洞窟里的壁画群是另一个对象，
已建卡 `works/lascaux-cave-paintings`。

同一处在原文里同时以「地点」和「画」出场（「拉斯科（Lascaux）……地区发现的首批岩画」），
但两类事实必须分家：place 契约没有 `depicted_subject`、`visual_features`、`movability`；
work 契约没有 `country`、`administrative_context`。合并成一张，必有一半字段靠编造。

## 原文陈述

- 「这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的
  阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」（L116）。
- 「这些地方的图画要比之前提到的其他地方的图画年代近得多」（L116）。
- 「学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前 40000 年到公元前 10000 年」（L116）。
- 「远早于新石器时代定居文化的开始」（L116）。

题材、风格、诠释争议（L118、L120+L126）**全部属于作品卡**，本卡不重复记录。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 拉斯科（Lascaux） | L116 |
| place_type | 岩画地点 | L116 并列句 |
| associated_works | 拉斯科洞窟壁画（works/lascaux-cave-paintings） | L116 把首批岩画归于该地；与作品卡对齐 |
| historical_context | 图画起源归于旧石器时代晚期，约公元前 40000–10000 年，远早于新石器定居文化 | L116 |
| country | 未核对 | 「法国西南部」只修饰瓦隆蓬达尔克 |
| spatial_scope | 未核对 | 原文未给方位或范围 |
| historical_names | 未核对 | 原文只给一个名称 |
| coordinates | 未核对 | 原文未给 |
| administrative_context | 未核对 | 原文未给 |
| subregions | 未核对 | 原文未给 |
| period_active | 未核对 | 图画年代不等于该地使用期 |
| related_events | 未核对 | 原文未给 |
| associated_persons | 未核对 | 原文只说「学者们」 |
| academic_significance | 未核对 | 「获得最多关注」不覆盖本处 |
| data_context | 未核对 | 原文未给 |
| map_boundary | 未核对 | 原文未给 |

## 与前身卡的一处旧账

作品卡 `lascaux-cave-paintings` 原先有一句：

> 拉斯科与佩什摩尔、哥姆洞穴同属**法国西南部瓦隆蓬达尔克一带**最早发现的一批岩画（L116）。

这句超出原文两次：「法国西南部」只修饰瓦隆蓬达尔克（见本卡 `country` 为何留空），
「一带」是原文没有的空间关系。建本卡时发现，已改写作品卡那一句为只陈述并列、不共享地理限定。
记录在此，是因为**同一处两卡**最容易各写一半、互相矛盾；发现即修，不留给下一个人。

## 关系

- **contains** → `works/lascaux-cave-paintings`（拉斯科洞窟壁画）。地点包含作品：画面附着于洞壁，
  不能与载体分离。反向在作品卡写 `located_in`。
- 与其余五处为并列，非包含。谓词表无「并列」，故不建边。

`located_in` 目前 domain 只有 `work`、range 只有 `place`，**故意不含 place→place**：
原文没有说「拉斯科位于法国」，且「法国西南部」在 ledger 里不是对象，写了也没有可指的终点。
国别写进字段，不建边。

## 验证状态

L6：仅本章一句。`confidence: low`。
与作品卡的对应关系有两处独立依据（两卡同以 L116 为源），但**不是两条独立证据**——
同一句不能既证地点又证作品再算两次。`independence_group` 相同即说明这一点。
