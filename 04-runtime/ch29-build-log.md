# 第29章 拉丁美洲：古巴、墨西哥和巴西 (1900—1939) 建章记录

- 建章日期：2026-12-08
- 原文：`02-sources/ch29-latin-america-north/ch29-latin-america-north.md`，1396 行（正文 L4—L645，L646 起参考文献）
- SPEC：`scripts/specs/ch29.py`（519 条，`check_spec` 一次归零）
- 补源 SPEC：`scripts/specs/ch29_sources.py`（29 张已有卡）
- 判定表：`03-knowledge/intake/ch29.verdicts.yml`，881 项（admit 519 / reject 362）

## 0. 章名与用户口径不符

用户给的是「拉丁美洲与北美」。原文实际章题是 **`第 29 章 拉丁美洲：古巴、墨西哥和巴西`**（副题 `(1900—1939)`），正文只讲古巴、墨西哥、巴西三国，没有北美。按原文建卡，章题取原文；本章 slug 沿用入库时的 `ch29-latin-america-north`（目录名不改，改目录会牵动 registry、证据表 doc_id 与全部 519 张卡的 sources）。检索时若按「北美」找，会落到 ch28 美国那一章。

## 1. 规模

| 项 | 数 |
|---|---:|
| 原文行数 | 1396（正文 642 行） |
| 机械候选 | 615（paren_gloss 441、title_quote 137、figure_ref 17、figure_caption 17、date_ago 3） |
| 原文损伤 | 74 处，全部是 `R1_tail_no_terminator`（段尾无终止符，多为图版页切断句子） |
| SPEC 条目 | 519 |
| 新建卡 | **519** |
| 类型分布 | person 205、institution 157、publication 74、work 49、term 20、event 10、place 4 |
| 主题 | 25 个，成员合计 519（无孤卡） |
| 全库 | 5507 张卡、382 主题、5453 归属、54 待定 |

二十五个主题：简介 14、古巴 18、装饰艺术 22、广告和杂志 43、电影海报 26、旅游平面设计 7、墨西哥 23、制造装饰艺术与设计 12、汽车与飞机 8、杂志期刊和报纸 52、广告 30、日历艺术 13、书籍出版 35、为政府进行的平面设计 21、左派政治图形 15、巴西 2、装饰艺术与家具 30、工业产品 8、制造业和新国家体系 8、20 世纪 30 年代的各类展览 9、现代艺术周的影响 16、印刷商和排版商 9、书籍出版和设计 38、杂志 28、广告包装与宣传 31。

研究问题全部重写，不用「本节 N 张卡各自回答了什么」的编目句式。

## 2. 结构特点

### 2.1 三个空的 `## 平面设计`（L82／L226／L526）

古巴、墨西哥、巴西三部分各有一个 `## 平面设计` 大节，正文行数为零：其后紧跟空行与下一个 `##`，中间没有段落。分节结果是三个 1—2 行的空节（L82–L83、L226–L227、L526–L527），成员为 0。

处理：不补标题、不立主题、不补卡（lost_headings 契约）。三处内容分别由同部分的「广告和杂志」「杂志、期刊和报纸」「现代艺术周的影响」等节承接。代价是「平面设计」在本章只是三个空壳，读者从分节表看不出三国的平面设计被组织在哪一节——这一点写进 basis 也无法补偿，属已知表达损失。

### 2.2 两个同名的 `## 电影海报`（L146／L320）

古巴部分 L146 与墨西哥部分 L320 都叫 `## 电影海报`。按「同名节只立一个主题」（`auto_topics.py` 用 `covered` 判重、`structure.py` 用 `chapter::section` 作键），两段合并为 `ch29-05`，26 张卡。

basis 必须双标区间 `L146–L157` 与 `L320–L336`，否则读者以为主题只覆盖一处。合并在语义上是成立的：两段结构相同（制片厂出片、石印工坊出图、画师署名），前段是里瓦达拉、科洛姆斯工作室、瑞戈拉，后段是瓦加斯·奥坎波、布里奥内斯、瓜斯普。这是本章唯一一处「同名节跨 170 行合并」。

### 2.3 两处伪标题：从 exempt 搬到 demoted

| 行 | 原文 | 实际是什么 | 降级后归属 | 受影响卡 |
|---:|---|---|---|---:|
| 234 | `## EL MUNDO \| LUSTRADO` | 图版页《世界画报》封面抬头（L236—L242 为 OCR 噪声） | 杂志、期刊和报纸 | 51 |
| 353 | `# CRISOL REVISTADECRITICA` | 图版页《熔炉：批评评论》封面标题，被识别成**一级**标题 | 书籍出版 | 2 |

两处在 2026-12-07 批量登记时都写在 `exempt`，note 是「其下暂无卡片」。本章建卡后两段下面都有了卡，按 ch25／ch27／ch28 的铁律必须搬进 `demoted`——`plate_skips()` 只读 `demoted`，留在 `exempt` 照样切节，会切出名叫 `EL MUNDO | LUSTRADO` 与 `CRISOL REVISTADECRITICA` 的假小节。

处理结果：`demoted` 109 → 111，`exempt` 18 → 16，`restored` 1 不变。搬迁在 `bulk_chapter.py` 之前完成（先搬再建卡再跑 structure），没有返工。

**L234 的坑比预想的深**：L232 的句子「这份刊物使用最新的进口印刷设备印制，包」被图版页从中间切断，图版页之后 L251 才接「括轮转印刷机…」。所以那 51 张卡的证据行全部落在 **L251—L291**，而不是 L234—L250。降级后 `杂志、期刊和报纸` 一节从 L228 延伸到 L291（L228 标题 + 正文 L230—L291），51 张卡正好归位，不需要登记 `restored` 虚拟边界。这一点值得记下：**伪标题下卡的行号可能整段跳过图版页，`falls_back` 只是「不切节」，能不能归位取决于真节的终点是不是够远**。

### 2.4 与 ch13／ch15／ch17／ch22／ch27／ch28 的重叠面

三路查重（中文名／slug／name_en）撞车 48 条，覆盖广告、杂志、字体、书籍、展览五个方向：

- **29 条改补源**：本章对该对象有独立事实增量，不新建卡，见 §3。
- **16 条只作背景提及**：一句带过，既不建卡也不补源，见 `_ch29_missing_sources.md` §2。
- **3 条同名异实体**：中文译名不同，只有 `name_en` 那一路抓得出来，见下。

**三组同名异实体（只查中文名会漏）**：

| 已有卡 slug | 已有卡是什么 | 本章要的是什么 | 处理 |
|---|---|---|---|
| `excelsior` | ch28 的 work「精益体」（Excelsior 字体） | 墨西哥《怡东报》 | 剔除补源，另建 `excelsior-newspaper`（publication） |
| `kosmos` | ch24 的 institution「宇宙冶金公司」 | 巴西《科斯摩斯》杂志 | 剔除补源，另建 `kosmos-magazine`（publication） |
| `exposicao-do-estado-novo` | ch27 的 event「庆祝国家革命展」（葡萄牙） | 巴西「新国家展览」 | 剔除补源，另建 `exposicao-do-estado-novo-brazil`（event） |

三组的共同点：中文名完全不同源，slug 却撞了；`kosmos` 那一条是靠 `add_chapter_source.py` 报「field=title_original 不在 institution 的字段里」才暴露的——字段契约在这里起了查重器起不到的作用。

另有三条是同一实体的译名分歧，改补源不改名：

- `century-of-progress-exposition`（世纪进程展）与本章「世纪进展展览」是同一展，中文名不同，补源。
- `revista-ilustrada`（第15章「图画评论」）与本章《画报评论》，补源。
- `j-c-leyendecker`：原文 L304 作「詹姆斯·德克（James Leyendecker）」，实为 J. C. Leyendecker，补源到已有卡，不按原文误名建卡。

**本章内部的同名**：L230 墨西哥《画报周刊》（Seminario Ilustrado）与 L583 圣保罗《画报周刊》（Semana Illustrada）中文名完全相同、是两份刊物。前者已建 `seminario-ilustrado`，后者只在 L583 一句带过（与《画报评论》并列），未建卡，记入 `_ch29_missing_sources.md` §2，避免以后误当重复。

### 2.5 一处跨章重名被 `bulk_chapter.py` 拦下

`casa-del-pueblo` 原拟中文名「人民之家」，与已有卡 `folkhemmet`（瑞典「人民之家」）重名，建卡被拦。改为「人民之家学校」（瓦斯康塞洛斯的乡村学校），slug 不变。

## 3. 补源

`add_chapter_source.py` 给 29 张已有卡补本章来源：

`century-of-progress-exposition`、`exposicao-do-mundo-portugues`、`organic-design-in-home-furnishings`、`black-mountain-college`、`museum-of-modern-art`、`national-cash-register`、`philips`、`angelo-agostini`、`antonio-de-oliveira-salazar`、`charles-gesmar`、`emiliano-zapata`、`erte`、`fernando-correia-dias`、`j-c-leyendecker`、`james-montgomery-flagg`、`josep-renau`、`julio-ruelas`、`leon-trotsky`、`lucio-costa`、`oscar-wilde`、`porfirio-diaz`、`walter-tiemann`、`revista-ilustrada`、`revista-moderna`、`ussr-in-construction`、`art-deco`、`estado-novo`、`arrow-collar-man`、`ballad-of-reading-gaol`。

要点：
- **`porfirio-diaz`、`emiliano-zapata`、`julio-ruelas`、`revista-moderna` 四张的老卡都在 ch15「世界其他地区」**，本章才是墨西哥部分的正面叙述，补源后这四张的证据表第一次有了成段原文。
- **`art-deco` 与 `estado-novo` 是两个「风格／政体」类 term**，本章给的是它们在拉美的落地形态（哈瓦那的立面装饰艺术、瓦加斯的新国家体制），补源后不再只是欧洲概念。
- **`oscar-wilde` 与 `ballad-of-reading-gaol` 是《现代评论》一节的类比对象**（原文说该刊堪比《黄皮书》、鲁拉斯可比比亚兹莱），只作参照，不构成新事实增量——但既然已有卡且原文点名，按「点名即补源」补上，claim 写清是类比关系。
- **`arrow-collar-man` 与 `j-c-leyendecker` 同段同源**（L304），两条引文落同一行，是同一句里的两个对象（品牌形象与画师），不是重复登记。
- 补源写出的 frontmatter 首行空行问题本轮**复现 29 张全部**，已按字节清理（`---\r\n\r\n` → `---\r\n`）。ch27 记录说「应已在写入路径上修掉」、ch28 复现 27 张，本轮 29 张再次复现，缺陷仍在 `add_chapter_source.py`。

## 4. 引文与行号

`check_spec.py ch29` 首轮 **7 条 MISS**，成因两类：

| 类型 | 条数 | 例 | 处理 |
|---|---:|---|---|
| 行号估算偏差 | 4 | 阿贝拉 L130→改引短串「爱德华多·阿贝拉」；全国旅游推介委员会 L162→L164；木偶 L276→L274；方兹 L642→L644 | 改行号或缩引文 |
| 原文用字不符 | 3 | `新国家体制（Estado Novo）` 原文作「**新**的国家体制」；`现代艺术周（Semana de Arte Moderna）` 在 L530 实为正文句「现代艺术周引入…」；`Fon-Fon!` 原文用全角 `！` | 改引原文实际片段 |

修后 519 条一次命中，`total 519 bad 0`。

另有一处 `add_chapter_source.py` 报「起点标记不在行内：奥斯卡·王尔德」——原文 L557 作「奥斯卡·王 **尔德**（Oscar Wilde）」，OCR 在「王」与「尔」之间插了空格。起点标记缩到「奥斯卡·王」后通过。

## 5. 门禁

| 项 | 结果 |
|---|---|
| `check_card --all` | 5507 张，0 错 |
| `structure.py --check` | PASS，382 主题／5453 归属／54 待定 |
| `status.py --write` | 5507 张，一致 4988、差异 519（本章新增），已回写 |
| `build_explorer --check` | PASS |
| `index --check` | 4 个派生文件，0 过期 |
| `audit_graph` | 29 项通过，0 不通过；章内卡数 ch29=519 |
| `check_pipeline` | 0 错，证据 5883 行／陈述 11590 条／边 8 条 |
| `ledger --check` | 账本一致，2647 对象／5507 卡／待建 0 |
| `tests/run_tests.py` | 见 §7 |

### 5.1 未归属归零的两处

首轮 `structure.py` 写后自检 FAIL，122 张未归属，拆开是三件事：

1. **`ch29-24`（杂志、期刊和报纸）与 `ch29-25`（现代艺术周的影响）两个主题文件是手建的**，`auto_topics.py` 没铺出来：前者因为 L234 伪标题当时还在 `exempt`（切出假节，真节成员不够门槛被跳过），后者因为该节 8 张卡时未过 `auto_topics` 的判重条件。搬迁伪标题、手建两个主题文件后归位。`ch29-25` 后来重算成 16 张卡，basis 已改。
2. **`single-handle-plow`（单把犁）**：「农业设备」一节（L212–L215）只有 1 张卡，未过 ≥2 门槛，按契约进 `_pending.yml` 的 `thin_section` 池，不立主题。
3. 其余是上面两处的连带：主题文件建好、成员表由 `structure.py` 填上后自动归零。

## 6. 待补与未建

见 `04-runtime/_ch29_missing_sources.md`：已有卡命名与类型存疑 6 条、背景提及未建卡未补源 16 条、原文存疑 8 处。

## 7. 回归测试

单独跑、无并发写库。结果：**全部通过（20 分 21 秒）**。关键项：引文逐字回查 0 问题、`--semantic` 0 条失败、5507 张卡各有行级判读、图谱页内联数据与卡数一致（5507 张／语义边 8／归属边 5453）、账本 2647 对象／685 admit／已建 685／待建 0、42 对象 7 批分批计划与 ledger 待建集合互等、门禁负例 8 项全绿。

## 8. 原文问题

1. **章题与用户口径不符**：原文只讲古巴、墨西哥、巴西，「北美」不在本章，见 §0。
2. L232 句子被图版页从中间切断（「…进口印刷设备印制，包」→ L251「括轮转印刷机」），是 `R1_tail_no_terminator` 74 处里最影响建卡的一处，见 §2.3。
3. L234、L353 两条伪标题分别被 OCR 标成 `##` 与 `#`，后者是**一级**标题，在 `##` 体系里会切出比大节更高的一层——`plate_skips()` 按行号跳过，与层级无关，所以不影响结果，但说明 MinerU 的层级判断不可信。
4. L304「詹姆斯·德克（James Leyendecker）」：中文名与英文名对不上，实为 J. C. Leyendecker（`j-c-leyendecker`），「德克」疑为「莱因德克」的脱字。
5. L261「诺瓦利斯（Novalis）、波德莱尔（Novalis）」：两个不同的名字共用同一个括注，前者应为 Novalis、后者应为 Baudelaire，原文把波德莱尔的括注写成了 Novalis。该句未用于建卡。
6. L290「里克·萨洛蒙（Eric Salomon）」：通行作 Erich Salomon，已有卡 `erich-salomon` 用 Erich，原文作 Eric。
7. L341「保罗·维莱因（Paul Verlaine）」：通行译「魏尔伦」，已有卡 `paul-verlaine` 用「魏尔伦」。
8. L557「奥斯卡·王 尔德」：OCR 在人名中间插空格，影响引文切片，见 §4。

## 9. 工具缺陷补记

`01-domain/plate-headings.yml` 上一轮（ch28）被写成 `\r\r\n` 行尾 934 处，本轮开头用按字节替换（`b'\r\r\n'` → `b'\r\n'`）修了两遍才清零——第一遍修完、插入 ch29 新条目时又引入 66 处，第二遍才归零。原因是插入代码用了 `split('\n')` + `join('\r\n')`，把原有的 `\r` 留在了行尾。

**铁律：`plate-headings.yml` 必须按字节读写（`read_bytes` / `write_bytes`），禁止 `split('\n')` 后 `join('\r\n')`。** 该文件是 CRLF，任何按行切分的文本处理都会把 `\r` 当正文。
