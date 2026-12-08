# 类型边界审查报告

> 本文件由 `python scripts/boundary_audit.py --report` 生成，勿手改。
> 审查对象是类型体系本身，不是知识元。指标定义见 `01-domain/boundary-audit.yml`。

- 判据空间：13 个布尔特征，全枚举 8192 种组合
- 现实语料：第1章 79 个判定对象
- 判定体系形态：单条前缀链（无并列分支），最长路径 11 个节点
- M2（上游判定数）与 M4（现实比例）不单独成表，并入 M1 表的两列。

## M1 判据域体积

「判据空间占比」= 在全部 8192 种特征赋值中，落入该叶子的比例。这是判据覆盖面，不是现实占比。

| 叶子 | 判据空间 | 占比 | 上游判定数 | 判定例数 | 判定占比 | admit 例数 |
|---|---:|---:|---:|---:|---:|---:|
| `gap:species` | 4096 | 50.0% | 1 | 5 | 6% | 0 |
| `gap:archaeological_culture` | 2048 | 25.0% | 2 | 5 | 6% | 0 |
| `type:term` | 1024 | 12.5% | 3 | 16 | 20% | 14 |
| `type:procedure` | 512 | 6.2% | 4 | 3 | 4% | 3 |
| `type:event` | 256 | 3.1% | 5 | 0 | 0% | 0 |
| `type:person` | 128 | 1.6% | 6 | 13 | 16% | 8 |
| `type:place` | 48 | 0.6% | 8 | 23 | 29% | 18 |
| `type:institution` | 32 | 0.4% | 7 | 1 | 1% | 1 |
| `gap:artifact_type` | 18 | 0.2% | 10 | 6 | 8% | 0 |
| `type:publication` | 12 | 0.1% | 9 | 5 | 6% | 5 |
| `null` | 9 | 0.1% | 11 | 0 | 0% | 0 |
| `type:work` | 9 | 0.1% | 11 | 2 | 3% | 2 |
| **合计** | **8192** | **100%** | | **79** | **100%** | **51** |

`判定例数` 含 pending 与 reject；`admit 例数` 只是获得建卡资格者。两个口径不可混用。

代表路径（每个叶子取第一个命中组合的判定链）：

```
gap:species                 g1:species_or_population=T
gap:archaeological_culture  g1:species_or_population=F → g2:archaeological_assemblage=T
type:term                   g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=T
type:procedure              g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=T
type:event                  g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=T
type:person                 g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=T
type:place                  g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=F → ⑥:geographic_entity=T
type:institution            g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=T
gap:artifact_type           g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=F → ⑥:geographic_entity=F → ⑦:text_form=F → g3:artifact_class=T
type:publication            g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=F → ⑥:geographic_entity=F → ⑦:text_form=T
null                        g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=F → ⑥:geographic_entity=F → ⑦:text_form=F → g3:artifact_class=F → ⑧:made_artifact=F
type:work                   g1:species_or_population=F → g2:archaeological_assemblage=F → ①:word_identity=F → ②:repeatable_operation=F → ③:one_time_occurrence=F → ④:single_natural_person=F → ⑤:collective=F → ⑥:geographic_entity=F → ⑦:text_form=F → g3:artifact_class=F → ⑧:made_artifact=T
```

## M3 翻转邻接（类型间共享边界）

翻转单个特征就会改判的边。面积集中在单一特征 = 单点依赖。

| 从 | 到 | 边数 | 触发特征（按贡献） |
|---|---|---:|---|
| `gap:archaeological_culture` | `gap:species` | 2048 | species_or_population×2048 |
| `gap:species` | `gap:archaeological_culture` | 2048 | species_or_population×2048 |
| `type:term` | `gap:archaeological_culture` | 1024 | archaeological_assemblage×1024 |
| `type:term` | `gap:species` | 1024 | species_or_population×1024 |
| `gap:archaeological_culture` | `type:term` | 1024 | archaeological_assemblage×1024 |
| `gap:species` | `type:term` | 1024 | species_or_population×1024 |
| `type:procedure` | `gap:archaeological_culture` | 512 | archaeological_assemblage×512 |
| `type:procedure` | `gap:species` | 512 | species_or_population×512 |
| `type:procedure` | `type:term` | 512 | word_identity×512 |
| `gap:archaeological_culture` | `type:procedure` | 512 | archaeological_assemblage×512 |
| `gap:species` | `type:procedure` | 512 | species_or_population×512 |
| `type:term` | `type:procedure` | 512 | word_identity×512 |
| `type:event` | `gap:archaeological_culture` | 256 | archaeological_assemblage×256 |
| `type:event` | `type:procedure` | 256 | repeatable_operation×256 |
| `type:event` | `gap:species` | 256 | species_or_population×256 |
| `type:event` | `type:term` | 256 | word_identity×256 |
| `gap:archaeological_culture` | `type:event` | 256 | archaeological_assemblage×256 |
| `type:procedure` | `type:event` | 256 | repeatable_operation×256 |
| `gap:species` | `type:event` | 256 | species_or_population×256 |
| `type:term` | `type:event` | 256 | word_identity×256 |

## M5 字段区分度

两类型专有字段集合的 Jaccard。越接近 0，说明字段层越无法区分，边界越依赖判据。

| 类型对 | Jaccard | 交集字段 |
|---|---:|---|
| institution × place | 0.094 | academic_significance, associated_persons, associated_works |
| institution × event | 0.091 | academic_significance, associated_works, location |
| place × event | 0.065 | academic_significance, associated_works |
| procedure × event | 0.059 | inputs, outputs |
| term × procedure | 0.053 | historical_context, term_zh |
| place × procedure | 0.029 | historical_context |
| place × term | 0.028 | historical_context |
| place × work | 0.027 | academic_significance |
| work × event | 0.026 | academic_significance |
| institution × work | 0.025 | academic_significance |

## M6 缺口字段可用率

「可用率」= 缺口所需概念中，能在现有 8 类字段里找到承载位置的占比。这是「扩字段 vs 新建类型」的量化依据。

| 缺口 | 需求项 | 可承载 | 可用率 | 无承载的概念 |
|---|---:|---:|---:|---|
| species | 4 | 1 | 0.25 | 体质特征, 地质年代, 共生动物群 |
| archaeological_culture | 5 | 1 | 0.2 | 时空范围, 器物组合, 命名遗址, 分期序列 |
| artifact_type | 5 | 1 | 0.2 | 变体划分, 分布, 存续年代, 关联工序 |

- **species** 可承载项：分布区→place.spatial_scope
- **archaeological_culture** 可承载项：命名者→term.proposed_by
- **artifact_type** 可承载项：形制特征→work.visual_features

## M7 边界自身贡献率

该类型的翻转边中，由它自己的判据特征触发的比例。低于阈值的类型属**排除式定义**——它的身份主要是「前面都不是」。

| 叶子 | 自身判据 | 自身边 | 总边 | 自身贡献率 | 主要前置特征 | 判读 |
|---|---|---:|---:|---:|---|---|
| `type:work` | made_artifact | 9 | 93 | 10% | archaeological_assemblage×9、artifact_class×9 | 排除式 |
| `type:publication` | text_form | 12 | 116 | 10% | archaeological_assemblage×12、bibliographic_identity×12 | 排除式 |
| `gap:artifact_type` | artifact_class | 18 | 168 | 11% | archaeological_assemblage×18、geographic_entity×18 | 排除式 |
| `type:institution` | collective | 32 | 256 | 12% | archaeological_assemblage×32、charter_or_office_based×32 | 排除式 |
| `type:place` | geographic_entity | 48 | 368 | 13% | archaeological_assemblage×48、one_time_occurrence×48 | 排除式 |
| `type:person` | single_natural_person | 128 | 768 | 17% | archaeological_assemblage×128、one_time_occurrence×128 | 排除式 |
| `type:event` | one_time_occurrence | 256 | 1280 | 20% | archaeological_assemblage×256、repeatable_operation×256 | 正面定义 |
| `type:procedure` | repeatable_operation | 512 | 2048 | 25% | archaeological_assemblage×512、species_or_population×512 | 正面定义 |
| `type:term` | word_identity | 1024 | 3072 | 33% | archaeological_assemblage×1024、species_or_population×1024 | 正面定义 |
| `gap:archaeological_culture` | archaeological_assemblage | 2048 | 4096 | 50% | species_or_population×2048 | 正面定义 |
| `gap:species` | species_or_population | 4096 | 4096 | 100% | — | 正面定义 |

## M8 指标效度自检

检验 M7 是否只是 1/深度 的换写。若全部吻合，M7 不含独立信息，只能用于说明结构事实，不能当质量评分。

| 叶子 | 深度 d | 实测自身贡献率 | 基线 1/d | 偏差 |
|---|---:|---:|---:|---:|
| `gap:species` | 1 | 100% | 100% | +0.0pp |
| `gap:archaeological_culture` | 2 | 50% | 50% | +0.0pp |
| `type:term` | 3 | 33% | 33% | -0.0pp |
| `type:procedure` | 4 | 25% | 25% | +0.0pp |
| `type:event` | 5 | 20% | 20% | +0.0pp |
| `type:person` | 6 | 17% | 17% | +0.0pp |
| `type:institution` | 7 | 12% | 14% | -1.8pp |
| `type:place` | 8 | 13% | 12% | +0.5pp |
| `type:publication` | 9 | 10% | 11% | -0.8pp |
| `gap:artifact_type` | 10 | 11% | 10% | +0.7pp |
| `type:work` | 11 | 10% | 9% | +0.6pp |

最大偏差 1.8pp，均值 0.4pp。**结论：M7 完全由位置解释。**

## M9 特征现实激活率

第1章 79 个对象中该特征判为 true 的比例。分母为全部对象，未填按闭世界算 false（与判定器语义一致）。

| 特征 | 判 true | 曾填 | 激活率 | 判读 |
|---|---:|---:|---:|---|
| `one_time_occurrence` | 0 | 0 | 0% | 死特征：分支永不触发 |
| `charter_or_office_based` | 1 | 1 | 1% |  |
| `collective` | 1 | 1 | 1% |  |
| `made_artifact` | 2 | 2 | 2% |  |
| `repeatable_operation` | 3 | 3 | 4% |  |
| `archaeological_assemblage` | 5 | 5 | 6% |  |
| `bibliographic_identity` | 5 | 5 | 6% |  |
| `species_or_population` | 5 | 5 | 6% |  |
| `text_form` | 5 | 5 | 6% |  |
| `artifact_class` | 6 | 6 | 8% |  |
| `single_natural_person` | 13 | 13 | 16% |  |
| `word_identity` | 16 | 16 | 20% |  |
| `geographic_entity` | 23 | 23 | 29% |  |

最高激活率 29%。没有任何单一特征能覆盖多数对象，说明现实对象是多峰分布，不是少数几类占多数。

## M10 判据空间与现实分布的错配

`错配 = 现实占比 − 判据空间占比`。正值为「判据空间小、现实承担多」，负值为「判据空间大、现实用得少」。

| 叶子 | 判据空间占比 | 现实占比 | 错配 | 现实例数 |
|---|---:|---:|---:|---:|
| `gap:species` | 50.0% | 6% | -43.7pp | 5 |
| `gap:archaeological_culture` | 25.0% | 6% | -18.7pp | 5 |
| `type:event` | 3.1% | 0% | -3.1pp | 0 |
| `type:procedure` | 6.2% | 4% | -2.5pp | 3 |
| `null` | 0.1% | 0% | -0.1pp | 0 |
| `type:institution` | 0.4% | 1% | +0.9pp | 1 |
| `type:work` | 0.1% | 3% | +2.4pp | 2 |
| `type:publication` | 0.1% | 6% | +6.2pp | 5 |
| `gap:artifact_type` | 0.2% | 8% | +7.4pp | 6 |
| `type:term` | 12.5% | 20% | +7.8pp | 16 |
| `type:person` | 1.6% | 16% | +14.9pp | 13 |
| `type:place` | 0.6% | 29% | +28.5pp | 23 |

## M11 弱证据建卡率

某类型的 admit 中，由「语境提及（role=context）+ 单条证据」支撑的比例。

| 类型 | admit | 弱证据 | 弱证据率 | 判读 |
|---|---:|---:|---:|---|
| `type:place` | 18 | 18 | 100% | 语境默认归宿 |
| `type:institution` | 1 | 1 | 100% | 语境默认归宿 |
| `type:term` | 14 | 0 | 0% |  |
| `type:procedure` | 3 | 0 | 0% |  |
| `type:person` | 8 | 0 | 0% |  |
| `type:work` | 2 | 0 | 0% |  |
| `type:publication` | 5 | 0 | 0% |  |

## 定义与判据对照

| 类型 | 判定树 ask | registry question | 有叶子 |
|---|---|---|---|
| `person` | 可指认到单个自然人？ | X 是谁，做了什么？ | 是 |
| `institution` | 是集体，且成员资格由章程／职务／加入程序决定？ | 这个组织是什么？ | 是 |
| `place` | 地理实体，可说「在……之内」？ | 这个地理实体在哪？ | 是 |
| `work` | 被制作、可单独指认的一件制品？ | 这件东西是什么？ | 是 |
| `publication` | 文本形态，且已刊行或具书目身份？ | 这部出版／刊行物是什么？ | 是 |
| `term` | 研究对象的身份就是该词所指的概念本身？ | 这个词指什么？ | 是 |
| `procedure` | 可重复执行、有输入与产出的做法？ | 一般怎么做？ | 是 |
| `event` | 一次性、有起止时间的发生？ | 发生了什么？ | 是 |
| `gap:species` | 是一个生物分类群（种／亚种／属），而非单个个体？ | 物种／古人类种群 | 是 |
| `gap:archaeological_culture` | 是一个有明确时空范围与器物组合的考古学文化／工业？ | 考古学文化／工业 | 是 |
| `gap:artifact_type` | 是一类物的形制规范（器类），而非可指认的单件物？ | 器类（形制规范） | 是 |

## 审查结论（机械部分）

- ! **B1** 疑似冗余：type:event 判据空间占 3.1%，第1章 0 例。不等于应删，可能是本章无该类对象，也可能是判据挡住了。需第二章复核。
- ! **B2** 排除式边界（自身判据贡献 < 20%）：type:place(自身 13% / 现实 29%)、type:person(自身 17% / 现实 16%)、gap:artifact_type(自身 11% / 现实 8%)、type:publication(自身 10% / 现实 6%)、type:work(自身 10% / 现实 3%)、type:institution(自身 12% / 现实 1%)。其中 type:place 的落差最大——自身判据只管住 13% 的边界，却承担了不成比例的现实对象。但须注意：单前缀链下自身贡献率约等于 1/深度（效度见 M8），这本身是结构必然，不是类型设计缺陷。真正的风险只落在「低贡献率 + 高现实份额」这一组合上。
- · **B2b** 正面定义的类型：type:event(20%)、type:procedure(25%)、type:term(33%)、gap:archaeological_culture(50%)、gap:species(100%)。这些类型的主要边界由自身判据承担，改上游不会推翻它们。
- · **B4b** 最高字段重叠仅 J=0.094，远低于 0.5 阈值。结论：8 类的字段层几乎不重叠，边界完全由判定树承担，判定树质量即全部质量。
- · **B5** 缺口 species：1/4 项需求可在现有字段找到承载（可用率 0.25），现有 8 类装不下，宜新建类型。缺口概念：体质特征, 地质年代, 共生动物群
- · **B5** 缺口 archaeological_culture：1/5 项需求可在现有字段找到承载（可用率 0.2），现有 8 类装不下，宜新建类型。缺口概念：时空范围, 器物组合, 命名遗址, 分期序列
- · **B5** 缺口 artifact_type：1/5 项需求可在现有字段找到承载（可用率 0.2），现有 8 类装不下，宜新建类型。缺口概念：变体划分, 分布, 存续年代, 关联工序
- ! **B6** 判定体系是单条前缀链：11 个节点，全部叶子路径互为前缀，无并列分支。后果一：任意两类型不可能同时成立，「既是 A 又是 B」的对象只能二选一。后果二：新类型只能插在链上某一位，不能作为独立维度并存。后果三：链越靠后，类型越像排除法的剩余项（见 M7）。
- ! **B7** 「全树未命中」出口只占判据空间 0.11%（9/8192），现实 0 例。分类接近全函数：任何对象都会被归入某类。真正的「装不下」只能靠 gap 闸门显式表达；闸门漏掉的对象不会报未命中，而是被静默归入链尾类型。
- · **B8** 指标效度：M7 与 1/深度 的偏差最大仅 1.8pp（均值 0.4pp），全部可由位置解释。结论：M7 不含独立信息，不可当作「类型设计质量」评分使用；它只证明了一件事——在链式判定中，越靠后的类型越必然是排除法的剩余项。
- ! **B9** 死特征（1 个）：one_time_occurrence 在 79 个对象中一次都没被填过；对应分支在真实语料中从未触发。不等于应删（本章可能无该类对象），但第二章须复核。
- ! **B10** 判据顺序与现实分布错配：现实承担远超判据空间的 type:person(空间 1.6% / 现实 16%，+14.9pp)、type:place(空间 0.6% / 现实 29%，+28.5pp)；判据空间远大于现实需求的 gap:species(空间 50.0% / 现实 6%，-43.7pp)、gap:archaeological_culture(空间 25.0% / 现实 6%，-18.7pp)。前者是链尾类型的兜底负担，后者是前置闸门的位置红利。注意：判据空间按 2^−深度 几何衰减，所以错配度天然受深度影响；它衡量的是「现实分布偏离几何衰减的程度」，不是类型对错。
- ! **B11** 弱证据建卡：type:place(18/18, 100%)、type:institution(1/1, 100%) 的 admit 全部由「语境提及 + 单条证据」支撑。语境句多为「在 X 地发现」「来自 X 国」「藏于 X 馆」，这两类因此成为语境角色的默认归宿。不等于该类型的判定错，但准入层缺一条「证据强度」判据，是否建卡目前全靠人工取舍。

共 13 条，其中 error 0 条、warn 7 条。

语义层的审查结论不在本文件：见 `04-runtime/boundary-findings.md`（人工撰写，逐条带证据与处置建议）。