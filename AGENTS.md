# my-agent 总纲 v0.5

只保留铁律与路由。细则下沉到 `01-domain/` 与 `scripts/` 的就地注释。

类型基准：`D:/知识库/知识元分析(2)/INFO-KU/知识元内容与字段详细说明.md`（8 类）。
工作流权威：`01-domain/workflow.yml`（11 环节，谁做写死）。
证据权威：`01-domain/evidence-schema.yml`（9 列 / claim_scope / 状态派生 / 指纹）。
判读存放：`03-knowledge/evidence/<type>/<slug>.review.yml | .claims.jsonl | .bundles.yml`，一卡一份。
            `_relation_reviews.jsonl` 例外仍为全局——边天然跨卡，拆开必然重复。
关系权威：`01-domain/predicates.yml`（未列入者不得使用）。
边界审查：`scripts/boundary_audit.py` + `04-runtime/boundary-findings.md`。
管道覆盖：`01-domain/pipeline-coverage.yml` + `04-runtime/pipeline-gap-audit.md`。

## 七条铁律

1. **Agent 做语义，脚本做机械。** 脚本不判类型、不判关系方向、不判知识结构。机械抽取覆盖率实测 41.8%（放宽到子串 50.6%），所以脚本只能当提词器，不能当抽取器。
2. **两份权威，各管一段。** 改类型只改 `01-domain/type-registry.yml`；改字段只改 `01-domain/field-schema.yml`。禁止在脚本、文档、卡片里另存第二份清单。
3. **新类型先进候选。** `candidates` 只记录观察，不进判定树，不得用于建卡。晋升需 ≥3 例实证来源；`archive` 与 `service` 例外，出现第 1 例即重议。
4. **未填即否，但必须回看缺口。** 判定器是闭世界：未填特征视为否。每次定类都要检查 `待填特征`，不得把「跑出结果」当成「判定正确」。
5. **来源只读，无据不写。** `02-sources/` 只追加。卡内每个事实须有来源定位；未查清写「未核对」，不适用写「不适用」并给理由，禁止编造值凑完整。
6. **缺口不是类型，是待裁决的对象集合。** 8 类装不下的东西一律进 `01-domain/gap-register.yml`，不得硬塞进某个类型，也不得为了让卡片落位而改判。缺口转正是人的决定，不是脚本的结果。
7. **位置不等于质量。** 判定是单条前缀链，第 d 位的类型其自身判据必然只占约 1/d 的边界。所以「某类型判据贡献低」「某类型判据空间小」都不是缺陷证据，只是排列后果。审查类型时先做结构去偏，再谈设计好坏（`boundary_audit.py` 的 M8 自动做这件事）。

## 五道不可绕过的闸门

| 闸门 | 命令 | 不通过意味着 |
|---|---|---|
| 引文反查 | `python scripts/verdicts.py <判定表> --check-quotes <原文>` | 有引文与原文不符 → 可能是编造，回改判定 |
| 判定自洽 | `python scripts/classify.py --batch <cases.jsonl>` | 特征名错、子类不受控、禁止角色给了 admit、缺口对象被 admit |
| 卡片体检 | `python scripts/check_card.py <卡片> --source-root .` | 缺必填、缺 doc_id、候选类型建卡、受控值非法、谓词表外或 domain/range 不符 |
| 边界审查 | `python scripts/boundary_audit.py --check` | 死类型（判据空间为 0）、类型定义在判定树上无叶子 |
| 全链一致 | `python scripts/check_pipeline.py [--semantic]` | 证据引文与原文不符、判读指纹过期、状态手写、关系缺判读或缺反向、派生文件过期、判读没按卡存放 |

## 路由

| 要做的事 | 去哪里 |
|---|---|
| 摄入一章原文 | `01-domain/workflow.yml` 的 S1–S10，或 `commands.all` 一条命令 |
| 查原文有没有跨页断裂 | `python scripts/intake.py <章节> --damage` |
| 查 md 漏没漏 PDF 上的正文 | `python scripts/coverage_audit.py` → `04-runtime/transcription-coverage.md`；缺口登记在 `01-domain/transcription-gaps.yml` |
| 查判过但没建卡的对象在哪 | `python scripts/mentions.py --list` → `03-knowledge/intake/ch01.mentions.yml`（P8 复活池） |
| 查判读有没有过期 | `python scripts/semantic_review.py --check` → `04-runtime/semantic-review.md` |
| 抽候选（不全，只是提词） | `python scripts/intake.py <章节> --out 03-knowledge/intake/<id>` |
| 写语义判定 | 照 `03-knowledge/intake/ch01.verdicts.yml` 的格式，每条必须有逐字引文 |
| 定一个对象的类型 | `python scripts/classify.py --name ... --feature ...`（缺口返回 3） |
| 查某类型该写哪些字段 | `python scripts/classify.py --fields work` |
| 体检一张卡 | `python scripts/check_card.py <卡片路径> --source-root .` |
| 把外部卡片搬进来 | `python scripts/adapt_card.py <卡片> --draft 03-knowledge/drafts` |
| 证明搬键没丢值 | `python tests/check_roundtrip.py --src <原语料> --draft 03-knowledge/drafts` |
| 记一个缺口或契约缺陷 | `01-domain/gap-register.yml` |
| 改外部体系映射 | `01-domain/foreign-map.yml` → 重跑适配 + 回环校验 |
| 改类型表 | `01-domain/type-registry.yml` → 跑 `python tests/run_tests.py` |
| 改字段契约 | `01-domain/field-schema.yml` → 跑 `python tests/run_tests.py` |
| 改判定顺序或闸门 | `01-domain/decision-tree.yml` → 跑 `python tests/run_tests.py` |
| 改准入规则 | `01-domain/admission.yml` |
| 查四套体系差异与收敛代价 | `01-domain/adaptation-matrix.md` |
| 记一次误判 | `04-runtime/type-misfits.md` |
| 看某章摄入结论 | `04-runtime/ch01-intake-report.md` |
| 审查类型边界（不是判对象） | `python scripts/boundary_audit.py --report 04-runtime/boundary-audit.md` |
| 看边界审查的结论与待决 | `04-runtime/boundary-findings.md`（F1–F8，逐条带语料证据） |
| 改边界审查的阈值或字段映射 | `01-domain/boundary-audit.yml` → 重跑 `boundary_audit.py` + 回归 |
| 查整条管道九层缺哪层 | `python scripts/pipeline_check.py`（32 项物证，`--strict` 可当门禁） |
| 知道做到哪一步了 | `python scripts/ledger.py`（79 对象逐行），`--todo` 出待建 42 张清单 |
| 42 张建到第几批了 | `python scripts/batch.py --list`；`--next` 出下一批；`--check` 是门禁（批次与待建集合互等） |
| 要批量建卡 | 先读 `05-handoff/批量建卡-索引.md`（7 批路线 + 跨批依赖），再逐批贴 `05-handoff/batches/Bn.md` |
| 切批理由与已知原文错误 | `01-domain/batch-plan.yml`；原文错字清单在 `known_source_errors`，一律照录不改 |
| 判读文件为何一卡一份 | `python scripts/split_reviews.py --check`；全局单文件会让并行建卡互相覆盖 |
| 看跑完流程断在哪、缺什么 | `04-runtime/pipeline-gap-audit.md`（F1–F9，带实测数字） |
| 改覆盖台账 | `01-domain/pipeline-coverage.yml` → 重跑并同步审计报告数字（回归会拦） |
| 给一张卡建证据表 | 照 `03-knowledge/evidence/works/holmgaard-bow.md`，契约见 `01-domain/evidence-schema.yml` |
| 改证据契约（9 列/scope/派生规则） | `01-domain/evidence-schema.yml` → 同步 `status.py` 与 `check_pipeline.py` → 回归 |
| 定状态 | `python scripts/status.py`（差异应为 0）；回写用 `--write`，手改无效 |
| 重建索引/关系/图谱 | `python scripts/index.py`；查过期用 `--check` |
| 看/重建交互知识图谱 | `python scripts/build_explorer.py` → `06-viz/knowledge-graph.html`；改样式只动 `scripts/explorer_template.html`，别手改产物 |
| 加或改关系谓词 | `01-domain/predicates.yml`（domain/range 强制）→ 重跑 `check_card` + `index` + `check_pipeline` |
| 建/改主题（L8） | 只改 `03-knowledge/structure/topics/*.md` 的研究问题与 overrides，**别手改成员表**（在 `members:auto` 标记里，脚本重算）；契约 `01-domain/structure-policy.yml`，核验 `python scripts/structure.py --check` |
| 把 evidence_ref 拍平 / 补 doc_id | `python scripts/migrate_source_ref.py --check` → 执行（带回环校验） |
| 看系统当前可信度 | `README.md` 的「已知限制」 |

## 改配置的固定动作

```
改 yml → python scripts/classify.py --check-config
       → python scripts/boundary_audit.py --check      # 结构层没坏
       → python scripts/status.py                      # 状态仍派生一致
       → python scripts/index.py                       # 派生文件重建
       → python scripts/check_pipeline.py              # 全链一致
       → python tests/run_tests.py                     # 行为没变
       → 记录改动理由
```

六步任一失败即回滚。回归用例只增不减；删用例必须写明哪条设计被推翻。

## 建卡前自问四句

1. 原文对它有超出「名字」的陈述吗？没有 → reject（记 mention）。
2. 它是某条正式关系的不可替代端点吗？不是 → pending。
3. 它的身份在 8 类里说得清吗？说不清 → gap，不建卡。
4. 我要写的字段值，原文里有吗？没有 → 写「未核对」，不填。
5. 它是论述对象，还是句子里顺带一提的地点／机构？后者即使被判成 admit，也要写明「何以此地值得单独成卡」，
   否则不建卡（第1章 19 个 context-admit 里只有 2 个建了卡，这个取舍此前全靠感觉，见 `boundary-findings.md` F6）。
