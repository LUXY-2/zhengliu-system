---
title: 阿杰尔高原
name_en: 未核对（原文未给本名）
type: place
sub_type: 岩画地点
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L126 后半，以「特别是」从撒哈拉整体中单列"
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
tags: [史前, 岩画, 撒哈拉, 畜牧]
relations:
  - relation_type: part_of
    target: ../places/sahara.md
    target_type: place
    note: "原文以「撒哈拉沙漠特别是阿杰尔高原」并举，阿杰尔高原为撒哈拉范围内的突出者"
    relation_source: inferred
    review_status: pending_relation
---

# 阿杰尔高原

## 界定

撒哈拉沙漠中被原文用「特别是」单独点出的地点，是这类绘画「最好的例子」的所在。

本卡的立足点只有三个字——「特别是」。原文没有给它任何独立描述：没有位置细化、
没有单列年代、没有形制清单。**它比撒哈拉卡多的，只有「最好」这个落点。**

## 原文陈述

- 「欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子」（L126）。
- 「它们可以追溯到公元前2500年至公元前1500年」（L126）。
- 「与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物，但是它们表现的是人类畜牧的情景而不是狩猎的情景」（L126）。
- 「因为到这时，畜牧是北非该地区的重要活动」（L126）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| modern_name | 阿杰尔高原 | L126，原文字面；外文名属编目补全，未填 |
| historical_names | 未核对 | 原文只有中文名，未给本名 |
| place_type | 岩画地点（这类绘画「最好的例子」所在） | L126 |
| country | 未核对 | 原文只说它在撒哈拉沙漠中，未给国别 |
| coordinates | 未核对 | 原文未给 |
| spatial_scope | 撒哈拉沙漠（原文以「特别是」将其从沙漠整体中单独点出） | L126 |
| administrative_context | 未核对 | 原文未给任何建制 |
| subregions | 未核对 | 原文未给次级分区 |
| historical_context | 其绘画可追溯到公元前 2500 年至公元前 1500 年；题材为畜牧情景 | L126，主语为绘画 |
| period_active | 未核对 | 原文给的是绘画年代，不属地点的活跃期 |
| related_events | 未核对 | 原文未系于任何事件 |
| associated_persons | 未核对 | 原文未给创作者，只说「这些图画」 |
| associated_works | 该处图画描绘人类和动物，表现畜牧情景而非狩猎情景 | L126 |
| data_context | 未核对 | 原文未交代材料或测年情况 |
| map_boundary | 未核对 | 原文无边界描述 |
| academic_significance | 原文用「特别是」将其从撒哈拉整体中单列 | L126，选择性由原文给出 |

## 三条不许跨过的线

1. **不许给它补独立属性。** 凡是撒哈拉卡没有的（面积、地质、行政归属、族群、遗址数量），
   本卡也没有。原文本段没有再提它第二次。
2. **不许把外文名写进正文字段。** 「Tassili n'Ajjer」是通行外文名，本章未给，属编目补全。
   按 `batch-plan.yml` 的 B4 note，这一条明确不许填；`modern_name` 只填原文字面「阿杰尔高原」。
   若日后要收，须作为独立来源的编目补全记入，并标注它不是本章内容。
3. **不许把「最好」升级为「最重要」。** 原文说的是这批绘画「最好的例子」在此处，
   这是对图像质量或代表性的评价，不是对该地考古地位、规模或保存状况的评价。
   把它写成「阿杰尔高原是撒哈拉最重要的岩画遗址」已经越出原文。

## 关系

- 与 `places/sahara.md`：`part_of`（地 → 地，部分属于整体）。2026-11-30 补建，谓词 v0.2 新开。

  **但判读结论是 pending，不是 supported。** 原文只有一句：「在撒哈拉沙漠特别是阿杰尔高原可以找到这些
  绘画的最好的例子」（L126）。「特别是」在语用上预设「阿杰尔高原属于撒哈拉」，可原文从没写过「位于」
  「之内」「属于」这类字；把它判成 supported，等于用语法预设替代原文断言。

  本库的规矩是「证据不足保持 pending，不因带引注自动转正」，所以这条边按 pending 挂着，
  等两条中任一出现再翻案：① 后续章节出现显式表述；② 人工复核接受「特别是」这一语用判据。

  顺带说明为什么不用 `located_in`：那个谓词的语义是「作品附着于不可分离的载体」（work→place），
  用它表达地理包含，会让「壁画在洞里」和「高原在沙漠里」变成同一种关系。故新开 `part_of`。

## 验证状态

L6：仅本章一句。`confidence: low` — 6 条证据全部出自同一句，其中 004 与撒哈拉卡共用同一串文字，
`independence_group` 相同，两卡不构成互证。
