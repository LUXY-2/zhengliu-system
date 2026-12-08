---
title: 拉斯科洞窟壁画
name_en: Lascaux cave paintings
type: work
sub_type: 洞窟壁画
sources:
  - citation: "设计史 第1章 史前时代（中译本，MinerU 导出）"
    location: "L116；L118；L120 与 L126 为同一句的断裂两半"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 116
    line_end: 118
  - citation: "同上（断裂段，须与 L120 连读）"
    location: "L120 + L126，跨页断裂，见 02-sources/_catalog.md 断裂 3"
    doc_id: ch01-prehistory
    chapter_id: ch01
    source_file: 02-sources/ch01-prehistory/ch01-prehistory.md
    line_start: 120
    line_end: 126
created: 2026-11-30
updated: 2026-11-30
confidence: medium
consensus: tentative
source_count: 2
last_verified: 2026-11-30
review_due: 2027-05-30
version: 1
evidence_status: source_backed
status_source: derived
verification_level: L6
movability: fixed
torn_evidence: true
tags: [史前, 旧石器晚期, 洞穴壁画]
relations:
  - relation_type: located_in
    target: ../places/lascaux.md
    target_type: place
    note: "画面附着于拉斯科洞窟洞壁，不可与载体分离；地点侧写 contains。"
    relation_source: explicit
    review_status: evidence_backed_relation
---

# 拉斯科洞窟壁画

## 界定

法国西南部拉斯科洞窟内的旧石器时代晚期壁画群。**不可移动作品**：画面附着于洞壁，无法与其载体分离。

本卡是 D1 的验证样本。v0.2 判定树要求 work 「可移动」，此对象会直接判成全树未命中；v0.3 改为「被制作、可单独指认」，并把可移动性降为 `movability` 字段，此对象方能落位。

## 原文陈述

- 拉斯科与佩什摩尔、哥姆洞穴并列，与法国西南部的瓦隆蓬达尔克同属首批发现的岩画（L116）。
  **注意：**「法国西南部」在原文中只修饰瓦隆蓬达尔克，不覆盖并列项；「一带」是原文没有的空间关系。
  此句已于建 `places/lascaux` 时改写，旧写法曾把地理限定分给了并列项。
- 年代归于旧石器时代晚期，约公元前 40000 至前 10000 年，远早于新石器时代定居文化（L116）。
- 内容是鸟、动物与狩猎场景；各地风格不同但题材基本一致（L118）。
- 原文明确否定了两类旧解释：对狩猎结果产生有利影响的魔力说、洞穴作为朝拜场所的宗教说（L118）。
- 近年更倾向于诠释为对狩猎者实际观察的描述（L118）。
- 图像风格化大于写实（L118）；画面「是根据富有想象力的形式组合而来，也就是我们今天所说的看图说话的形式」（L120+L126，断裂段，须连读）。

## 类型专有字段

| 字段 | 值 | 依据 |
|---|---|---|
| date | 约公元前 40000–10000 年 | L116（区域共同时段，非单窟测年） |
| depicted_subject | 鸟、动物、狩猎场景 | L118 |
| visual_features | 风格化大于写实；形式组合非写实描绘 | L118、L120+L126 |
| material_medium | 洞壁绘制（颜料成分原文未给） | L118 只称「绘画」 |
| format | 洞窟壁画，就地附着 | L116 |
| current_location | 法国西南部拉斯科洞窟，原地保存 | L116 |
| movability | fixed | 洞壁附着，不可分离 |
| instance_boundary | **未定**：原文以洞窟为单位指称，未给「一幅画」的边界（整面洞壁？单个动物？一组场景？）。见 gap-register D2 | L116 |
| creator | 未核对 | 原文只称「艺术家」 |
| dimensions | 未核对 | 原文未给 |
| collection | 不适用 | 不可移动，无收藏身份 |

## 未写字段及原因

- `encoding`：本章未讨论信息到视觉变量的映射，只在 L128 泛论岩画与文字系统「都来源于群体经验的可视化表现形式」。该句属一般论断，不足以填本卡。
- `intended_audience`：原文未给。
- `commissioner`、`critiques`：原文无具名批评，只有对旧解释的否定。

## 证据可靠性

本卡有 1 条证据来自断裂段（L120「它们是根」+ L126「据富有想象力的形式组合而来」）。两半之间的文字在导出文件中被标题割断，**拼接依据是句法而非原文版面**，故标 `torn_evidence: true`。在人工核对纸本前，该条不宜作为强断言使用。

## 关系

- **located_in** → `places/lascaux`（拉斯科）。画面附着于洞壁，不可与载体分离，故作品位于该地点之内。
  反向在地点卡写 `contains`。两卡分建，不合并（gap-register D2）。
- 与 `岩石艺术`（term，当前 pending）：属其下的具体实例，但该术语卡未建，故暂不写正式关系。

## 验证状态

L6：仅核到本章原文。年代区间是区域通说，未核到拉斯科单窟的测年数据；「最早发现的一批」的名单出自原书，未核。`consensus: tentative`。
