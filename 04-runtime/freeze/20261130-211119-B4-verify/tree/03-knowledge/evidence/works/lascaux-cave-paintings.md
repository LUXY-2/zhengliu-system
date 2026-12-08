# 证据表：拉斯科洞窟壁画（lascaux-cave-paintings）

- ku_id：`lascaux-cave-paintings`（`03-knowledge/units/works/lascaux-cave-paintings.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡事实来自原文 L116、L118、L114 及断裂段 L120+L126。同源不同行**不构成独立印证**，故整卡封顶 `source_backed`。
- 契约：`01-domain/evidence-schema.yml`（9 列照搬手册 §6.1）

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-lascaux-cave-paintings-001 | lascaux-cave-paintings | current_location | ch01-prehistory | L116 | 发现于法国西南部的瓦隆蓬达尔克（Vallon-Pont-d'Arc）的岩画，这是佩什摩尔（Pech Merle）、拉斯科（Lascaux） | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-002 | lascaux-cave-paintings | date | ch01-prehistory | L116 | 学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前40000年到公元前10000年 | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-003 | lascaux-cave-paintings | format | ch01-prehistory | L116 | 拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-004 | lascaux-cave-paintings | depicted_subject | ch01-prehistory | L118 | 尽管各地的绘画风格不同，但基本都是描绘鸟、动物和狩猎场景的（彩图1） | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-005 | lascaux-cave-paintings | visual_features | ch01-prehistory | L118 | 虽然图片的风格化大于现实意义 | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-006 | lascaux-cave-paintings | visual_features | ch01-prehistory | L120 | 尽管这些图像并不是写实的绘画，它们是根 | interpretive_claim | book_design-history-zh | — |
| evd-lascaux-cave-paintings-007 | lascaux-cave-paintings | visual_features | ch01-prehistory | L126 | 据富有想象力的形式组合而来，也就是我们今天所说的看图说话的形式 | interpretive_claim | book_design-history-zh | — |
| evd-lascaux-cave-paintings-008 | lascaux-cave-paintings | material_medium | ch01-prehistory | L114 | 在洞穴和岩石上描绘 | basic_fact | book_design-history-zh | — |
| evd-lascaux-cave-paintings-009 | lascaux-cave-paintings | instance_boundary | ch01-prehistory | L116 | 拉斯科（Lascaux） | entity_identity_only | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| creator | 未核对 | 原文只称「艺术家」，未给具名制作者 |
| dimensions | 未核对 | 原文未给尺寸 |
| collection | 不适用 | 不可移动，无收藏身份 |
| mass / image_assets / aliases / encoding / intended_audience / commissioner / critiques | 无 | 对此类对象不适用或原文无 |
| movability | fixed | 契约外字段，不参与派生（见 evidence-schema 的 scope） |
| year | — | 卡上未设，date 未派生 year |

## 断裂段说明

evd-006（L120）+ evd-007（L126）是同一句「它们是根——据富有想象力的形式组合而来」被导出文件的「参考文献」标题割断的两半。拼接依据是句法而非原文版面，故在判读中记 `same_group`，不当作两个独立证据，整卡仍封顶 `source_backed`。
