# 跑完一遍流程：断在哪、缺什么、打通到哪

> 2026-11-30（v2）。对象：my-agent vs《知识蒸馏系统搭建手册》。
> 做法：按手册 §8.3 九步实跑，凡跑不动的记卡点；再用 `01-domain/pipeline-coverage.yml` 把九层对成 32 项物证。
> v1 只做了审计（6/32）。v2 把 **L4→L7 + L9 在一张卡上打通**（25/32）。
> v3 做批量前置三件：建分类账、判读分卡、换型压测（26/32，三张卡跨三类型）。
> v5 补齐剩余三处可做的门禁：转写覆盖核对（改对 PDF）、mention 表、语义审阅覆盖（30/32）。
> v6 建结构层 L8：五个 provisional 主题（成员由证据行号重算）+ 三个休眠层写明苏醒条件（32/32）。
> 本文件是人的结论；数字全表见 `pipeline-coverage.md`（脚本生成，勿手改）。

## 一句话

**九层全部落地**：证据、判读、状态、关系、派生五层在真语料上接（`works/holmgaard-bow.md`），L8 结构层建起 5 个 provisional 主题，Theme / Dimension / Domain 三层休眠但写明了苏醒条件——**休眠不是空目录，是判定条件未满足**。

覆盖台账：**32 项物证，具备 32 项，缺 0 项**（v1 为 6 项，v2 为 25 项，v3 为 26 项，v4 为 27 项，v5 为 30 项，v6 为 32 项）。

| 层 | v1 | 现状 | 说明 |
|---|---:|---:|---|
| L1 来源 | 1/2 | **2/2** | 补 `02-sources/registry.yml`（含独立性组） |
| L2 转写 | 1/2 | **2/2** | v5：`content_list` 没有，改对 PDF 文本层（见第五节） |
| L3 提炼 | 2/4 | **4/4** | 补 `ledger.yml`；v5 补 mention 表（28 项在池） |
| L4 证据 | 0/4 | **4/4** | 9 列表 12 行，doc_id 9/9 对齐 |
| L5 判读 | 0/3 | **3/3** | 行级 / 陈述级 / 组合级三件套 |
| L6 状态 | 0/2 | **2/2** | `status.py` 派生并回写 |
| L7 关系 | 0/5 | **5/5** | 谓词表 + 门禁 + 边集 + 图谱 |
| L8 结构 | 0/3 | **3/3** | 五主题按原文分节归属，成员可重算；Theme/Dimension/Domain 休眠并写明条件 |
| L9 呈现 | 0/3 | **3/3** | 索引 / 关系 / 图谱 / 图谱页 |
| G 门禁 | 2/4 | **4/4** | v5：语义审阅覆盖改为逐陈述算指纹 |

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

## 四、仍然缺的 2 项与处置

| 项 | 为什么还缺 | 处置 |
|---|---|---|
| L8.1 结构目录 | 已建，四层各有着落；休眠层带 `_dormant.yml` 与苏醒条件 | 完成（v6） |
| L8.3 Topic 落成 | 5 个主题、46 个 KU 归属、5 个 KU 进待定池；归属依据是**证据行号落在哪一节**，不是语义涌现 | 完成（v6，provisional） |

L8 的做法与这句话不冲突：成员不是凭印象分的，是**证据行号算出来的**——卡在哪一节引了原文，就归哪一节；原文有错接（L126）则走 override 并写理由。回归原先锁「L8 必须为空」，现在反过来锁「L8 必须非空壳」：四层目录在、成员可重算、休眠层有苏醒条件，三条缺一即红。

### 已补齐的三项（v5）

| 项 | 做了什么 | 门禁怎么判（不是判文件在不在） |
|---|---|---|
| L2.2 覆盖核对 | `content_list` 确实不存在（微信目录只有 md 与 pdf）。改用 **PDF 文本层**逐字对齐：覆盖率 93.31%，真漏段 2 处，与机械断裂检测的断裂 1/2 完全吻合 | 报告指纹须与当前 md/pdf 相符；每处真漏段须在 `transcription-gaps.yml` 有登记。出现未登记漏段即红 |
| L3.4 mention 表 | `scripts/mentions.py` 从判定表生成 28 项池（缺口 16 / 类型 7 / reject 5），每项带原文引文、判掉理由、复活条件；reject 的 5 位作者各自指向吸收他们的著作卡 | 由判定表重算并与磁盘逐项比对。判定表判了不建卡、表里没有 → 红（池子漏人） |
| G.2 语义审阅覆盖 | `scripts/semantic_review.py`：286 条陈述逐条查 reviewer/reviewed_at，并按 `sha256(ku|text|evidence_ids)` 重算指纹 | 任一条指纹不符（正文改过）或缺审阅字段即红。报告落 `04-runtime/semantic-review.md` |

三项都做了负例：删掉 mention 表一条、改一条陈述的文字、从登记表拿掉一处漏段，各自必须报错（见 `tests/run_tests.py`）。

顺带更正一处旧诊断：`known_source_errors` 第 8 条原写「L126 句子损坏、不予还原」。对 PDF 后发现是**两段被错接**，字没丢 —— 完整句在 PDF 第 9 页，md 把后半句挪到了 L130 段首。不改引文，改说法。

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
| P1 | 是否补 `content_list` 做转写覆盖核对 | **已决（2026-11-30）**：不补，改用 PDF 文本层对 md 逐字核对，见第四节 |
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
python scripts/coverage_audit.py                   # 覆盖率 93.31%；真漏段 2 处（已登记）
python scripts/mentions.py --check                 # 28 项在池，与判定表一致
python scripts/semantic_review.py --check          # 286 条陈述有结论且未过期
python scripts/pipeline_check.py                   # 32/32
python scripts/pipeline_check.py --strict          # 有缺项退 1
python tests/run_tests.py                         # 52 项（含 3 条新门禁负例）

# 前段链路（v1 已验，未变）
python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md --damage
python scripts/verdicts.py 03-knowledge/intake/ch01.verdicts.yml \
    --check-quotes 02-sources/ch01-prehistory/ch01-prehistory.md \
    --jsonl 03-knowledge/intake/ch01.cases.jsonl --summary
python scripts/check_card.py 03-knowledge/units/*/*.md --source-root .
python scripts/boundary_audit.py --check
```

闸门被验证过会拦（在副本上实做，原件未动）：改引文一字 → B 组报「引文不在 L79 内」；改陈述文本 → C 组报指纹过期；手改 `externally_verified` → D 组报「≠ 派生」；派生文件过期 → F 组报不一致。


---

## 2026-12-02：第2章入库，指标全量更新

| 项 | 第1章 | 加第2章后 |
|---|---:|---:|
| 判定对象 | 79 | 169（跨章同名去重） |
| admit | 51 | 109 |
| 卡片 | 51 | 110 |
| 证据行 | 253 | 359 |
| 陈述 | 286 | 510 |
| 关系边 | 7 | 8（7 supported / 1 pending） |
| 主题 | 5 | 13 |
| 覆盖 | 32/32 | 32/32 |
| 回归 | 59 项 | 全绿 |

### 三处结构性改动

1. **落档版本更正**：12-01 的 237 行删图注副本与本次 367 行原件不符，按 S1 铁律重落档；
   旧副本留 `.legacy-237.md`，四张先行卡行号全部重定位。
2. **谓词启用**：`authored_by`/`author_of`、`uses_procedure`/`procedure_used_by` 从第1章候选
   升为正式谓词（16 条 / 8 对）。第2章给出第二例。
3. **结构层多章化**：`structure.py` 原先只取第一份 md 的分节，第2章卡的行号会套到
   第1章节名上。改为按 `registry.yml` 的 source_id 分存分节表，主题 frontmatter
   加 `chapter` 字段消歧。

### 已知遗留

- 孤卡 95 张：第2章只建了 1 条关系，多数卡尚无正式关系。
  口径注（2026-12-02 图谱页重建后）：此数为「无语义关系」口径。图谱页另计归属边，
  按「无任何边」算孤卡仅 2 张（即待定池的 small-seal、writing-system）。两数不矛盾，用途不同。
- `uses_procedure` 已启用但本章没有合法端点（二里头等为 gap.archaeological_culture，
  不在 term 的 domain 内），实际边 0 条。
- 书目作者 5 人按第1章同立场判 reject，故 `authored_by` 只落地 1 条。

## 2026-12-03 第3章入库

| 项 | 值 |
|---|---|
| 对象 | 293（三章合计；第3章 129） |
| admit | 164（第3章 55） |
| 卡 | 165（第3章新增 55） |
| 证据 | 430 行（第3章新增 71） |
| 陈述 | 795 条（第3章新增 285） |
| 边 | 8（第3章未新增正式关系） |
| 主题 | 21（第3章新增 8：简介 / 希腊手工艺 / 希腊文字 / 罗马工艺 / 罗马标识 / 铁器时代 / 拜占庭 / 文献综述） |
| 覆盖 | 32/32 不变 |
| 回归 | 全绿 |

### 判定与建卡

- 第3章 129 项判定：admit 55 / pending 28 / reject 46；缺口 archaeological_culture 5 + artifact_type 17。
- 145 条引文逐字反查、129/129 判定自洽、165 张卡体检 0 错误、795 条陈述审阅 0 过期。
- 第3章 55 张卡中 52 张 `source_backed`；3 张工序卡（roman-mold-casting、roman-glass-cutting、screw-press）
  因陈述多为 interpretive_claim 仍 `unverified`，与前两章老卡同口径，不强行升格。
- 跨章去重生效：三排桨座战船、吹制玻璃技术、《古代世界的科技》、《艺术史》判 reject（第2章已有卡）。

### 结构性改动

1. **账本三章化**：`ledger.py` 的 `CASES` 从两份扩为三份，按 name 去重逻辑不变。
2. **生成器字段别名**：`build_ch03_cards.py` 加 `ALIAS` 映射，把 SPEC 的叙述性字段名
   （title_zh / name_zh / source_interpretation / design_analysis 等）映射到契约字段，
   保证 71 行证据的 field 全部落在本类型契约内；只改名不改值。
3. **主题再扩**：第3章 8 个主题沿用 `chapter: ch03-classical-byzantine` 分章前缀，
   归属仍按「证据行号落在哪一节」编目推断，非语义涌现。

### 已知遗留

- 关系仍为 8 条边、图谱孤卡 2 张（无任何边口径）；第3章 55 张卡多数只有主题归属边。
- 第3章文献综述给出 8 部完整书目 + 作者，但作者仍按 `apparatus` reject，未落地 `authored_by` 边。
- 8 个「器类」与 5 个「考古学文化」缺口仍待 S10 人工裁决，未转正。

## 2026-12-03 第4、6–12章入库（批量）

> 第 5 章原件当时未提供（误收两个相同的第 4 章文件），已于同日补齐，见下一节。
> 本批入库 8 章，合计 11 章。

| 项 | 值 |
|---|---|
| 对象 | 2493（11 章合计；本批 2200） |
| admit | 608（本批 444） |
| 卡 | 617（本批新增 452） |
| 证据 | 882 行（本批新增 452） |
| 陈述 | 1699 条（本批新增 904） |
| 边 | 8（本批未新增正式关系） |
| 主题 | 95（本批新增 74：ch04 七 / ch06 十 / ch07 十一 / ch08 四 / ch09 十一 / ch10 八 / ch11 十 / ch12 十三） |
| 待定池 | 38（正文节不足 2 卡 + 证据落 OCR 图版节） |
| 覆盖 | 32/32 不变 |
| 回归 | 全绿 |

### 判定与建卡

- 本批机械候选 2123 项；Agent 逐对象判读后 admit 452 项，其余按类别 reject。
- 逐章引文反查：ch04 131 / ch06 299 / ch07 218 / ch08 290 / ch09 194 / ch10 316 / ch11 331 / ch12 527，
  合计 2306 条全部逐字命中；判定自洽 8 章 0 错误。
- 617 张卡体检 0 错误，1699 条陈述审阅 0 过期，全链 0 机械错误。
- 跨章去重生效：森佩尔（ch09 先建，ch11 剔除）、亨利·科尔与南肯辛顿博物馆（ch09 先建，ch10 剔除）、
  史蒂芬孙与布鲁内尔（ch06 先建，ch08 剔除）等共 12 项按同名/同 slug 拦截。
- 本批使用紧凑流水线 `scripts/bulk_chapter.py`：SPEC 的 8 段 DSL 写语义决策，脚本只做引文反查、
  行号纠正、字段契约校验、ID/指纹生成。字段名、类型、slug 全部可机器复核。

### 结构性改动

1. **批量摄入脚本**：新增 `bulk_chapter.py` + `scripts/specs/chXX.py`（每章一份语义判读），
   `auto_topics.py`（按节铺 provisional 主题骨架），`accept_chapters.sh`（批量验收）。
2. **命令行长度修复**：`check_card.py` 加 `--all`，测试端改用它；否则 617 张卡的路径
   在 Windows 上会触发 `[WinError 206] 文件名或扩展名太长`。
3. **英文名占位**：空 `name_en` 统一写「原文未给英文名」，不编造也不留空（空值会被 B 闸门判缺字段）。
4. **结构层重复节名**：ch06 的「意大利」「法国」、ch12 的「平面艺术」在原书中各出现两次，
   重复节名会让一张卡被两个主题认领；已合并为单一主题。
5. **账本扩至 11 章**：`ledger.py` 改为 `CHAPTERS` 元组统一驱动 `CASES` 与 `meta.source`，
   不再手工维护两份列表。

### 已知遗留

- 第 5 章待补；补入后需重跑账本基线、结构层、图谱与回归。
- 本批 452 张卡均为单条逐字证据 + 2 条陈述（身份 + 来源陈述），未做深度字段补全；
  与前 3 章逐字段建卡的粒度不同，是「广覆盖优先」的取舍。
- 关系仍为 8 条边；本批人物、机构、作品之间的大量显式关系尚未落成边。
- 38 张卡的证据行落在 OCR 误识别的图版标题节或不足 2 卡的薄节，已入 `_pending.yml`，未硬塞进主题。

## 2026-12-03 第5章补齐（全 12 章齐备）

| 项 | 值 |
|---|---|
| 来源 | `C:/Users/luxy1/Desktop/MinerU_markdown_第5章亚洲、非洲和美洲_2128475130479882240.md`，322 行，SHA256 `c1bf4e7bada4e2f…37dfe47` |
| 候选 | 133 项；admit 77 / reject 82 |
| 引文 | 159 条全部逐字命中；判定自洽 0 错误 |
| 卡 | 新增 77 张，全库 694 张 |
| 证据 / 陈述 | 959 行 / 1853 条 |
| 主题 | 新增 10 个（ch05-01…10），全库 105 个 |
| 结构层 | 656 归属 + 38 待定 = 694 |
| 账本 | 2647 对象 / 685 admit / 0 待建 |
| 回归 | 全绿 |

### 语义判读要点

- 第五章覆盖中国系列生产与印刷、日本书写、印度王朝与文字、非洲王国与文字、美洲文明，
  77 张卡全部 `source_backed`，单条逐字证据 + 身份／来源两条陈述（广覆盖优先口径）。
- 跨章去重：中国、亚当·卢卡斯、中国传统工艺：历史、技艺与形式已在第 1–3 章建卡，本批判 reject。
- 书目栏作者与书名按 apparatus reject，延续前 11 章立场；关系层仍为 8 条边。
- 第5章 10 个主题沿用 `chapter: ch05-asia-africa-americas` 前缀，标签在图谱中显示圈号 ⑤。
