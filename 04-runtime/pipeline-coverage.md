# 管道覆盖台账（脚本生成，勿手改）

- 生成日期：2026-12-01
- 台账版本：0.1
- 手册：`D:/知识库/知识蒸馏系统搭建手册(1).md`
- 合计 **32** 项：已具备 **32**，缺失 **0**

## 总览

| 层 | 名称 | 项数 | 已具备 | 缺失 |
|---|---|---:|---:|---:|
| L1 | 来源层 | 2 | 2 | 0 |
| L2 | 转写层 | 2 | 2 | 0 |
| L3 | 提炼层 | 4 | 4 | 0 |
| L4 | 证据层 | 4 | 4 | 0 |
| L5 | 判读层 | 3 | 3 | 0 |
| L6 | 状态层 | 2 | 2 | 0 |
| L7 | 关系层 | 5 | 5 | 0 |
| L8 | 结构层 | 3 | 3 | 0 |
| L9 | 呈现层 | 3 | 3 | 0 |
| G | 门禁 | 4 | 4 | 0 |

## L1 来源层

手册：§3.2 ①  §8.3-1；职责：登记来源、记独立性组、原件只读

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L1.1 来源登记表 | 每份来源有 work_id 与 independence_group，供 L4 的 evidence.independence_group 派生 | 有 | 02-sources/registry.yml |
| L1.2 原件校验值 | 副本与原件同源，可回溯 | 有 | 02-sources/_catalog.md 含「SHA256」 |

## L2 转写层

手册：§3.2 ②  §8.3-2；职责：转写覆盖 + 收尾疑点，产出可定位可信文本

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L2.1 断裂检测 | 跨页截断、标题错位、段首孤字被机械报出 | 有 | scripts/intake.py |
| L2.2 覆盖核对（md 对原件） | 导出的 md 是否漏段：与 PDF 文本层逐字对齐，真漏段逐条登记处置 | 有 | ch01-prehistory 覆盖率 93.31%、真漏段 2 处已登记（GAP-ch01-01、GAP-ch01-02）、错位 4 段 |

## L3 提炼层

手册：§3.2 ③  §8.3-3；职责：消歧 → 角色 → 类型 → 准入 → 建卡；四队列落账

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L3.1 语义判定表 | 逐对象 role/verdict/逐字引文 | 有 | 03-knowledge/intake/ch01.verdicts.yml |
| L3.2 单元卡 | admit 队列落成卡 | 有 | 51 项（需 ≥1） |
| L3.3 分类账 | admit/pending/reject 逐对象可查，不只存在判定表里；且账本可由磁盘重算，不靠手维护 | 有 | 79 个对象已入账，admit 待建 0 |
| L3.4 mention 表 | reject 不删除，进池可复活（P8）：判过但没建卡的对象逐条可查，附原文引文与复活条件 | 有 | 28 项在池（缺口 16 / 类型 7 / reject 5），与判定表一致 |

## L4 证据层

手册：§3.2 ④  §8.3-4；职责：9 列证据表、claim_scope、original_quote 逐字、independence_group

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L4.1 证据目录 | 证据与卡分离，按类型分目录 | 有 | 03-knowledge/evidence |
| L4.2 9 列证据表 | evidence_id / ku_id / field / source_id / source_span / original_quote / claim_scope / independence_group / accessed_date | 有 | 51 项（需 ≥1） |
| L4.3 字段级证据覆盖 | 卡里每个有值的专有字段都有证据行接住（引文住在证据表，不在卡里） | 有 | 51/51 张卡做到字段级证据全覆盖（national-museum-of-denmark, christian-jurgensen-thomsen, christopher-stringer, daniel-wilson, lewis-mumford, louis-leakey, marek-kohn, milford-wolpoff, steven-mithen, altamira, arnhem-land, auditorium-cave, aurignac, el-castillo, english-lake-district, font-de-gaume, hunan, langdale-pike, lascaux, melka-kunture, olary, olduvai-gorge, pech-merle, sahara, saint-acheul, tassili-n-ajjer, vallon-pont-d-arc, cord-marked-decoration, ground-and-polished-stone-tools, levallois-technique, art-history, history-of-the-world, the-transformations-of-man, the-visual-arts-a-history, world-history-a-new-perspective, biface, civilization, composite-tool, design, history, mesolithic, neolithic, out-of-africa, palaeolithic, prehistoric, prehistory, stone-age, three-age-system, writing-system, holmgaard-bow, lascaux-cave-paintings） |
| L4.4 来源 doc_id 可对齐 | sources[].doc_id 存在，evidence.source_id 才能精确等于它 | 有 | 51/51 张卡在 sources[] 顶层有 doc_id |

## L5 判读层

手册：§3.2 ⑤  §8.3-5；职责：证据行级 / 陈述句级 / 组合级三层判读

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L5.1 证据行判读 | evidence_id → claim_ids / stance / support_review | 有 | 51 项（需 ≥1） |
| L5.2 陈述句判读 | claim_id → outcome（supported/partial/unsupported/unverifiable） | 有 | 51 项（需 ≥1） |
| L5.3 组合支持 | 多段/多源合证及各自角色 | 有 | 10 项（需 ≥1） |

## L6 状态层

手册：§3.2 ⑥  §8.3-6；职责：逐陈述 → 字段 → 整卡取最低；状态是派生的，不手填（P5）

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L6.1 状态派生器 | evidence_status / confidence 由证据算出并回写 | 有 | scripts/status.py |
| L6.2 卡片状态来源 | 卡上 evidence_status 是派生结果，不是人写的一句话 | 有 | 51/51 张卡带派生标记；派生器已就位 |

## L7 关系层

手册：§3.2 ⑦  §8.3-7；职责：受控谓词 + domain/range + 双向写 + 门禁放行 + 去重成边

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L7.1 受控谓词表 | 44 谓词及 domain/range，未列入者不得使用 | 有 | 01-domain/predicates.yml |
| L7.2 关系门禁 | 正式边经 _relation_reviews.jsonl 显式判读放行 | 有 | 03-knowledge/evidence/_relation_reviews.jsonl |
| L7.3 关系谓词合法 | 卡内 relation_type 全部落在谓词表内 | 有 | 14 条卡内边 / 12 种谓词，全部在表内 |
| L7.4 关系导出 | 去重后的边集可被下游读 | 有 | 03-knowledge/relations.json |
| L7.5 图谱 | 关系可视，边可点回卡 | 有 | 03-knowledge/graph.json |

## L8 结构层

手册：§3.2 ⑧  §8.3-9；职责：KU → Topic → Theme → Dimension → Domain，纯语义涌现

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L8.1 结构目录 | topic/theme/dimension/domain 四层可存放、可休眠 | 有 | 四层齐备，topics 5 个、themes 休眠（2 条苏醒条件）、dimensions 休眠（2 条苏醒条件）、domains 休眠（2 条苏醒条件） |
| L8.2 发现门槛（≥20 KU） | 攒够 20 个新 KU 才触发一次增量发现 | 有 | 51 项（需 ≥20） |
| L8.3 Topic 落成 | 至少一个可说清研究问题的 Topic（≥2 KU） | 有 | 5 个主题、50 个 KU 已归属、1 个 KU 在待定池（51 张卡总账） |

## L9 呈现层

手册：§3.2 ⑨  §8.3-7；职责：索引、图谱页、结构索引，全部派生不手改

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| L9.1 知识元索引 | units/_index.json 与卡一致 | 有 | 03-knowledge/units/_index.json |
| L9.2 索引重建器 | 索引可重算，不靠手维护 | 有 | scripts/index.py |
| L9.3 图谱页 | graph.html 打开即见关系 | 有 | 03-knowledge/graph.html |

## G 门禁

手册：§10 放行顺序；职责：机械检查与语义审阅分开，不能用退出码替代判断

| 项 | 物证 | 状态 | 实测 |
|---|---|---|---|
| G.1 统一只读检查 | 一键报出卡片/证据/索引/图谱的全部不一致 | 有 | scripts/check_pipeline.py |
| G.2 语义审阅覆盖 | 逐陈述有审阅结论，正文改过则旧判读失效 | 有 | 286 条陈述全部有审阅结论且未过期（卡片 51 张，非 supported 0 条，未引用证据 0 条） |
| G.3 引文反查 | 判定表每条引文逐字命中原文 | 有 | scripts/verdicts.py |
| G.4 卡片体检 | 必填、受控值、来源计数、候选类型建卡 | 有 | scripts/check_card.py |

## 台账判不了、须人决定

| 编号 | 事项 |
|---|---|
| P1 | 是否为本章补 content_list，或放弃 L2.2 覆盖核对 |
| P2 | 9 列证据照搬手册，还是按 8 类裁剪（如去掉 bibliographic_fact 级） |
| P3 | claim_id 生成规则（内容指纹 / 序号 / 两者） |
| P4 | 44 谓词全量引入，还是先只开本章需要的子集 |
| P5 | L6.1 上线前，卡上 evidence_status 是否允许保持现填值（现为无据自称） |
