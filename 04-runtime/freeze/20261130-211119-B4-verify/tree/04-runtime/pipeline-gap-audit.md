# 跑完一遍流程：断在哪、缺什么、打通到哪

> 2026-11-30（v2）。对象：my-agent vs《知识蒸馏系统搭建手册》。
> 做法：按手册 §8.3 九步实跑，凡跑不动的记卡点；再用 `01-domain/pipeline-coverage.yml` 把九层对成 32 项物证。
> v1 只做了审计（6/32）。v2 把 **L4→L7 + L9 在一张卡上打通**（25/32）。
> v3 做批量前置三件：建分类账、判读分卡、换型压测（26/32，三张卡跨三类型）。
> 本文件是人的结论；数字全表见 `pipeline-coverage.md`（脚本生成，勿手改）。

## 一句话

**证据、判读、状态、关系、派生五层已经接上，且是在真语料上接的**（`works/holmgaard-bow.md`）。仍然空的只有：转写覆盖核对、分类账与 mention 表、结构层（L8）、语义审阅覆盖。

覆盖台账：**32 项物证，具备 27 项，缺 5 项**（v1 为 6 项，v2 为 25 项，v3 为 26 项，v4 为 27 项；仍缺 L2.2、L3.4、L8.1、L8.3、G.2）。

| 层 | v1 | v2 | 现状 |
|---|---:|---:|---|
| L1 来源 | 1/2 | **2/2** | 补 `02-sources/registry.yml`（含独立性组） |
| L2 转写 | 1/2 | 1/2 | 仍无 `content_list`，覆盖核对做不了 |
| L3 提炼 | 2/4 | **3/4** | 补 `ledger.yml`；mention 表仍缺 |
| L4 证据 | 0/4 | **4/4** | 9 列表 12 行，doc_id 9/9 对齐 |
| L5 判读 | 0/3 | **3/3** | 行级 / 陈述级 / 组合级三件套 |
| L6 状态 | 0/2 | **2/2** | `status.py` 派生并回写 |
| L7 关系 | 0/5 | **5/5** | 谓词表 + 门禁 + 边集 + 图谱 |
| L8 结构 | 0/3 | 0/3 | 单卡不成立，见第四节 |
| L9 呈现 | 0/3 | **3/3** | 索引 / 关系 / 图谱 / 图谱页 |
| G 门禁 | 2/4 | 3/4 | 加了 `check_pipeline.py`；语义审阅仍缺 |

## 一、v3 批量前置：建账 → 分卡 → 换型压测

单卡跑通不等于能批量。批量前补了三件，顺序不能换：账要先立（定义「做完」的判据），
文件要先拆（否则并行建卡互相覆盖），类型要先换（否则只在最小的一类上验过）。

### A 建分类账（L3.3，25 → 26/32）

`scripts/ledger.py` 从三处事实源机械生成 `03-knowledge/ledger.yml`，79 个对象一行：
verdict / type-or-gap / card / evidence / status / matched_by。可 `--check` 对账、`--todo` 出待建清单。

| 数字 | 值 | 怎么来的 |
|---|---:|---|
| 对象 | 79 | cases.jsonl |
| admit / pending / reject / 缺口 | 51 / 23 / 5 / 16 | cases.jsonl + 判定树 |
| 已建卡 / 有证据表 | 9 / 5 | units/ 与 evidence/ 实际文件 |
| admit 待建 | **42** | 自动算出，不用手数 |

匹配规则严格三序（`title` → `name_en`/`name_original` → `ledger-overrides.yml`），三条不中写 null，
**不许模糊匹配凑数**。两条守卫：一张卡被两个对象命中、卡未被任何对象命中，都会在输出里报警。

顺手修掉 `_catalog.md` 的「建卡 8 张」：改为指向 `ledger.py` 的 `cards_on_disk`，并注明手写数字已漂移过一次。

### B 判读三件套按卡拆分

原来是三个全局文件。全局意味着「写这张卡 = 重写所有人的判读」，两卡并行时后写的赢，前一张静默消失。
`scripts/split_reviews.py` 拆成 `<type>/<slug>.review.yml` / `.claims.jsonl` / `.bundles.yml`，一卡一份。

| 项 | 结果 |
|---|---|
| 迁移量 | 行级 21 / 陈述 18 / 组合 3，回环比对**丢失 0** |
| 读取点 | `status.py`、`check_pipeline.py`、`pipeline_check.py`、`evidence-schema.yml` |
| 覆盖台账 | L5.1–L5.3 从 `kind: file` 改 `kind: glob`，判据未放宽 |
| 例外 | `_relation_reviews.jsonl` 仍是全局——边天然跨卡，拆开必然重复；改为 `index.py --check` 拦重复 edge_id |

### C 换型压测：三张卡、三个类型

| 卡 | 类型 | 有值字段 | 有据字段 | 证据行 | 陈述 | 派生状态 |
|---|---|---:|---:|---:|---:|---|
| `persons/louis-leakey` | person | 4 | 4 | 4 | 4 | **source_backed** |
| `places/olduvai-gorge` | place | 7 | 6 | 7 | 8 | unverified |
| `terms/composite-tool` | term | 11 | 9 | 10 | 11 | unverified |

三张证据规模相近，结论分叉的原因只有一个：**字段里混了原文没有的东西**。
place 是 `modern_name` 里的英文名（全章只有 `Oldowan`，没有 `Olduvai`），
term 是 `term_original: composite tool` 与填错位的 `reading_method`。
各一条 `unverifiable`，按「整卡取最低」压到 `unverified`。

**这不是误判，是派生规则在替我们数清有多少字段不是原文给的。** 详见 `type-misfits.md` §C2 与 S15–S17。

全库现状：证据 42 行 / 陈述 41 条 / 有证据表的卡 5 张 / 回归 43 项。
`check_pipeline.py --semantic` 现在**只**为那 3 条编目补全陈述失败——回归里按这个精确集合断言，
多了说明判砸，少了说明有人把 `unverifiable` 偷改成 `supported` 来过门禁。

## 二、这次竖井怎么打的（按层，带命令与数字）

**L1 来源 → 新建 `02-sources/registry.yml`**
给来源一个稳定 id `ch01-prehistory` 与独立性组 `book_design-history-zh`。证据表的 `source_id` 与 `independence_group` 从此有处可查，不再是自由文本。

**L4 证据 → `03-knowledge/evidence/works/holmgaard-bow.md`（9 列，12 行）**
每行带逐字引文与行号，全部来自 L79 同一段。`original_quote` 由 `check_pipeline.py` 回查原文行区间，改一个字就报错。
先决动作：`scripts/migrate_source_ref.py` 把 9 张卡的 `sources[].evidence_ref.doc_id` 拍平到顶层（搬 5–10 行/卡，回环校验丢失 0）。不做这步，`evidence.source_id` 取不到值。

**L5 判读 → 三件套**
`_review.yml`（12 条行级，stance 四值受控）／`_claim_reviews.jsonl`（10 条陈述，含内容指纹）／`_support_bundles.yml`（2 条合证）。

**L6 状态 → `scripts/status.py`**
逐陈述 → 字段 → 整卡取最低，回写 `evidence_status` + `status_source: derived`。只算状态，不碰 `confidence`（field-schema 规定它不由来源数派生）。

**L7 关系 → `01-domain/predicates.yml`（6 个谓词 / 3 对）+ `_relation_reviews.jsonl`（3 条边）**
`check_card.py` 新增谓词与 domain/range 校验。三条旧边里：`applied` 改 `applies`；两条 `associated_with`（手册禁止）改 `discovered_at` / `discovery_site_of`。
一条**判为 pending**：`national-museum-of-denmark --applies--> three-age-system` —— 原文的施动者是威尔逊（个人），博物馆是施用场所。方向误置不能靠「带引注」转正。

**L9 呈现 → `scripts/index.py`**
`units/_index.json`、`relations.json`、`graph.json`、`graph.html`。双向边去重成 1 条（`exemplifies` 那对本来只有正向，补了 `composite-tool` 的回边）。断言指纹只取正向那一侧的 note——反向卡的措辞是回边说明，改它不该让判读失效。

**G 门禁 → `scripts/check_pipeline.py`（六组，只读）**
A 卡片 / B 证据 / C 判读 / D 状态 / E 关系 / F 派生。`--semantic` 额外要求每条陈述 supported。

## 三、竖井暴露的四个新问题

**F6 8 张卡的状态是虚的，派生一跑就掉下来**
手写 `source_backed` 的 9 张卡，派生结果是 1 张 `source_backed`（候姆皋弓）+ 8 张 `unverified`（没有证据表）。
这不是脚本挑刺：那 8 张卡确实一个证据行都没有。v1 说的「假可信」到此有了实测后果——不是推测。

**F7 谓词层缺的不是表，是「谁在施动」**
`applied_in` / `applies` 这对谓词假定机构能当施动者。本章的原句是「威尔逊以三时代系统为依据，在丹麦国家博物馆……重排古器陈列」，机构只是场所。
这条边判了 pending，并按手册「谓词缺口进候选池」登记 `installed_in`（term → institution）。**没有为了让边通过而改谓词定义。**

**F8 同段 12 条证据，不构成独立印证**
12 行证据全在 L79、同属 `book_design-history-zh`。按 §6.4，单源封顶 `source_backed`；`partially_verified` 要 ≥2 个独立组。
这条最容易被忽略：**证据条数不等于独立性**。想升档，得去查博物馆藏品记录或独立学术著作，不是把同一段拆成 12 行。

**F9 断言的粒度要选对，否则指纹天天过期**
第一版把「反向卡 note」也算进边指纹，补完回边立刻报「判读已过期」。指纹只该覆盖**判读当时看过的那句话**（正向 note），不该覆盖镜像措辞。

## 四、仍然缺的 6 项与处置

| 项 | 为什么还缺 | 处置 |
|---|---|---|
| L2.2 覆盖核对 | 只有 `.md` 与 `.pdf`，无 MinerU `content_list` | 等你定 P1：补 `content_list` 或放弃这项 |
| L3.4 mention 表 | reject 5 条无处落账，等于删了 | 同上，批量时建 `mentions.jsonl` |
| L8.1–8.3 结构层 | **单卡不成立**：Topic 至少 2 个 KU，发现门槛 20 KU | 批量建卡后再做，现在凑 Topic 就是编 |
| G.2 语义审阅覆盖 | 无 `semantic_review.py`，判读覆盖率算不出来 | 有 10 条陈述后可写，优先级低于批量建卡 |

L8 我**没有**为了让台账好看去建 `structure/`：一张卡只能得到一个「Topic」，那是自欺。回归里有一条用例专门锁住「L8 必须仍为空」。

## 五、下一步：批量建卡（模板与前置都齐了）

单卡闭环的价值是给了后续 42 个 admit 一个可复制的形状：

1. 迁 doc_id（已全库完成，新卡照 `sources[].doc_id` 写）
2. 建卡 → 填 9 列证据（每条引文回查行区间）
3. 写本卡的三件套 `<type>/<slug>.review.yml` / `.claims.jsonl` / `.bundles.yml`（指纹由脚本算，别手填）
4. `status.py --write` 定状态，`index.py` 重建派生，`check_pipeline.py` 收口
5. 每批建完跑 `pipeline_check.py --strict`，看覆盖率是否真的在涨

42 个 admit 里 publication 5 条、person 13 条大多是「文献综述里的作者」——按 F6 的口径，这些卡大概率只能是 `unverified`（只有一句提及）。**建卡前先按 admission 四问筛一遍**，别把 mention 建成卡。

## 六、要你定的五件事（状态更新）

| 编号 | 事项 | 现状 |
|---|---|---|
| P1 | 是否补 `content_list` 做转写覆盖核对 | 仍未做，L2.2 因此空缺 |
| P2 | 9 列照搬还是按 8 类裁剪 | **已按「照搬」落地**，写在 `evidence-schema.yml` 的 provisional，等你否 |
| P3 | `claim_id` 规则 | **已用「稳定序号 + 内容指纹」**：id 不随文本变，改动由指纹拦 |
| P4 | 44 谓词全量还是子集 | **先开 6 个**（3 对），未出现的语义不开谓词 |
| P5 | `status.py` 上线前手写状态怎么处理 | **已解决**：全部改派生，8 张降为 `unverified` |

## 七、复现（全部只读或可回滚）

```bash
cd my-agent

# 竖井全链
python scripts/migrate_source_ref.py --check      # 待迁 0
python scripts/status.py                          # 差异 0；--write 回写
python scripts/index.py                           # 重建索引/关系/图谱
python scripts/index.py --check                   # 过期 0
python scripts/check_pipeline.py                  # 机械错误 0
python scripts/check_pipeline.py --semantic       # 每条陈述 supported

# 覆盖与回归
python scripts/pipeline_check.py                  # 26/32
python scripts/pipeline_check.py --strict         # 有缺项退 1
python tests/run_tests.py                         # 36 项

# 前段链路（v1 已验，未变）
python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md --damage
python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml \
    --check-quotes 02-sources/ch01-prehistory/ch01-prehistory.md \
    --jsonl 03-knowledge/intake/ch01.cases.jsonl --summary
python scripts/check_card.py 03-knowledge/units/*/*.md --source-root .
python scripts/boundary_audit.py --check
```

闸门被验证过会拦（在副本上实做，原件未动）：改引文一字 → B 组报「引文不在 L79 内」；改陈述文本 → C 组报指纹过期；手改 `externally_verified` → D 组报「≠ 派生」；派生文件过期 → F 组报不一致。
