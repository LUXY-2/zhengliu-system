# 类型误判记录

只记「脚本判定 ≠ 人工判定」的案例。这是类型表改版的唯一依据，攒够 10 例再动配置（`archive`、`service` 例外，见 AGENTS 铁律 3）。

格式固定，不要合并列。

## 第1章实跑记录（2026-11-30，79 个对象）

| # | 日期 | 对象 | 脚本判定 | 人工判定 | 分歧原因 | 裁决 |
|---|---|---|---|---|---|---|
| 1 | 2026-11-30 | 能人 | 缺口 species | 缺口 species | 一致。但 v0.2 判定树无此闸门时，它会先命中 ① 被判 term（「能人」是可下定义的名词） | 加 g1 闸门（v0.3） |
| 2 | 2026-11-30 | 奥杜韦文化 | 缺口 archaeological_culture | 缺口 archaeological_culture | 一致。v0.2 下会先命中 ① 判 term，或经 ⑥ 判 place（以遗址命名） | 加 g2 闸门（v0.3） |
| 3 | 2026-11-30 | 手斧 | 缺口 artifact_type | 缺口 artifact_type | 一致。v0.2 下 `movable_artifact=true` 直接判 work | 加 g3 闸门（v0.3） |
| 4 | 2026-11-30 | 拉斯科洞窟壁画 | 命中（v0.3） | work | v0.2 下判「全树未命中」——因为 ⑧ 要求「可移动」，壁画不可移动 | ⑧ 判据改为 made_artifact（v0.3，D1） |
| 5 | 2026-11-30 | 丹麦国家博物馆 | institution | institution | 一致，但人工给 low：全卡只有一个断言，Q1 勉强通过、Q3 只靠名称区分 | 保留 institution；若后续无材料，应并入三时代系统卡 |
| 6 | 2026-11-30 | 文化 | term | pending | 特征上确为 term（有定义、有使用史），但 L16 的 culture 与 L38「奥杜韦文化」同名异义 | 判 pending，建卡前须先写 distinctions（D5） |
| 7 | 2026-11-30 | 岩石艺术 | term | pending | 作为类别概念是 term；作为具体洞窟画面是 work | 判 pending，须先定层级（D2） |
| 8 | 2026-11-30 | 克莱夫·庞廷 等 5 人 | person | reject | 类型判对，准入判错：书目作者属 apparatus，禁止建卡 | Q4 拦下。修了 classify.py 的一个 bug：禁止角色 + reject 曾被误报为错误 |

**结论：0 例「类型判错」。** 8 例全是「类型判对但准入层次不同」或「旧判据会判错、新判据修好了」。这与 v0.1/v0.2 用真实卡片测试的结果不同——那时没有原文，测的是已知类型的回放；这次测的是从零判定。

## 已记录的结构性问题（非个案）

| 编号 | 问题 | 状态 |
|---|---|---|
| S1 | 判定树 ①「一个词可下定义」会把一切可定义名词先判为术语，绕开后续分支 | 已修（v0.2）：改为「研究对象的身份就是该词所指的概念本身」 |
| S2 | ⑤b 缺「不行使公共权力」否定条件，政治实体被判为机构 | 已废（v0.2）：8 类无 polity，该条件只会制造未命中；语义变粗记入 adaptation-matrix 第六节 |
| S3 | 除 institution 外无受控子类表，子类校验形同虚设 | 维持现状（有意）：基准文档未列子类，不编造受控值 |
| S4 | 特征名拼错会被闭世界静默当成 false，导致错判且无提示 | 已修（v0.2）：`--check-config` 与 `--feature` 均校验特征名，测试用例"特征名拼错"锁定行为 |
| S5 | 8 类无 archive，未刊原件被迫落 work 或全树未命中 | 未修：候选 `archive` 待后续章节验证；出现第 1 例即重议 |
| S6 | `--expected-type` 未指定时被当成 `None` 参与比对，导致单例模式恒报「与期望不符」 | 已修（v0.2）：仅在显式传入时才写入用例 |
| S7 | 判定树对「物种／考古学文化／器类」无出口，这三类会被硬塞进 term 或 work | 已修（v0.3）：加 g1/g2/g3 三道 gap 闸门，命中即返回缺口，不落类型。缺口登记见 `gap-register.yml` |
| S8 | ⑧ 要求 work「可移动」，不可移动作品（壁画、摩崖石刻）被判未命中 | 已修（v0.3）：判据改为 made_artifact，可移动性降为 `movability` 字段。字段尚未进 field-schema，见 gap-register D1.remaining |
| S9 | 特征未填时被闭世界当作 false 继续走树，可能在信息不足时给出定论 | **未修**：脚本只报 `undecided_features`，不阻断。第1章实跑中未造成错判（每条都填了 13 个特征），但这是隐患。建议阈值：未填项 > 3 时拒绝给结论 |
| S10 | `bibliographic_identity` 无最低要件定义，只有题名 + 作者也算通过 | **未修**：《人类进化过程》一卡即靠此弱通过。若收紧为「作者 + 出版者 + 年份三项齐全」，该卡会掉出 publication |
| S11 | 「文化」「岩石艺术」这类跨度大的术语，特征层判 term 与实体层判对象都成立 | **未修**：目前靠 pending 兜住。根治需要「一个名称多张卡」机制（同名异指），现有 schema 无此结构 |
| S12 | **准入层缺「证据强度」判据**。`role=context` + 单条证据的对象照样拿 admit，是否建卡全靠人工感觉 | **未修**：第1章 18 个 place + 1 个 institution 属此类（弱证据率 100%），实际只建 2 张卡。Q5 草案见 `boundary-findings.md` F6，未生效 |
| S13 | **判定是单条前缀链**，任意两类型互斥，无法表达「既是 A 又是 B」 | **不修（有意）**：改用 relations 表达交叉。代价是无法检索「同时属于两类的对象」。见 `boundary-findings.md` F1 |
| S14 | **未命中出口形同虚设**：只占判据空间 0.11%，现实 0 例。分类接近全函数 | **不修（结构决定）**：装不下只能靠 g1/g2/g3 显式拦截。风险是闸门漏掉的对象被静默归入链尾，见 F2 |
| S15 | **编目补全混进类型专有字段**。place 的 `modern_name` 写「奥杜韦峡谷（Olduvai Gorge）」，英文名原文未给；term 的 `term_original: composite tool` 同理。派生按「取最低」把整卡拖到 `unverified` | **未修（待裁决）**：现象本身是对的——它在替我们数清有多少字段不是原文给的。可选修法：字段分「原文断言 / 编目补全」两类，后者不参与派生。不修则 place、term 类卡基本到不了 `source_backed` |
| S16 | **字段名与契约不符且不报错**。`olduvai-gorge` 用 `national_context`（契约外）、`periods_active`（契约是 `period_active`），两格都不参与派生，卡上看不出问题 | **未修**：`check_card` 只校验必填，不校验「契约外专有字段」。建议加一条：卡上出现非契约字段即 warning，并在 status 输出里点名（现已在 `outside_contract` 里点名 movability，可扩展到全部） |
| S17 | **`context_only` 是 stance，不是 `claim_scope`**。两者同在 evidence-schema 里，名字近，第一次写地点卡时把 `context_only` 填进了 claim_scope 列 | **已由闸门拦住**：`check_pipeline` 报「claim_scope=context_only 非法」，改判 `source_claim` 后通过。不需要改契约，需要记住这条区别 |


## 边界审查的记录方式（第四步起的固定做法）

边界问题不写进上面的个案表，写进 `04-runtime/boundary-findings.md`（F1–F8）。区别：
个案表记「这一次判错了」，findings 记「这套类型在结构上有什么必然」。前者改判据，后者改流程或什么都不改。

唯一会进本表的是「指标被证伪」：M1 与 M7 已确认只是位置的函数（1/深度，偏差 ≤1.8pp），
不能再当作类型质量评分。这条记在这里，因为下次有人想用它们排序类型时，必须看到。

## 记一条新案例的写法

```
| 7 | 2026-12-02 | 解放牌汽车 CA10 | work | work | 无误判，但 creator 无法表达「一汽设计科集体创作」 | 保留 work；creator 内写职责分工，不新立字段 |
```

## C2：换型压测时三个类型各暴露的一件真事（2026-11-30）

同一套 L4→L9 在 `work` 上跑通后，换 `place` / `term` / `person` 各一张再跑一遍。
三张卡的证据规模差不多（4–10 行），结论却分叉：`person` 到 `source_backed`，另两张停在 `unverified`。
分叉不在证据质量，在**字段里混了什么**。

### place：地点卡最容易把「编目补全」当事实

`olduvai-gorge` 7 个有值字段里有 6 个是原文那句直接给的（是峡谷、在坦桑尼亚、文化以它命名、利基在此发现工具、
图1.01 不在此地）。唯一撑不住的是 `modern_name` 里的英文名——全章只有 `Oldowan`，没有 `Olduvai`。
一条 `unverifiable` 就把整卡按「取最低」压到 `unverified`。

这也回答了「place 的 claim_scope 该用 context_only 还是 basic_fact」：**两个都不是选项**。
`context_only` 是 stance（这条引文只是上下文），`claim_scope` 五级里没有它。
真正要问的是「原文断言了什么」——「在坦桑尼亚」是 `basic_fact`，「称其为峡谷」是 `entity_identity_only`，
「文化得名于此」是 `source_claim`。**scope 跟着句子性质走，不跟着类型走。**

### term：定义句不能一律判 entity_identity_only

`composite-tool` 的定义句原文是「矛和箭头**被认为是**复合式工具」。
若判 `entity_identity_only`，等于把「来源这样归类」抬成「术语的身份事实」——越级。
故判 `source_claim`，并在卡片 `source_interpretation` 里留住「被认为是」「一些学者认为」两处限定语。

术语类字段多（21 个），有值字段也多，所以「有值无据」的概率天然高于 work。
本例 11 个有值字段里 9 个有据，2 个没有：`term_original`（编目补全）、
`reading_method`（卡上填的是内部交叉引用「见下文」，不是方法说明，属填错位）。

### person：一句话人物反而最好过，但这不能推广

`louis-leakey` 的 4 个有值字段（原名、职业、主要作为、活动范围）全在 L38 同一句里，
所以整卡干净地到 `source_backed`。原因是本章把他写成**行动者**（谁在哪发现了什么），
不是研究对象；行动者卡天然只有一两个断言。

一旦人物卡开始装生卒、师承、著作，就会立刻遇到 place 同样的问题：原文没给，只能编目补全。
所以 `person` 不是「容易的类型」，是「本章还没写到难的部分」。

另：卡上「这是谁的说法」由 `claim_scope=source_claim` 与 `confidence_note` 共同承接，
不是靠卡级 `confidence` 字段（那个是整卡估值，管不了单条主张的归属）。
