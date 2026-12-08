# 证据表：丹麦国家博物馆（national-museum-of-denmark）

- ku_id：`national-museum-of-denmark`（`03-knowledge/units/institutions/national-museum-of-denmark.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡是**机构**。本章对该馆只有 L81 一句提及，且句子主语是威尔逊，
  博物馆是**动作发生的场所**，不是施动者。这决定了本卡证据的天花板：证得到「在此发生过什么」，
  证不到「这座馆是什么」。
- 契约：`01-domain/evidence-schema.yml`

## 这句话能证到哪一步

原文（L81）：

> 在苏格兰，考古学家丹尼尔·威尔逊(Daniel Wilson, 1816—1892年)以三时代系统为依据，
> 在丹麦国家博物馆模仿了托姆森的古器排列方式，并于1851年发表了一本专著。

从这一句可取的只有四件事，且强度不同：

1. **名称存在**——「丹麦国家博物馆」六字直出。名称里含「丹麦」「博物馆」，可作字面析取，
   但不能替代原文对所在地、机构类型的独立陈述。
2. **此处陈列古器，且按托姆森式排列**——「模仿了托姆森的古器排列方式」是原文直陈的动作。
3. **1840 年代前后有威尔逊此人来此做陈列**——施动者是威尔逊，本卡只能记「关联人物」。
4. **与三时代系统的关系**——是被施用的场所，不是施用者。故本条不建 `applies` 边，
   该边已改挂 `daniel-wilson`（详见卡内「关系」节与 `_relation_reviews.jsonl` 同 edge_id 的 rejected 记录）。

**取不到的**：成立年、馆藏规模、所属系统、建筑、历任馆长、藏品目录。原文一句都没给，
这些字段一律「未核对」，不得以「国家级博物馆通常……」补写。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-national-museum-of-denmark-001 | national-museum-of-denmark | name_zh | ch01-prehistory | L81 | 丹麦国家博物馆 | entity_identity_only | book_design-history-zh | — |
| evd-national-museum-of-denmark-002 | national-museum-of-denmark | functions | ch01-prehistory | L81 | 在丹麦国家博物馆模仿了托姆森的古器排列方式 | source_claim | book_design-history-zh | — |
| evd-national-museum-of-denmark-003 | national-museum-of-denmark | associated_persons | ch01-prehistory | L81 | 在苏格兰，考古学家丹尼尔·威尔逊(Daniel Wilson, 1816—1892年)以三时代系统为依据 | source_claim | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| `official_name` | 未核对 | 原文只给中文译名，未给 Nationalmuseet 等原文名。frontmatter 的 `name_original` 属编目补全，不作证据 |
| `institution_type` | 博物馆 | 由名称「博物馆」三字字面析出，见 evd-001 的判读；原文没有「这是一座博物馆」这样的句子 |
| `location` | 丹麦 | 同上，由名称「丹麦」字面析出；原文未给所在城市 |
| `collections` | 古器（原文用语；上下文为史前古器物） | 由 evd-002「古器排列方式」得出，见该行判读 |
| `founding_year` / `active_period` / `parent_institution` | 未核对 | 原文未给 |
| `representative_holdings` / `catalogue_identifiers` | 未核对 | 原文未点名任何藏品或编号 |
| `publishing_roles` / `access_conditions` / `digital_access` | 未核对 | 原文未提 |
| `associated_works` | 未核对 | 原文未说该馆藏有某件作品；威尔逊的专著是**他所著**，不是馆藏 |
| `preservation_role` / `geographic_boundary` | 未核对 | 原文未给 |
| `academic_significance` | 未核对 | **原卡写的是推论**（「三时代系统从分类法变成陈列法的场所」），原文没有评价该馆地位的一句，本轮改为未核对 |

## 本轮为什么要改变一个字段值

`academic_significance` 原值为：「三时代系统从分类法变成陈列法的场所：威尔逊在此把托姆森的器物序列变成可观看的空间秩序」。

这句话读起来很顺，但拆开看：「变成陈列法」「可观看的空间秩序」都是我的解释，原文只有「模仿了托姆森的古器排列方式」。
按 `unknown_policy`，**推理可以写进正文当读法，不能写进字段当事实**——字段值会被下游当断言引用。
故本轮把它从字段降为正文说明，字段记「未核对」。这是本轮唯一一处「删自己写的东西」，
记在此处以免日后被当成漏填。

## 与三时代系统卡的分工

两卡共用 L81 同一句，但取的不是同一样东西：本卡取**场所与陈列行为**，
`three-age-system` 卡取**体系的判据与提出者**。`installed_in`（term → institution）
仍在 `predicates.yml` 的候选池，本章仅此一例，未开谓词，故不建边。
