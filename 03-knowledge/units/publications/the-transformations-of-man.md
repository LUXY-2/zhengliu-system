---
title: 人类进化过程
name_en: The Transformations of Man
name_original: The Transformations of Man
type: publication
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L16，「简介」节"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 16
    line_end: 16
created: 2026-11-30
updated: 2026-11-30
confidence: medium
consensus: tentative
source_count: 1
last_verified: 2026-11-30
review_due: 2027-05-30
version: 1
evidence_status: source_backed
status_source: derived
verification_level: L6
tags: [芒福德, 文明, 文化]
---
# 人类进化过程

## 界定

刘易斯·芒福德的著作，本章引以区分「文明」与「文化」。

## 原文陈述

原文只有一句，但这句话承载了两个术语的定义来源：

> 「刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现，将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者组成的小社会，而这些小社会在石器时代定居生活开始前就已消亡。」（L16）

据此：

- 文明 = 与早期文明相关的活动之表现。
- 文化 = 与「组织化生活方式」的分离；此处的组织化生活方式指狩猎采集者的小社会。
- 二者不是同一层级的对立，芒福德把文化放在定居之前。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| title_original | The Transformations of Man | L16 括注 |
| publication_type | 专著 | 原文称「一书」 |
| author | 刘易斯·芒福德（Lewis Mumford） | L16 |
| core_arguments | 文明与文化分属两个层面；文化的载体是定居之前的狩猎采集小社会 | L16 |
| key_concepts_introduced | 文明／文化之分（本章采用其定义） | L16 |
| publisher | 未核对 | 原文未给 |
| publication_place | 未核对 | 原文未给 |
| publication_year | 未核对 | **原文未给**。不得据常识填入 |
| language | 未核对 | 本章为中译本转引，原文语言未言明 |
| isbn / doi / worldcat | 未核对 | 无 |
| contents | 未核对 | 仅知涉及人类进化与文明起源 |
| impact | 未核对 | 原文未讨论其接受史 |
| bibliographic_boundary | 未核对 | 版次不明 |

## 一个必须留着的空

`publication_year` 是空的。芒福德的这本书有通行出版年，但**本章没写**，按 `unknown_policy` 不能补。这也让本卡无法满足「书目身份」的最严格解释——`bibliographic_identity` 在本卡只由作者 + 题名两项支撑，出版项缺。

判定树 ⑦ 要求 `text_form` + `bibliographic_identity`。本卡通过，但属于**弱通过**：如果今后把 `bibliographic_identity` 收紧为「作者 + 出版者 + 年份三项齐全」，本卡会掉出 publication。这是当前契约的一个待定边界，记在 `04-runtime/type-misfits.md`。

## 关系

- 与 `刘易斯·芒福德`（`persons/lewis-mumford`）：著者关系。**人物卡已建，但称不上正式边**——
  谓词表里没有「著者」类谓词。`proposes` / `proposed_by` 是「提出观点」，用于
  `christopher-stringer --proposes--> out-of-africa` 这一类；把它借用到这里，等于说
  芒福德「提出」了这本书，语义不对。故只落文字，并在 `01-domain/predicates.yml` 的候选池
  登记 `authored_by`（publication → person），本章仅此一例，暂不开。

> 这是「缺谓词」而非「缺对象」的一例：对象（芒福德卡）已经在了，缺的是能表达书与人关系的边型。
> 与 `out-of-africa` 当初的情况正好相反，那一次缺的是对象（斯特林格卡未建）。

## 验证状态

L6：仅本章一处引文，且是转引。`consensus: tentative`。
