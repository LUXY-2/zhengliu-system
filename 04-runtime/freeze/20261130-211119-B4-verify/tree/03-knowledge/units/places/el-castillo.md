---
title: 卡斯蒂约
name_en: El Castillo
name_original: El Castillo
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116，六处并列句中的末项；与阿尔塔米拉共用「西班牙北部」限定"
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

# 卡斯蒂约

## 界定

六处岩画地点中的末项。与阿尔塔米拉共用「西班牙北部」这一前置限定，是本批唯一一对
**共享同一条地理限定**的对象。

## 原文陈述

- 「这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的
  阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画」（L116）。
- 「学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前 40000 年到公元前 10000 年」（L116）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 卡斯蒂约（El Castillo） | L116 |
| place_type | 岩画地点 | L116 并列句 |
| country | 西班牙 | L116「西班牙北部的」 |
| spatial_scope | 西班牙北部 | L116，与阿尔塔米拉共用这一条限定 |
| historical_context | 图画起源归于旧石器时代晚期，约公元前 40000–10000 年 | L116 |
| administrative_context | 未核对 | 「北部」是方位，不是行政区划 |
| subregions | 未核对 | 「地区」是两处合称，未给两处之间的空间关系 |
| coordinates | 未核对 | 原文未给 |
| historical_names | 未核对 | 原文只给一个名称 |
| period_active | 未核对 | 图画年代不等于该地使用期 |
| related_events | 未核对 | 原文未给 |
| associated_persons | 未核对 | 原文只说「学者们」 |
| associated_works | 未核对 | 无单独作品卡 |
| academic_significance | 未核对 | 「获得最多关注」只属瓦隆蓬达尔克 |
| data_context | 未核对 | 原文未给 |
| map_boundary | 未核对 | 原文未给 |

## 「地区」不能被实体化成第三个地点

原文是「西班牙北部的阿尔塔米拉及卡斯蒂约**地区**」。「地区」在这里是两处的合称，
用来收束这个并列短语，**不是一个新地点**。

最容易犯的错是顺手建一个「阿尔塔米拉及卡斯蒂约地区」的对象——那样会凭空多出一个
原文并不指认的知识元，而且它会同时与两处产生「包含」关系，把图谱搅乱。

同理，`subregions` 必须留空：原文没有说卡斯蒂约在阿尔塔米拉之内，也没有说反之。
两处共享一条定语，不等于一处包含另一处。

## 一条限定，不是两条证据

本卡与 `altamira` 的 `country` 引同一串文字。原文只有一条限定；两卡各写一次只为可读，
合起来仍只等于原文一句话。两卡 `independence_group` 相同，即说明不构成双重印证。
**不得**通过改换引用切片来制造「两条独立证据」的假象。

## 关系

无正式关系。与其余五处并列。
与阿尔塔米拉是「共受一条定语修饰」，不是本体关系，不建边。

## 验证状态

L6：仅本章一句。国别出自原书，未核到地理志。`confidence: low`。
