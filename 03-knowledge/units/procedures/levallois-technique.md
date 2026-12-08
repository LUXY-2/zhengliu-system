---
title: 勒瓦卢瓦技术
name_en: Levallois technique
type: procedure
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L75，「最早的工具」节"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 75
    line_end: 75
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
term_zh: 勒瓦卢瓦技术
tags: [石器工艺, 旧石器中期, 莫斯特]
---
# 勒瓦卢瓦技术

## 界定

一种对石核作预先修整、再一次性剥下预定形状石片的打制工序。本章把它作为莫斯特类型（Mode 3）的定义性特征。

**这个界定用的是通行解释，不是本章的原文。** L75 对工序只说了一句：将石芯「像龟甲一样通体磨光」。
「预先修整」「剥下预定形状石片」「一次性」三处均不见于原文，`action_name` 字段因此按原文措辞写，
本节保留通行解释只为便于阅读，引用时须以字段为准。

## 原文陈述

- Mode 3 即莫斯特类型，由阿舍利石器演变而来，「其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成」（L75）。
- 「该技术是一种系统的方法，它能将鳞片石石芯像龟甲一样通体磨光」（L75）。
- 该技术与穴居人有关；穴居人最初出现于 60 万至 35 万年前，考古学家认为其完全形成于此后 22 万年（L75）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| action_name | 以系统方法将鳞片石石芯像龟甲一样通体磨光的复杂工序 | L75 |
| name_en | Levallois technique | L75 括注 |
| inputs | 鳞片石石芯 | L75 |
| materials_used | 石（鳞片石） | L75；岩种原文未给 |
| process_steps | 将石芯像龟甲一样通体磨光 | L75，**原文只有这一步，未给分步次序** |
| step_attribution | 原文为概括性总述，非分步工序还原 | 对文本形态的判断，见下节 |
| outputs | 莫斯特类型（Mode 3）石器 | L75「Mode 3……由……勒瓦卢瓦技术……制作而成」 |
| operating_mechanism | 未核对 | 原文只给动作，未给机制 |
| developed_by | 未核对 | 原文未给发明者；也不得凭地名推定唯一发明者 |
| period_developed | 未核对 | 原文只给穴居人的共存年代，**未给技术本身的年代** |
| predecessor_procedures | 阿舍利石器工艺（Mode 2） | L75「由阿舍利石器演变而来」 |
| successor_procedures | 未核对 | 原文未给 |
| example_works | 莫斯特类型石器 | L75 |
| constraints | 未核对 | 原文未给 |
| quality_checks | 未核对 | 原文未给 |
| roles | 未核对 | 原文未给分工 |
| significance | 未核对 | 原文未评价该技术的意义 |
| historical_context | 与穴居人相关联 | L75「这种技术与穴居人有关」 |

## 证据强度的分界

原文对**产出**（龟甲状通体磨光的石核）说得清楚，对**步骤**一句未给。因此：

- 「石核被预先整形」是原文。
- 「先修整周边、再修整正面、最后一次剥片」这类分步，本章没有，写进来就是编造。
- `operating_mechanism` 与 `significance` 两栏是我从「通体磨光」推出来的，已在表内标「属推断」，不当作原文陈述使用。

## 关系

- 与 `莫斯特`：定义性特征关系。但莫斯特是缺口 `archaeological_culture`，无卡，故不写正式关系。
- 与 `手斧`（gap:artifact_type）：技术谱系上的前后关系（阿舍利→莫斯特），但手斧亦为缺口，不写。

## 验证状态

L6：仅本章一处，且原文给的是概括而非工序。`consensus: tentative`。若要做成可用的工序卡，须另找有分步记录的工艺文献——本章不足以支撑。
