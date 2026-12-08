# 适配报告

生成时间：2026-11-30 17:41　生成器：`scripts/adapt_card.py`

本报告只记机械结果，不含任何语义判断。表内计数来自实际文件，未做估计。

| 文件 | 体系 | 原类型 | 12 项必填 | 直通字段 | 待裁决外来键 | 正文段落命中 | 段落粗映射 |
|---|---|---|---:|---:|---:|---:|---:|
| event--crimean-war-sanitary-reform.md | info_ku | event（core） | 12/12 | 34 | 0 | 9/9 | 0 |
| institution--houghton-library-harvard.md | info_ku | institution（core） | 12/12 | 35 | 0 | 9/9 | 0 |
| person--georgy-voronoy.md | info_ku | person（core） | 12/12 | 39 | 0 | 9/9 | 0 |
| place--southern-united-states.md | info_ku | place（core） | 12/12 | 34 | 0 | 9/9 | 0 |
| procedure--wood-engraving.md | info_ku | procedure（core） | 12/12 | 34 | 0 | 9/9 | 0 |
| publication--albums-statistique-graphique.md | info_ku | publication（core） | 12/12 | 36 | 0 | 9/9 | 0 |
| term--statistical-atlas.md | info_ku | term（core） | 12/12 | 40 | 0 | 9/9 | 0 |
| work--pioneer-plaques.md | info_ku | work（core） | 12/12 | 37 | 0 | 9/9 | 0 |
| 01-person-francis-haskell.md | pnp_ku | person（core） | 6/12 | 8 | 7 | 2/2 | 2 |
| 02-person-caravaggio.md | pnp_ku | person（core） | 6/12 | 8 | 7 | 2/2 | 2 |
| 03-family-aldobrandini-family.md | pnp_ku | family（candidate） | 6/12 | 7 | 4 | 2/2 | 2 |
| 04-family-borghese-family.md | pnp_ku | family（candidate） | 6/12 | 7 | 4 | 2/2 | 2 |
| 05-institution-accademia-di-san-luca.md | pnp_ku | institution（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 06-institution-museo-correr.md | pnp_ku | institution（core） | 6/12 | 8 | 7 | 2/2 | 2 |
| 07-place-rome.md | pnp_ku | place（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 08-place-venice.md | pnp_ku | place（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 09-work-monument-to-doge-giovanni-pesaro.md | pnp_ku | work（core） | 6/12 | 8 | 7 | 2/2 | 2 |
| 10-work-van-dyck-cardinal-bentivoglio.md | pnp_ku | work（core） | 6/12 | 8 | 7 | 2/2 | 2 |
| 11-archive-patrons-and-painters.md | pnp_ku | archive（candidate） | 6/12 | 8 | 7 | 2/2 | 2 |
| 12-archive-montaiglon-academy-correspondence.md | pnp_ku | archive（candidate） | 6/12 | 8 | 7 | 2/2 | 2 |
| 13-term-altarpiece.md | pnp_ku | term（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 14-term-caparra.md | pnp_ku | term（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 15-procedure-commission-contracting.md | pnp_ku | procedure（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 16-procedure-commission-payment.md | pnp_ku | procedure（core） | 6/12 | 7 | 4 | 2/2 | 2 |
| 17-event-guercino-iconography-query-1665.md | pnp_ku | event（core） | 6/12 | 8 | 8 | 2/2 | 2 |
| 18-event-cardinal-antonio-medieval-joust-piazza-navona-1634.md | pnp_ku | event（core） | 6/12 | 7 | 4 | 2/2 | 2 |

## 共性缺口

| 缺的必填项 | 涉及卡片数 |
|---|---:|
| confidence | 18/26 |
| consensus | 18/26 |
| source_count | 18/26 |
| last_verified | 18/26 |
| review_due | 18/26 |
| version | 18/26 |

| 待裁决外来键 | 涉及卡片数 | 说明 |
|---|---:|---|
| process_ref | 18/26 | 保留在 x_foreign；若长期使用，需在 field-schema 增设 process_ref（属改契约，不在此处自动生效） |
| sources[].evidence_ref.source_span | 18/26 | 字符串不自动拆数，留 x_foreign 待人工分解 |
| sources[].original_quotes | 18/26 | 建议增设（含 source_span / text），但属改契约，需你确认后再动 field-schema |
| sources[].sentence_summary | 18/26 | 二选一：增设 sources[].sentence_summary，或降级并入 location 说明 |
| relations[].role | 8/26 | 保留在 x_foreign；批量观察后再决定是否并入 note |
| relations[].scope | 8/26 | 保留在 x_foreign |
| relations[].time | 8/26 | 建议增设 relations[].time；确认前保留在 x_foreign |
| sources[].accessed | 1/26 | 保留在 x_foreign；不自动折算成 last_verified |

## 不得由脚本代劳的四件事

1. 补 12 项必填里的缺值：`confidence`、`consensus`、`last_verified` 等必须有人判过才能写。
2. 判定外来键去留：`sentence_summary`、`original_quotes`、`role`、`scope` 是改契约的事，不是搬键。
3. 把粗映射的正文段落重排成九节：PNP 的三级标题有 20 余种，机械归类会丢论证结构。
4. 决定候选类型（family / archive 等）是否转正：本适配器只标注，不建卡。
