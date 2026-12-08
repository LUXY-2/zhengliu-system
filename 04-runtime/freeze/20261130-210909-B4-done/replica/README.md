# my-agent

个人知识蒸馏系统。类型基准：`D:/知识库/知识元分析(2)/INFO-KU/知识元内容与字段详细说明.md`（8 类）。

五步已落地：**① 类型适配 → ② 外部卡片适配 → ③ 章节摄入工作流 → ④ 边界审查**（审类型体系）**→ ⑤ 证据层竖井**（L4 证据 / L5 判读 / L6 状态 / L7 关系 / L9 派生，在一张卡上跑通）。管道覆盖审计见 `04-runtime/pipeline-gap-audit.md`。

## 一句话立场

**脚本做机械，Agent 做语义，谁都不越界。**

这不是口号，是有实测数字支撑的取舍：设计史第1章 79 个知识元里，纯正则只认得出 **33 个（41.8%）**；放宽到子串匹配也只有 40 个（50.6%）。所以本系统不提供「一键全自动」，只提供「机械环节做死 + 语义环节显性化 + 引文可反查」。

## 现在能跑什么

```bash
cd my-agent

# ── 章节摄入（第三步）──────────────────────────────
# 1. 断裂检测：找出跨页截断与标题错位
python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md --damage

# 2. 候选抽取：只抽四种可达形态，不猜无括注的专名
python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md \
    --out 03-knowledge/intake/ch01

# 3. 引文反查：82 条引文必须逐字命中原文（防编造的唯一硬闸门）
python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml \
    --check-quotes 02-sources/ch01-prehistory/ch01-prehistory.md \
    --jsonl 03-knowledge/intake/ch01.cases.jsonl --summary

# 4. 判定自洽：走判定树，校验特征/子类/角色/缺口
python scripts/classify.py --batch 03-knowledge/intake/ch01.cases.jsonl

# 5. 建卡体检
python scripts/check_card.py 03-knowledge/units/*/*.md --source-root .

# ── 竖井：证据 → 判读 → 状态 → 关系 → 派生（第五步）──
python scripts/migrate_source_ref.py --check       # 来源引用是否还有嵌套（待迁 0）
python scripts/status.py                           # evidence_status 派生，差异应为 0
python scripts/status.py --write                   # 回写派生值 + status_source: derived
python scripts/index.py                            # 重建 _index.json / relations.json / graph.json / graph.html
python scripts/index.py --check                    # 派生文件是否过期
python scripts/check_pipeline.py                   # 六组只读检查，机械错误应为 0
python scripts/check_pipeline.py --semantic        # 另要求每条陈述 supported

# ── 类型与卡片（第一步、第二步）────────────────────
python scripts/classify.py --check-config        # 配置自洽
python scripts/classify.py --fields work         # 查某类该写哪些字段
python scripts/classify.py --name "手斧" --feature artifact_class=true   # 定类（缺口返回 3）
python scripts/adapt_card.py --dir <外部卡目录> --draft 03-knowledge/drafts   # 适配外部卡片

# ── 边界审查（第四步）：审查类型体系本身，不是判对象 ──
python scripts/boundary_audit.py --check                    # 只报硬问题：死类型、定义无叶子
python scripts/boundary_audit.py --report 04-runtime/boundary-audit.md   # 11 项指标全表

# ── 管道覆盖（第五步）：手册九层，缺哪一层 ──────────────
python scripts/pipeline_check.py                # 32 项物证，当前 6 项具备
python scripts/pipeline_check.py --layer L4     # 只看证据层
python scripts/pipeline_check.py --report 04-runtime/pipeline-coverage.md
python scripts/pipeline_check.py --strict       # 有缺项退 1（可接 CI）

# ── 回归 ──────────────────────────────────────────
python scripts/batch.py --list   # 42 个 admit 分 7 批，看每批已建几张
python scripts/batch.py --check  # 门禁：批次与 ledger 待建集合互等（不重不漏）

# ── 回归 ──────────────────────────────────────────
python tests/run_tests.py       # 47 项：13 正例 + 4 负例 + 2 体检 + 2 适配 + 6 端到端 + 7 边界 + 5 覆盖
                                #      + 5 竖井 + 2 竖井负例 + 4 账本 + 3 分卡 + 4 分批
```

实测输出（2026-11-30，v0.5）：

```
[PASS] 配置自检
[PASS] 正例 13/13
[PASS] 负例：禁止角色 given admit / 非法子类 / 非法结论 / 特征名拼错
[PASS] 体检器：结构完整样例通过 / 四类错误全部拦下
[PASS] 适配器：外来键识别与计数 / 草稿保留外来键与原文正文
[PASS] 端到端：断裂检测命中 4 处已知缺陷
[PASS] 端到端：82 条引文逐字反查通过
[PASS] 端到端：判定表 79 项、缺口 16、拒绝 5
[PASS] 端到端：79 条判定与期望全一致
[PASS] 端到端：9 张单元卡体检 0 错误
[PASS] 缺口：命中 gap 返回 3 且标注不得建卡
[PASS] 缺口：缺口对象给 admit 必须被拦
[PASS] 边界：无死类型、无脱节叶子
[PASS] 边界：13 特征 / 8192 组合 / 12 个叶子
[PASS] 边界：place 判据空间 48、深度 8
[PASS] 边界：M7 由位置解释（<5pp）
[PASS] 边界：死特征恰为 one_time_occurrence
[PASS] 边界：弱证据率 place=100% / term=0%
[PASS] 边界：三个缺口可用率均 < 0.6
[PASS] 覆盖：九层齐备、32 项物证
[PASS] 覆盖：当前基线 26/32 具备
[PASS] 覆盖：L8 结构层仍整层为空（单卡不成立）
[PASS] 竖井：状态派生与卡上一致（差异 0）
[PASS] 竖井：索引/关系/图谱均未过期
[PASS] 竖井：统一检查 0 错误（42 证据 / 41 陈述 / 3 边）
[PASS] 竖井：--semantic 只因编目补全的 3 条失败
[PASS] 账本：79 对象 / 51 admit / 待建 42
[PASS] 分卡：有证据表的卡 5 张，就有 5 份行级判读
[PASS] 负例：泛关联 associated_with 被谓词表拦下 / 引文改动一字即不通过
全部通过
```

## 边界审查：审查类型体系，不是判对象

第四步做的是另一件事。前三步回答「这个对象是哪类」，边界审查回答「这套类型本身站不站得住」。
11 项指标全部从 `01-domain/*.yml` 算出，不接受无据的「边界模糊」。

关键结果（第1章 79 个对象，13 特征全枚举 8192 组合）：

| 指标 | 结果 | 说明 |
|---|---|---|
| 判定体系形态 | **单条前缀链**，11 节点无并列分支 | 任何两类型互斥，「既是 A 又是 B」只能二选一 |
| 未命中出口 | 占判据空间 **0.11%**（9/8192），现实 0 例 | 分类接近全函数，安全阀形同虚设 |
| 字段区分度 | 最高 J=**0.094** | 边界完全由判定树承担，判定树质量即全部质量 |
| 弱证据建卡 | place **18/18**、institution **1/1** | 这两类是「语境提及」的默认归宿 |
| 缺口字段可用率 | 25% / 20% / 20% | 均低于 60% 阈值 → 确认现有 8 类装不下 |
| 死特征 | `one_time_occurrence` 0/79 | 与 event 的 0 admit 是同一件事的两条证据 |

**最重要的一条是否定性的**：M1（判据空间体积）与 M7（边界自身贡献率）都只反映位置——
M7 与 1/深度 的偏差最大 1.8pp。它们能证明「这是单链」，但**不能当类型质量评分**。
把它当评分，会得出「place 设计得差、该重排顺序」的错误结论。详见 `04-runtime/boundary-findings.md` F3/F8。

## 流程打通的到哪：九层覆盖 26/32

把手册 §8.3 九个步骤实跑一遍，再用 `pipeline-coverage.yml` 逐条对成物证：

| 层 | 具备/项 | 结论 |
|---|---:|---|
| L1 来源 / L2 转写 / L3 提炼 | 6/8 | 来源登记、分类账已补；转写覆盖核对、mention 表仍缺 |
| L4 证据 / L5 判读 / L6 状态 | **9/9** | 五张卡打通（42 证据 / 41 陈述 / 判读按卡拆分） |
| L7 关系 | **5/5** | 6 个受控谓词（3 对）+ 门禁 + 边集 + 图谱；禁用谓词全部改判 |
| L8 结构 / L9 呈现 | 3/6 | L9 三类派生文件齐全；L8 单卡不成立，留待批量 |

**一句话**：v1 断在 S9；v2 把 L4–L7 与 L9 在一张卡上跑通；v3 补分类账、按卡拆分判读、并换三个类型各压测一张。
现在 5 张卡有证据表，状态全部由 `status.py` 算出。L8 仍未做——9 张卡凑不出可辩护的 Topic，凑了就是编。
详见 `04-runtime/pipeline-gap-audit.md`。

## 工作流：11 个环节，谁做写死

`01-domain/workflow.yml` 是唯一权威。核心分工：

| 环节 | 做什么 | 谁做 |
|---|---|---|
| S1 原文落档 | 复制入 `02-sources/`，记 SHA256 与已知缺陷 | 脚本 |
| S2 断裂检测 | 段末无标点 / 结构标题错位 / 段首孤字 | 脚本 |
| S3 候选抽取 | 括注专名、书名号、图版说明、年代 | 脚本（**上限 51%**） |
| S4 语义判定 | 每条给 type/gap + role + verdict + 逐字引文 | **Agent** |
| S5 引文反查 | quote 必须逐字在声明行区间内 | 脚本（防编造闸门） |
| S6 判定自洽 | 走树、校验特征与角色合规 | 脚本 |
| S7 分流 | admit / pending / reject / gap 四队列互斥 | 脚本 |
| S8 建卡 | 按 field-schema 填，无则写「未核对」 | **Agent** |
| S9 卡片体检 | 缺必填、候选类型建卡、受控值、来源计数 | 脚本 |
| S10 缺口聚合 | 缺口转正与否 | **人** |

## 第1章实跑结果

详见 `04-runtime/ch01-intake-report.md`。

| 项 | 数 |
|---|---:|
| 判定对象 | 79 |
| admit / pending / reject | 51 / 23 / 5 |
| 三个缺口实例 | species 5、archaeological_culture 5、artifact_type 6 |
| 原文断裂处 | 4（机械检测全部命中） |
| 建卡 | 9（体检 0 错误） |
| 证据行 | 12（仅 holmgaard-bow，其余 8 张待补） |
| 关系边 | 3（supported 2 / pending 1，双向均已写） |
| 派生状态 | source_backed 1 / unverified 8 |

## 目录

```
AGENTS.md                      总纲 v0.5：七条铁律 + 五道闸门 + 路由
01-domain/
  type-registry.yml            ★ 类型表（8 类 + 11 候选）
  field-schema.yml             ★ 字段契约（12 公共必填 + 条件字段 + 8 类专有字段）
  decision-tree.yml            ★ 判定树 v0.3（三道 gap 闸门，单条前缀链）
  gap-register.yml             缺口与缺陷登记（3 缺口 + 5 缺陷）
  workflow.yml                 ★ 摄入工作流 v1.1（11 环节，含实测覆盖率与边界审查）
  admission.yml                角色 + 准入四问 + 结论
  boundary-audit.yml           ★ 边界审查：11 项指标定义、阈值、缺口字段映射
  ledger-overrides.yml         对象名与卡名对不上时的兜底（现状为空）
  batch-plan.yml               ★ 42 个 admit 分 7 批（切批理由、对象、slug、行号、已知原文错误）
  pipeline-coverage.yml        ★ 管道覆盖：手册九层 → 32 项可核物证
  evidence-schema.yml          ★ 证据契约：9 列 / claim_scope / 状态派生 / 指纹
  predicates.yml               ★ 受控谓词（6 个 = 3 对，含 domain/range）
  foreign-map.yml              外部体系字段映射
  adaptation-matrix.md         四套体系对齐、收敛记录
02-sources/                    来源（只追加，不改写）
  registry.yml                 ★ 来源登记（id + 独立性组 + 校验值）
  _catalog.md                  人读目录与已知缺陷
03-knowledge/
  ledger.yml                   ★ 分类账（脚本生成，勿手改）
  intake/                      ch01 的候选 / 判定 / 用例
  units/                       9 张单元卡（8 类目录）+ _index.json（派生）
  evidence/                    ★ 证据表 + 判读三件套 + 关系门禁
  drafts/                      外部卡片适配草稿（26 张）
  relations.json / graph.json / graph.html   派生，勿手改
04-runtime/
  ch01-intake-report.md        第1章摄入报告
  type-misfits.md              误判记录（8 例个案 + S1–S11 结构性问题）
  adapt-report.md              外部卡片适配报告
  boundary-audit.md            ★ 边界审查数字全表（脚本生成，勿手改）
  boundary-findings.md         ★ 边界审查结论 F1–F8（人工撰写，带语料证据）
  pipeline-coverage.md         ★ 管道覆盖 32 项物证（脚本生成，勿手改）
  pipeline-gap-audit.md        ★ 流程断点与打通记录（人工撰写，F1–F9）
scripts/
  intake.py                    切段 / 断裂检测 / 候选抽取
  verdicts.py                  判定表编译 / 引文反查 / 统计
  classify.py                  判定树执行器（支持 gap 出口）
  check_card.py                卡片体检
  adapt_card.py                外部卡片适配器
  boundary_audit.py            ★ 边界审查器（M1–M11）
  pipeline_check.py            ★ 管道覆盖检查（九层 → 物证，`--strict` 可当门禁）
  ledger.py                    ★ 分类账（79 对象 → 卡/证据/状态，--check 对账，--todo 出待建清单）
  batch.py                     ★ 分批校验与进度（--check 门禁 / --list / --batch / --next）
  split_reviews.py             ★ 判读三件套按卡拆分（回环比对丢失 0 才删原文件）
  migrate_source_ref.py        ★ 来源引用拍平（evidence_ref → 顶层 + doc_id，带回环校验）
  status.py                    ★ 状态派生（evidence_status 由证据算，--write 回写）
  index.py                     ★ 派生索引 / 关系边集 / 图谱 / 图谱页
  check_pipeline.py            ★ 六组只读检查（卡片·证据·判读·状态·关系·派生）
05-handoff/                    可直接复制给别的模型执行的提示词
  批量建卡-索引.md              ★ 7 批路线图 + 跨批依赖 + 每批怎么用（先读这个）
  batches/B1.md                ★ B1 提示词（纯正文，全选复制即用）
  L4-L9-竖井提示词.md           单卡从「只有卡」做到「有证据/判读/状态/关系/索引」
  批量前置-提示词.md            建账 → 判读分卡 → 换型压测（已执行，留档）
tests/                         47 项回归（含端到端、边界、覆盖、竖井、账本、分卡与分批）
```

## 为什么是 8 类而不是 15 类

手册给 15 类，基准文档给 8 类。以你指定的基准文档为准，其余 7 类降为候选，只记录不建卡。

但第1章证明 8 类**确实不够**：物种、考古学文化、器类三类各攒了 5–6 例，无处安放。这三个缺口现在登记在 `gap-register.yml`，**没有擅自转正**——加类型是改契约，得你点头。

## 判定怎么分工

- **脚本**：走树、校验自洽、报告缺口。它不含任何类型常量，换领域只改 YAML。
- **Agent**：填特征、判类型、判准入。所有特征值必须来自原文陈述，脚本不猜。
- **人**：改契约、破类型门槛、裁定冲突。

## 已知限制

1. 机械抽取上限约 51%，剩下一半必须语义读。这是常态，不是待修 bug。
2. 除 institution 外，7 类无受控子类表（基准文档未列，不编造）。此时脚本不做子类校验。
3. 特征未填时被闭世界当作 false 继续走树（S9）。当前只报不拦；建议门槛：未填 > 3 项时拒绝给结论。
4. `bibliographic_identity` 无最低要件定义（S10），「题名 + 作者」即通过。
5. 同名异指（「文化」「岩石艺术」）无结构支持，只能靠 pending 兜住（S11）。
6. 51 个 admit 对象中只有 9 张卡。其余 42 个已切成 7 批（`01-domain/batch-plan.yml`），
   提示词逐批生成，路线图见 `05-handoff/批量建卡-索引.md`。
7. `movability` 字段尚未进 `field-schema.yml`，卡片已用但未经契约批准。
8. **判定是单条前缀链**，任何两类型互斥。「既是 place 又是 work」只能建两张卡 + relation，无多标签机制。
9. **未命中出口占判据空间 0.11%**，分类接近全函数。装不下的东西只能靠三道 gap 闸门显式表达；
   闸门漏掉的会被静默归入链尾（place/work），不会报错。
10. **准入层缺证据强度判据**。第1章 18 个 place 全部由「语境提及 + 单条证据」支撑却拿到 admit，
    实际只建了 1 张卡——这个取舍此前全靠人工感觉，`boundary-findings.md` F6 给了 Q5 草案但未生效。
11. **证据只覆盖 1/9 张卡**。候姆皋弓有 12 行证据、派生 `source_backed`；其余 8 张无证据行，
    派生后统一降为 `unverified`（原来手写的 `source_backed` 已按 P5 废弃）。这是当前系统最该先补的一处。
12. **12 行证据全在同一段**（L79），独立性组只有一个，故整卡封顶 `source_backed`。
    **证据条数不等于独立性**——想升到 `partially_verified`，得去找第二个独立来源，不是把同一段拆成 12 行。
13. **关系只有 3 条边，其中 1 条 pending**。`national-museum --applies--> three-age-system` 的施动者
    在原文里是威尔逊（个人），机构只是场所。已登记谓词候选 `installed_in`，没有为让边通过而改谓词定义。
14. **`movability` 与 `site_ref` 仍在契约外**，`status.py` 明确把它们排除在派生之外（否则会用未批准字段把状态拖下水）。
15. **L8 结构层未做**。单卡凑不出 Topic（≥2 KU），发现门槛 20 KU。回归里有一条用例锁住「L8 必须仍为空」。

## 等你定的五件事

1. **三个缺口是否转正**（8 类 → 11 类）。边界审查给了量化依据：字段可用率 25%/20%/20%，
   都低于「宜扩字段」的 60% 阈值（`boundary-findings.md` F5）。
2. **是否加 Q5「证据强度」进准入**（F6）。加了会把 18 个 place 从 admit 降为 pending，
   但已建的 2 张卡不受影响，只是从此要写「何以此地值得单独成卡」。
3. **交叉对象「必须两张卡 + 双向 relation」是否写入铁律**（F1）。
4. 是否加 `movability` 与 `site_ref` 两个 work 字段。
5. 原文错误是否允许在卡片里给出通行拼写；`bibliographic_identity` 是否收紧为「作者 + 出版者 + 年份」。

证据契约那 5 项（P1–P5）已有四项按默认值落地，仍待你确认或推翻：9 列照搬（P2）、
`claim_id` = 稳定序号 + 内容指纹（P3）、谓词先开 6 个（P4）、手写状态全部改派生（P5）。
唯一没动的是 P1——是否补 MinerU `content_list` 做转写覆盖核对。见
`04-runtime/pipeline-gap-audit.md` §六。
