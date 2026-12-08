# 图版页 19 条：修 OCR 清单与执行记录

> 清单生成于 2026-12-03，执行于 2026-12-04。数据源：`03-knowledge/structure/topics/_pending.yml`、
> `03-knowledge/units/*/*.md`、`02-sources/*/`、`03-knowledge/relations.json`。
>
> **执行口径（用户 2026-12-04 定）**：只降牵连这 19 张卡的伪标题，不新建主题。
> 状态：已登记 `01-domain/plate-headings.yml` 63 条 → 结构层已重算 → 待定池已重建 → 图谱已重建。

---

## 0. 一句话结论

**19 张卡本身没有错，错的是分节。** MinerU 把图版页上的外文标题、字体样本名、广告与报纸抬头
识别成了 markdown 标题（`#`），把紧随其后的正文切进了一个"伪节"；伪节凑不到 2 张卡，
按 `membership.exclusion.threshold` 判为 `thin_section` 入池。

所以要修的不是 19 张卡，是伪标题行。全库 68 个非中文标题里，**63 个**牵连这 19 张卡，
本轮只降这 63 个；其余 5 个下面没有卡，登记为 `exempt` 留待日后。

**执行结果**（数字均为重算后的实跑值）：

| 项 | 执行前 | 执行后 |
|---|---:|---:|
| 待定池 | 38 | **29**（15 薄节 + 14 待立主题） |
| 主题数 | 105 | **105**（按口径不新建） |
| 已归属 KU | 656 | **665** |
| 伪标题登记 | 0 | **63**（另有 5 条例外） |

19 张图版卡的落点：**9 张并入 5 个既有主题**（出池）、**10 张落进 4 个「已够 2 卡但无主题」的节**；
另有 4 张原「正文薄节」因并节也进了这 4 个节，故 `topic_missing` 池共 14 张。

---

## 1. 逐条清单

| # | 卡（id） | 章 | 证据行 | 原文摘录 | 现在被切的伪节 | 应归真节（行） | 执行后 |
|---:|---|---|---|---|---|---|---|
| 1 | 精巧机械装置知识（`book-of-mechanical-devices`） | ch04 | L213 | 「图 4.08：艾尔·加扎利，水钟，《精巧机械装置知识》，1206 年。」 | L207 阿拉伯文图版页 | 伊斯兰的工程建造（L195–L206） | 并入 `ch04-islamic-engineering`，2→3 卡 |
| 2 | 阿拉伯语字母表（`alphabetum-arabicum`） | ch06 | L767 | 「份阿拉伯字模的使用说明《阿拉伯语字母表》（Alphabetum Arabicum，图6.19）」 | L754 `ALPHABETVM ARABICUM` | 书法、图书装饰与印刷（L710–L753） | 并入 `ch06-12`，4→5 卡 |
| 3 | 汉斯·霍尔拜因（`hans-holbein`） | ch06 | L316 | 「丢勒……和汉斯·霍尔拜因……等德国艺术家也都承接绘画和图书插图木刻雕版的委托任务」 | L269 `Folium XII`（其前还有 L217 `Secunda eras mundi`） | 德国（L171–L216） | 并入 `ch06-07`，7→8 卡 |
| 4 | 新历史与好政府（`nueva-coronica-buen-gobierno`） | ch07 | L162 | 「Guamán Poma de Ayala……他的著作《新历史与好政府》持有不同观点」 | L103 `11070` | 土著人的手稿和手抄本（L82–L102） | 进 `topic_missing`，1→2 卡 |
| 5 | 特林吉特（`tlingit`） | ch07 | L206 | 「在西北方，像特林吉特（Tlingit）这样的部落擅长织工和木雕技术」 | L186 `Lintrium conficiendorum ratio.` | 第一代美国人（L180–L185） | 进 `topic_missing`，1→2 卡 |
| 6 | 本杰明·富兰克林（`benjamin-franklin`） | ch07 | L371 | 「……还是一位印刷商，他在1729年的费城成立了一家印刷厂」 | L289 `IN CONGRESS, JULY 4, 1776…` | 美国殖民地的书籍与报纸（L248–L288） | 并入 `ch07-05`，4→7 卡 |
| 7 | 加入或灭亡（`join-or-die`） | ch07 | L371 | 「他还以政治漫画《加入或灭亡》（Join or Die）而闻名」 | 同上 | 同上 | 并入 `ch07-05` |
| 8 | 宾夕法尼亚公报（`pennsylvania-gazette`） | ch07 | L371 | 「收购了一家费城报纸，将其改名为《宾夕法尼亚公报》（Pennsylvania Gazette）」 | 同上 | 同上 | 并入 `ch07-05` |
| 9 | 白线（`white-line`） | ch08 | L395 | 「创造了以微型插图为代表的「白线」（white-line）技艺」 | L391 `262. First Broadside Specimen…` | 排版、印刷与广告（L139 起，降级后延至 L527） | 进 `topic_missing`，1→8 卡 |
| 10 | 四足动物通史（`general-history-of-quadrupeds`） | ch08 | L415 | 「版权信息：Beinecke……本人是一名观鸟爱好者和自然主义者……《四足动物通史》」 | 同上 | 同上 | 进 `topic_missing`（另见 §6 粘连） |
| 11 | 英国鸟类史（`history-of-british-birds`） | ch08 | L415 | 同上（同句后半「两卷《英国鸟类史》（History of British Birds）」） | 同上 | 同上 | 进 `topic_missing`（另见 §6 粘连） |
| 12 | 浪子回头（`a-rakes-progress`） | ch08 | L442 | 「他的代表作是系列组画和讽刺版画《浪子回头》（A Rake's Progress）」 | 同上 | 同上 | 进 `topic_missing` |
| 13 | 圆润粗黑体（`fat-face`） | ch08 | L446 | 「从大号的罗马字母到圆润粗黑体（Fat Face）的转变需要打破原有的字母设计形态」 | 同上 | 同上 | 进 `topic_missing` |
| 14 | 畸形字体（`grotesques`） | ch08 | L520 | 「印刷字体的第三种创新是19世纪早期的无衬线字体，即仅由无衬线的字母构成」 | L508 `ALL THE SPLENDID SCENERY,` | 同上 | 进 `topic_missing` |
| 15 | 托斯卡纳体（`tuscan`） | ch08 | L522 | 「其中最华丽的当属衬线于中央处断裂的托斯卡纳体（Tuscan）」 | 同上 | 同上 | 进 `topic_missing` |
| 16 | 弗雷德里克·沃克（`frederick-walker`） | ch09 | L267 | 「克·沃克（Frederick Walker, 1840—1875年）是一个例外，他认为海报可能发展成为一种新的艺术形式」 | L236 `DESTRICTION OF THE CITY OF HAMBURCH BY FIRE.` | 大众传媒的成长（L181–L200） | 并入 `ch09-11`，4→7 卡 |
| 17 | 皇家学院（`royal-academy`） | ch09 | L267 | 「这是第一份由皇家学院（Royal Academy）艺术家创作的海报」 | 同上 | 同上 | 并入 `ch09-11` |
| 18 | 泡泡（`bubbles-painting`） | ch09 | L269 | 「从约翰·埃弗雷特·米莱斯爵士那里购买了一幅内容感性的绘画《泡泡》（Bubbles）」 | 同上 | 同上 | 并入 `ch09-11` |
| 19 | 皮特·伯恩斯（`peter-behrens`） | ch12 | L386 | 「伯恩斯－施密特体（Behrens-Schrift），由建筑师皮特·伯恩斯（图12.18）设计」 | L358 `Ausstellung in Dülfeldorf…`（其前还有 L348） | 出版物设计和印刷（L330–L347） | 进 `topic_missing`，1→2 卡 |

**注意第 1 条**：证据行 L213 是图 4.08 的**图注**，不是正文。正文在 L217
「……《精巧机械装置知识》（Book of Knowledge of Ingenious Mechanical Devices）于1206年出版，
作者艾尔·加扎利……」。这条除了并节，还要把证据改指 L217，并同步改
`03-knowledge/evidence/publications/book-of-mechanical-devices.md` 的 `source_span` 与 `original_quote`。
顺带：它与 `book-of-ingenious-devices`（精巧装置之书）**不是同一本书**——前者是艾尔·加扎利
（1206），后者是巴努·穆萨兄弟（9 世纪），不合并。

---

## 2. 伪标题：68 个，按块

判据：标题行**不含任何汉字**。12 章中文正文的小节标题全是中文，68 个非中文标题无一例外
是图版页/样本页/广告页上的版面文字。

| 章 | 伪标题块（行） | 个数 | 性质 | 牵连卡 |
|---|---|---:|---|---:|
| ch04 | L207–L224 | 1 | 阿拉伯文图版页说明 | 1 |
| ch06 | L217–L268、L269–L334、L546–L583、L754–L770 | 4 | 拉丁文/德文书名页（`Secunda eras mundi`、`Folium XII`、`OPPIANI DE VENATIONE`、`ALPHABETVM ARABICUM`） | 2 |
| ch07 | L103–L163、L186–L209、L289–L387 | 3 | OCR 页码 `11070`、拉丁文残句、《独立宣言》英文抬头 | 5 |
| ch08 | L153–L527 | **52** | 卡斯隆字体样本表整页（`A SPECIMEN`、`DOUBLE PICA ROMAN.`、`Device Creek.` 等）+ 广告页 | 7 |
| ch09 | L201–L213、L214–L235、L236–L281 | 3 | 报纸抬头、广告页（`OUR ADDRESS.`、`DESTRICTION OF THE CITY OF HAMBURCH BY FIRE.`） | 3 |
| ch10 | L330–L360、L361–L366 | 2 | 图版故事页（`THE STORY OF THE GLITTER ING PLAIN…`、`IN THE BEGINNING`） | 0 |
| ch11 | L341–L361 | 1 | 厂商广告页（`L. M. ERICSSON & CO.…`） | 0 |
| ch12 | L348–L357、L358–L412 | 2 | 德文书名页（`Die Meiterlinger…`、`Ausstellung in Dülfeldorf…`） | 1 |

合计 **68** 个。其中牵连 19 张卡的是 ch04 1 + ch06 3 + ch07 3 + **ch08 51** + ch09 3 + ch12 2 = **63** 个
（先前报 64 是把 ch08 的 52 个整页都算进去了，实际 `Ho for Kansas!` L779 下面没有卡）。
其余 5 个——ch06 `OPPIANI DE VENATIONE` L546、ch08 `Ho for Kansas!` L779、ch10 两条、ch11 一条——
下面没有卡片，降与不降都不改归属，登记为 `exempt`，留待与图版页一并整理。

**为什么必须整块降级**：只删被卡直接踩到的那一个，卡会落进紧邻的下一个伪标题。
实测：只剔 10 个伪标题时，`fat-face` 落到 `Device Creek.`、`bubbles-painting` 落到 `OUR ADDRESS.`、
`peter-behrens` 落到 `Die Meiterlinger…`——等于没修。

---

## 3. 待立主题：4 个节，本轮未建（14 张卡在 `topic_missing` 池）

| 主题（暂名） | 章 | 成员 | 其中原在池 |
|---|---|---|---:|
| 土著人的手稿和手抄本 | ch07 | `historia-general-nueva-espana`、`nueva-coronica-buen-gobierno` | 2 |
| 第一代美国人 | ch07 | `algonquin`、`tlingit` | 2 |
| 排版、印刷与广告 | ch08 | `thomas-bewick`、`white-line`、`general-history-of-quadrupeds`、`history-of-british-birds`、`a-rakes-progress`、`fat-face`、`grotesques`、`tuscan` | 8 |
| 出版物设计和印刷 | ch12 | `otto-eckmann`、`peter-behrens` | 2 |

这四个节在降级前各自只有 0–1 张卡（伪节把正文切走了），所以从未立主题。
降级后成员过 ≥2 门槛，按契约应当立；但研究问题需人写，脚本不代写——
本轮只修读取口径，这 14 张卡因此进 `topic_missing` 池，不下沉、不硬塞。
池子的 `why` 写明与 `thin_section` 的区别：一个是缺成员，一个是缺判断。

**暂缓（用户 2026-12-04 定）**：这 14 张卡先不立主题，也不预先起草研究问题。
卡够了不等于该立——本轮要修的是「挂错节」，立主题会把两件事混在一起，
出偏差时分不清是分节错了还是问题写歪了。解除条件是这 19 条全部收尾
（`demoted` 已落地，剩 `exempt` 5 条归档、§6 那几处跨页断行登记）后逐节再谈。
`_pending.yml` 的 `topic_missing.hold` 已记下同一条，动主题前先看它。

---

## 4. 连带效果

| 项 | 现在 | 修后 |
|---|---:|---:|
| 待定池 | 38 | **29**（15 薄节 + 14 待立主题） |
| 主题数 | 105 | **105**（不新建） |
| 已归属 KU | 656 | **665** |
| 既有主题成员变化 | — | **5 个主题共 +9 卡** |

出池 9 条，全是并入既有主题的图版卡：`book-of-mechanical-devices`（ch04-islamic-engineering 2→3）、
`hans-holbein`（ch06-07 7→8）、`alphabetum-arabicum`（ch06-12 4→5）、
`benjamin-franklin`／`join-or-die`／`pennsylvania-gazette`（ch07-05 4→7）、
`bubbles-painting`／`frederick-walker`／`royal-academy`（ch09-11 4→7）。
原「正文薄节」的 4 张（`thomas-bewick`、`historia-general-nueva-espana`、`algonquin`、`otto-eckmann`）
并未出池——它们进了 `topic_missing`，等主题立起来才真正出池。

仍留池 15 条，都是**真正的单卡节**（该节只有 1 张卡，且降级后仍是 1 张）：
`small-seal`、`writing-system`、`philiki-etaireia`、`artemis-yagou`、`arthur-lasenby-liberty`、
`iznik`、`jan-toorop`、`cracow`、`grammar-of-ornament`、`jugendstil`、`ver-sacrum`、
`alois-senefelder`、`giambattista-bodoni`、`sevres`、`illustrazione-italiana`。

**一处更正**：清单初稿说「105 个既有主题成员零变化」，那是模拟时只看了主题的分节名、没看成员集合。
实跑后确认 **5 个主题各多了成员**（即上表 9 张卡）。这不影响安全性——中文真节的分界没有被改动，
多出来的卡本来就该在那些节里；但「零变化」的说法是错的，已按实跑更正。

> 仍留池这 15 条里有一处既有隐患，不随本批处理：`grammar-of-ornament`（「装饰法则」，
> `publication`，L111）与库内 `ornament-grammar`（「装饰规则」，`term`，L19）是同一本
> 《The Grammar of Ornament》被建成两张卡，且后者类型误判为 `term`。建议单独立项合并，
> 与图版页修 OCR 不是同一件事。

---

## 5. 修法（三步，不改原文；已全部落地）

`02-sources/_catalog.md` 定死了「来源只追加，不改写」，所以不动 md。

1. **登记**：已建 `01-domain/plate-headings.yml`，63 条 `demoted` + 5 条 `exempt`，
   每条带 `source` / `line` / `raw` / `falls_back`（回落的中文节）/ `cards` / `why`。这是唯一真源，可审计、可回退。
2. **降级**：`scripts/structure.py` 的 `sections()` 与 `scripts/intake.py` 的 `build()` 共读该表；
   命中行不切节。`intake` 另把这些行单独标记为 `plate` 段，抽取候选时跳过，
   免得字体样本字串被当成书名或专名（实测 ch08 从 80 节回到 28 节）。
3. **防回归**：`structure.py --check` 加两条——① 原文出现**既未登记也未列例外**的无汉字标题即失败，
   第 13 章进来会自己拦下；② `_pending.yml` 记的分节必须等于重算归属，
   防止池子再变成过期快照（旧口径的「图版页」分节正是这么留下来的）。

然后再：重算结构 → 重建图谱 → 跑全量回归。（4 个主题文件本轮**不补**，见 §3 暂缓条。）

---

## 6. 附带发现（不属于本次修 OCR，先记下）

| 位置 | 问题 | 建议 |
|---|---|---|
| ch08 L415 | 「版权信息：Beinecke…」与正文「本人是一名观鸟爱好者和自然主义者……」**粘在同一行**，且正文缺主语（指比威克） | 证据表里注明该行前半是图版版权；不改原文 |
| ch04 L213 | 证据指到图注而非正文 | 见 §1 第 1 条，改指 L217 |
| ch06 L767 | 段首缺字：「**份**阿拉伯字模的使用说明」应为「这……份」 | 归入 `transcription-gaps.yml` 的 moved/missing 口径，不在本单处理 |
| ch09 L267 | 段首缺字：「**克**·沃克」应为「弗雷德里克·沃克」，上一行 L264 是图 9.09 图注 | 同上 |
| ch07 L206 | 段首缺主语：「和装备等都是她们装饰的对象」 | 同上 |

这四处都是**跨页断裂**（正文被图版页拦腰截断后重新接上），与伪标题同源，但处置不同：
伪标题改判据，断行只能登记缺口。

---

## 7. 已定与遗留

1. **只降 63 条**（牵连这 19 张卡的），已执行。剩下 5 条列 `exempt`；
   其中 ch10 两条、ch11 一条、ch06／ch08 各一条，下面都没有卡。
2. **4 个新主题暂缓**，14 张卡挂在 `topic_missing` 池里不动。顺序定死：先把这 19 条
   收尾（`exempt` 5 条归档、§6 断行缺口登记），再谈写研究问题。立主题时改的是
   `topics/*.md`（写问题），成员表由 `structure.py` 重算，别手抄名单。
3. **ch08 的字体样本标题不另存图版索引**，全部留在 `plate-headings.yml` 的 `demoted` 里，
   带原行与回落节，够查证；另开一份只会多一处需要同步的真源。
