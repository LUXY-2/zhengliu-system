# 证据表：勒瓦卢瓦技术（levallois-technique）

- ku_id：`levallois-technique`（`03-knowledge/units/procedures/levallois-technique.md`）
- 来源：`ch01-prehistory`（独立组 `book_design-history-zh`，见 `02-sources/registry.yml`）
- 说明：本卡是**工序**。原文对它的三句全部在 L75，且都是**定义性提及**，
  不是工序记录。这决定了本卡的强度：能证「它是什么、与谁有关、从谁演变来」，
  证不到「怎么做」——分步次序一句未给。
- 契约：`01-domain/evidence-schema.yml`

## 原文到底给了多少

L75 全文相关部分：

> “Mode 3”，亦即莫斯特（Mousterian）类型，由阿舍利石器演变而来，
> 其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成。
> 该技术是一种系统的方法，它能将鳞片石石芯像龟甲一样通体磨光。这种技术与穴居人有关。

**可证的四件**：名称与英文括注、工序对象（鳞片石石芯）、唯一的动作描述（通体磨光）、
与阿舍利／穴居人的关系。

**不可证的**：分几步、用什么锤、修整哪个面、剥几片、石片形状如何控制。
「先修整周边、再修整正面、最后一次剥片」这类写进卡里就是编造——本章没有。

## 与既有 procedure 卡的口径一致

`ground-and-polished-stone-tools` 卡的 `operating_mechanism`、`significance` 都记「未核对」
（理由：原文只给动作，未给机制／未评价）。本卡照此办理，不因为「勒瓦卢瓦技术机制清楚」
就破例——机制清楚是外部知识，不是这一章的陈述。

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-levallois-technique-001 | levallois-technique | term_zh | ch01-prehistory | L75 | 其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成 | entity_identity_only | book_design-history-zh | — |
| evd-levallois-technique-002 | levallois-technique | action_name | ch01-prehistory | L75 | 该技术是一种系统的方法，它能将鳞片石石芯像龟甲一样通体磨光 | source_claim | book_design-history-zh | — |
| evd-levallois-technique-003 | levallois-technique | materials_used | ch01-prehistory | L75 | 它能将鳞片石石芯像龟甲一样通体磨光 | basic_fact | book_design-history-zh | — |
| evd-levallois-technique-004 | levallois-technique | historical_context | ch01-prehistory | L75 | 这种技术与穴居人有关 | source_claim | book_design-history-zh | — |
| evd-levallois-technique-005 | levallois-technique | predecessor_procedures | ch01-prehistory | L75 | “Mode 3”，亦即莫斯特（Mousterian）类型，由阿舍利石器演变而来 | source_claim | book_design-history-zh | — |
| evd-levallois-technique-006 | levallois-technique | inputs | ch01-prehistory | L75 | 鳞片石石芯 | basic_fact | book_design-history-zh | — |

## 未取证的字段（不是漏，是原文没有）

| field | 卡上值 | 为何无证据 |
|---|---|---|
| `name_en` | Levallois technique | 由 evd-001 括注支撑，不另立证据行 |
| `process_steps` | 将石芯像龟甲一样通体磨光 | **原文只有这一步**。原卡写「原文只给一步的总述」是准确的，但把说明写进了值里，本轮把值改回动作本身 |
| `outputs` / `example_works` | 莫斯特类型（Mode 3）石器 | 由 evd-001 那句（Mode 3 以本技术制作）得出，属同句推论，不另立证据行 |
| `step_attribution` | 原文为概括性总述，非分步还原 | 这是对**原文文本形态**的判断，不是对工序的判断，故标 interpretive_claim |
| `period_developed` | 未核对 | **原卡写「与莫斯特类型同期，约 60 万–3 万年前」并注「原文只给穴居人年代」** —— 那段年代是穴居人的共存史，不是技术年代。据它写技术年代属替原文加码，本轮改为未核对 |
| `developed_by` | 未核对 | 原文未给发明者。原卡写「未认定」，语义上更准确（不是没查，是原文明确不归属），但 `未认定` 不是受控空值，会被判「有值无据」，故改标准写法，理由留在第三列 |
| `operating_mechanism` / `significance` | 未核对 | 均由「通体磨光」推出，属外部机制知识，与既有 procedure 卡口径一致 |
| `constraints` / `quality_checks` / `roles` / `successor_procedures` | 未核对 | 原文未给 |

## 一处旧标注须说明

原卡 `outputs` 写「预定形状的石片（原文未给具体形制）」。「预定形状」四字原文没有——
原文只说石核被通体磨光，未说由此控制石片形状。这层因果是勒瓦卢瓦技术的通行解释，
但**不是本章的陈述**。本轮把 `outputs` 改为「莫斯特类型（Mode 3）石器」，
这是 L75 能直接支撑的（该技术制作 Mode 3 石器）。
