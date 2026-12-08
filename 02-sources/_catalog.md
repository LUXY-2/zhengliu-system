# 来源目录

来源只追加，不改写。每条记：文件、校验值、获取方式、已知缺陷、已用范围。

> **待补已消（2026-12-03）**：此前第 5 章原件未提供（误收两个相同的第 4 章文件），
> 现收到原件 `C:/Users/luxy1/Desktop/MinerU_markdown_第5章亚洲、非洲和美洲_2128475130479882240.md`，
> 已按 S1 落档为 `ch05-asia-africa-americas/`，全部 12 章齐备。

## ch01-prehistory

| 项 | 值 |
|---|---|
| 文件 | `ch01-prehistory/ch01-prehistory.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/file/2026-11/MinerU_markdown_5第1章史前时代_2127337877300948992.md` |
| 规模 | 144 行 / 25 KB |
| SHA256 | `6b63d6de1e1ff59462f4250eeb5ffcad514d8185339342b8e5f8e391b67dcb40` |
| 获取方式 | 用户提供（微信文件，MinerU 导出） |
| 内容 | 设计史 第1章 史前时代：简介 / 语言的发端 / 石器时代的迁徙 / 最早的工具 / 洞穴和岩石绘画 / 参考文献 / 文献综述 |

### 对照源（不是证据源）

| 项 | 值 |
|---|---|
| 文件 | `ch01-prehistory/ch01-prehistory.pdf`（副本） |
| 原件路径 | `D:/电脑管家迁移文件/.../2026-11/5第1章史前时代.pdf` |
| 规模 | 10 页 / 1.5 MB，文本层可抽（非扫描件） |
| SHA256 | `a97d16ef69ac48edd2270c317134e70bbf410933be664ee4dc70ac98aefddd41` |
| 用途 | **只用于 L2.2 覆盖核对**，与 md 逐字对齐，查 md 是否漏段。不作为证据引用；证据表仍只引 md 的行号 |
| 为何不登记进 `registry.yml` | registry 是「可被证据表引用的来源」清单。PDF 与 md 是同一著作同一章的两种载体，登记成第二个 source 会让 `source_count` 与独立性组凭空多一份，而它一条证据也没承载过 |


### 已知缺陷（影响证据定位，引用前必读）

| 编号 | 位置 | 问题 |
|---|---|---|
| 断裂 1 | L12 → L14 | 段末「就像我」句子未完，跨页丢失后续 |
| 断裂 2 | L26 段首 | 「统相区分」缺前半句，应为上一页续行 |
| 断裂 3 | L120 → L126 | 「它们是根」+「据富有想象力的形式组合而来」应连读，中间被标题割断。**2026-11-30 对 PDF 后更正**：不是句子损坏，是两段被错接（详见下节） |
| 错位 | L122–L124 | 「参考文献」「文献综述」两个标题插在正文中，其后仍有 8 段正文 |
| 原文错误 | L56 / L81 / L116 / L130 | Melka Kunrure（通行 Kunture）、Jurgensen Thomsen（通行 Christian Jürgensen Thomsen）、哥姆洞穴 Font-de-Gaume（通译丰德高姆）、胡哈·安那尔（通译休·昂纳） |
| 图版 | L56 / L64 / L71 / L89 / L106 | 5 条图版说明含出土地、年代、藏地，正文未重复，须与正文并列作证据 |

机械检测：`python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md --damage`，4 处全部命中。

### 覆盖核对结论（L2.2，2026-11-30）

`python scripts/coverage_audit.py` 把 md 与 PDF 文本层逐字对齐：覆盖率 **93.31%**，
真漏段 **2 处 / 129 字**，全部登记在 `01-domain/transcription-gaps.yml`；另有 4 段错位。

| 类别 | 结论 |
|---|---|
| 真漏段 2 处 | 与机械检测的「断裂 1」「断裂 2」完全对应 —— 两套独立方法指向同一处，说明这两处确实是导出时丢的，不是断句错觉 |
| 错位 4 段 | md 里有原文，只是位置被挪：3 条图注被移到引用它的正文之后；L126/L130 是句子错接 |
| 断裂 3 的真相 | **不是句子损坏。** p9 上是完整两句：「…以便证实石器时代、青铜时代和铁器时代的三时代体系，石器时代内部划分为史前人类、人种以及石器时代工具制造的五阶段体系。」md 把第二句挪到 L130 段首，又把壁画段的「据富有想象力的形式组合而来…」错接到「…铁器时代的」后面。缺的是顺序，不是字 |

报告：`04-runtime/transcription-coverage.md`（同名 json 供门禁校验）。
md 与 PDF 的 SHA256 都已记进登记表，任一变化即判报告过期。

### 已用范围

- 判定表：`03-knowledge/intake/ch01.verdicts.yml`（79 项，82 条引文已逐字反查）
- 建卡：9 张（`python scripts/ledger.py` 的 `cards_on_disk` 为唯一事实；此处手写的数字已漂移过一次，写明日期仅供追溯：2026-11-30 首轮 8 张，同日补 1 张）
- 分类账：`03-knowledge/ledger.yml`（79 个对象逐行；待建卡数看 `admit_without_card`，不要手数）
- 未覆盖：L100–L110 陶器工艺细节、L114 岩画年代争议、L130 文献综述的荐书部分

---

## ch02-early-civilizations

| 项 | 值 |
|---|---|
| 文件 | `ch02-early-civilizations/ch02-early-civilizations.md`（副本，原件未动） |
| 原件路径 | `D:/MinerU_markdown_6第2章早期文明_2127737680778342400.md` |
| 规模 | 367 行 / 52 KB |
| SHA256 | `b055f63746e369d00ed4175f83e265df6a57ad07e8206a17cc07576c2d25f221` |
| 获取方式 | 用户提供（MinerU 导出，磁盘原件） |
| 内容 | 设计史 第2章 早期文明：简介 / 美索不达米亚 / 腓尼基 / 埃及 / 爱琴海文明 / 印度河流域文明 / 中国 / 中国汉字 / 其他早期文化 / 参考文献 |

### 版本更正（2026-12-02）

12-01 20:21 曾落档一个 **237 行删图注版**（sha256 `49f15fbce889b2dacb76da72f9fd74f07268249ae8af4cf8e26af8c2c99cde9f`），
行号与本次原件不同。原件按 S1 重落档后，旧副本留作 `ch02-early-civilizations.legacy-237.md`，
**不作为证据源**。基于旧版行号建的 4 张卡（cuneiform / papyrus / phoenician-alphabet / potters-wheel）
的 source_span 已失效，须按 367 行版重定位后再反查引文。

### 已知缺陷（367 行版，引用前必读）

| 编号 | 位置 | 问题 |
|---|---|---|
| 断裂 1 | L11 段末 | 「这一时期工」句未完，跨页丢失后续 |
| 断裂 2 | L41 段末 | 「由于要负责文字的记」句未完，跨页丢失后续 |
| 断裂 3 | L272 段末 → L274 | 「可追溯至公元前」+「4000 到公元前 1000 年」应连读，被图版说明割断 |
| 错位 | L286–L288 | 「参考文献」为空标题，「文献综述」标题之后仍有正文（至 L292） |
| 原文错误 | L290 | 「亨利·霍奇」与著作栏「Hodges, Henry」同指；「爱德华·卢西-史密斯」著作栏拼作「A Concice History」（通行 Concise） |

### 已用范围

截至 2026-12-02，判定表尚未建立。4 张先行卡未进 ledger 命中，须在 S4 判定表中统一登记。

---

## ch03-classical-byzantine

| 项 | 值 |
|---|---|
| 文件 | `ch03-classical-byzantine/ch03-classical-byzantine.md`（副本，原件未动） |
| 原件路径 | `C:/Users/luxy1/Desktop/MinerU_markdown_第3章_古典时期和早期拜占庭_2128415618221846528.md` |
| 规模 | 252 行 / 34 KB（末行无换行，wc -l 报 251） |
| SHA256 | `d808ff1b76b7b3902d71fedadc7a8fd31af19f3514e326274d9f4160be076f60` |
| 获取方式 | 用户提供（MinerU 导出，磁盘原件） |
| 内容 | 设计史 第3章 古典时期和早期拜占庭：简介 / 希腊手工艺品及发明 / 希腊文字 / 罗马工艺品及工程建造 / 罗马标识、海报及字体 / 欧洲铁器时代及大迁徙时期 / 拜占庭 / 参考文献 |

### 已知缺陷（引用前必读）

| 编号 | 位置 | 问题 |
|---|---|---|
| 断裂 1 | L28 段末 | 「陶艺画家不仅是一名技艺精湛的陶」句未完，跨页丢失后续；L41 以「49 器技师」续接 |
| 断裂 2 | L47 段末 → L57 | 「他们的设」+「计基于结构元素之间的关系」被图 3.02 图注割断 |
| 断裂 3 | L124 段末 → L148 | 「由24个缩减至23个；」+「在中世纪时又添加了三个字母」被图 3.06/3.07 割断 |
| 断裂 4 | L166 段末 | 「在它矗」句未完，跨页丢失后续 |
| 错位 | L174–L176 | 「参考文献」为空标题，「文献综述」标题之后仍有正文（至 L178） |
| 原错 1 | L2 | 章副题「公元前 900 元元 800」疑为「公元前900—公元800」OCR 错误 |
| 原错 2 | L34 | 基里克斯杯图注「公元前 540 年」，正文 L26 未给年代；照录 |
| 原错 3 | L87 | 查士丁尼大帝门楣铭文标「公元前 538 年」与史年不符；照录不改 |
| 原错 4 | L95 | Phrygian cap 译作「弗吉尼亚无边便帽」；照录 |
| 原错 5 | L103 | 波特兰花瓶正文作「公元前1世纪」，图3.05 作「5-25年」；两者照录 |
| 原错 6 | L108–L110 | 版权行混入正文，与「虽然这个画面…」连成一行 |
| 原错 7 | L156 | Gundestrip 通行拼作 Gundestrup；照录 |
| 原错 8 | L178 | Hopper 书名号误并入 Alison Burford；以 L214 书目栏为准分开著录 |
| 原错 9 | L244 | 「Stokstad, Marilyn. Art History. New York:」书目不全 |

---

## ch04-medieval-islam

| 项 | 值 |
|---|---|
| 文件 | `ch04-medieval-islam/ch04-medieval-islam.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/0/4.md` |
| 标题 | 第4章 中世纪欧洲和伊斯兰世界 (800—1200) |
| 规模 | 303 行 / 52 KB |
| SHA256 | `dfc31c114cfc61c986407eaae935a8b845ec90d9e286af4e3831fd235b35c614` |
| 机械检测 | 10 处段落断裂、18 节；明细见 `03-knowledge/intake/ch04-medieval-islam.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch06-renaissance-ottoman

| 项 | 值 |
|---|---|
| 文件 | `ch06-renaissance-ottoman/ch06-renaissance-ottoman.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/2/6.md` |
| 标题 | 第6章 欧洲文艺复兴与奥斯曼帝国(1200—1750) |
| 规模 | 879 行 / 128 KB |
| SHA256 | `c7046fbe50dfdbb41586f065e578708ac40d1c7793c439c0c142ca92372e5649` |
| 机械检测 | 48 处段落断裂、31 节；明细见 `03-knowledge/intake/ch06-renaissance-ottoman.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch07-cultural-encounters

| 项 | 值 |
|---|---|
| 文件 | `ch07-cultural-encounters/ch07-cultural-encounters.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/3/7.md` |
| 标题 | 第7章 文化的交汇 (1200—1750) |
| 规模 | 640 行 / 80 KB |
| SHA256 | `1d442012e2822c6f047a802f88f1c7323b431085dc39214e62fd6f33512ab2cd` |
| 机械检测 | 59 处段落断裂、32 节；明细见 `03-knowledge/intake/ch07-cultural-encounters.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch08-industrial-revolution

| 项 | 值 |
|---|---|
| 文件 | `ch08-industrial-revolution/ch08-industrial-revolution.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/4/8.md` |
| 标题 | 第8章 欧洲与美国的工业革命 (1750—1830) |
| 规模 | 984 行 / 114 KB |
| SHA256 | `20e6f1cec9374d8075c66b2b1846a47cb206ae5836857c962b0c4e464212034b` |
| 机械检测 | 83 处段落断裂、79 节；明细见 `03-knowledge/intake/ch08-industrial-revolution.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch09-exhibition-britain

| 项 | 值 |
|---|---|
| 文件 | `ch09-exhibition-britain/ch09-exhibition-britain.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/5/9.md` |
| 标题 | 第9章 博览会时代：英国 (1830—1900) |
| 规模 | 477 行 / 69 KB |
| SHA256 | `51413b38c16be56702a4221c58613632da9b37a9aa2734977972baa17b066cb2` |
| 机械检测 | 32 处段落断裂、20 节；明细见 `03-knowledge/intake/ch09-exhibition-britain.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch10-arts-and-crafts

| 项 | 值 |
|---|---|
| 文件 | `ch10-arts-and-crafts/ch10-arts-and-crafts.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/6/10.md` |
| 标题 | 第10章 手工艺理想与艺术运动：英国及其他地区 (1861–1915) |
| 规模 | 624 行 / 96 KB |
| SHA256 | `95aef8d6fb4d53eeda872ef9d6dd466b19da3b2e684cd13096fe3b7167507d76` |
| 机械检测 | 25 处段落断裂、19 节；明细见 `03-knowledge/intake/ch10-arts-and-crafts.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch11-exhibition-elsewhere

| 项 | 值 |
|---|---|
| 文件 | `ch11-exhibition-elsewhere/ch11-exhibition-elsewhere.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/7/11.md` |
| 标题 | 第11章 博览会时代：英国之外的欧洲 (1830—1900) |
| 规模 | 544 行 / 94 KB |
| SHA256 | `da6916f4a74a614c365d9bd4c5e1a2cc7e77be0811f8e3f3dc0fc63afb226c20` |
| 机械检测 | 24 处段落断裂、29 节；明细见 `03-knowledge/intake/ch11-exhibition-elsewhere.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch12-art-nouveau

| 项 | 值 |
|---|---|
| 文件 | `ch12-art-nouveau/ch12-art-nouveau.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/8/12.md` |
| 标题 | 第12章 新艺术和装饰的冲动 (1890—1914) |
| 规模 | 952 行 / 152 KB |
| SHA256 | `43e5ee9104f1924955a793ce972dc4fdb202607360c93adb61bc32053fe62d6c` |
| 机械检测 | 50 处段落断裂、45 节；明细见 `03-knowledge/intake/ch12-art-nouveau.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂：段落末无句末标点，后续文字丢失；断裂处的引文不得跨行拼读。
- OCR 标题误识别：图片中的外文/花体字被识别为 `##` 标题；此类行只计入行号，不作证据。
- 图注与版权行混入正文：图注不作为正文陈述，版权行不作为知识对象。
- 参考文献栏：作者与书名以 apparatus 处理，不单独建卡。


---

## ch05-asia-africa-americas

| 项 | 值 |
|---|---|
| 文件 | `ch05-asia-africa-americas/ch05-asia-africa-americas.md`（副本，原件未动） |
| 原件路径 | `C:/Users/luxy1/Desktop/MinerU_markdown_第5章亚洲、非洲和美洲_2128475130479882240.md` |
| 规模 | 322 行 / 48 KB |
| SHA256 | `c1bf4e7bada4e2f8789614913722a1681b2bb03f8be448cc24c33e44637dfe47` |
| 机械检测 | 10 处段落断裂、21 节；明细见 `03-knowledge/intake/ch05-asia-africa-americas.damage.json` |

### 已知缺陷（引用前必读）

- 跨页断裂 10 处：段落末无句末标点，后续文字丢失；断裂处引文不得跨行拼读。
- 图注与版权行混入正文；OCR 把图片中的外文识别成 `##` 标题；此类行只计入行号，不作证据。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch13-usa

| 项 | 值 |
|---|---|
| 文件 | `ch13-usa/ch13-usa.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/9/MinerU_markdown_202612020057111_5d9c7a1e.md` |
| 规模 | 1482 行 / 197 KB |
| SHA256 | `71290f413b3d3db690a42d3951fe19a1222bd21dc0f9eac8c840f4e4e6e3f606` |
| 内容 | 第13章 美国 (1840—1900) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch13-usa.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch14-canada-australia-nz

| 项 | 值 |
|---|---|
| 文件 | `ch14-canada-australia-nz/ch14-canada-australia-nz.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/10/MinerU_markdown_202612020058496_3255b8ed.md` |
| 规模 | 742 行 / 101 KB |
| SHA256 | `e4c01a0b4455bb2f875d3f0cd501169aec3fdfef0457c52e7eff6b2cbd0e879c` |
| 内容 | 第14章 加拿大、澳大利亚和新西兰 (1300—1900) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch14-canada-australia-nz.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch15-other-regions

| 项 | 值 |
|---|---|
| 文件 | `ch15-other-regions/ch15-other-regions.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/11/MinerU_markdown_202612020058181_c2e20972.md` |
| 规模 | 700 行 / 90 KB |
| SHA256 | `f2dbe9ad61595d2b5c9e3fd97e823633d946a50251c7b714d1bc061b4716abd1` |
| 内容 | 第15章 其他各个地区的初步工业化 (1750—1900) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch15-other-regions.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch16-asia-africa-preindustrial

| 项 | 值 |
|---|---|
| 文件 | `ch16-asia-africa-preindustrial/ch16-asia-africa-preindustrial.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/12/16.md` |
| 规模 | 451 行 / 65 KB |
| SHA256 | `1551dbc3c61ff4ad10884f35a70a09de07c4f498ef45f0ab7ae457194ef5aaa4` |
| 内容 | 第16章 亚非地区及前工业化国家 (1750—1900) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch16-asia-africa-preindustrial.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch17-modern-design-west

| 项 | 值 |
|---|---|
| 文件 | `ch17-modern-design-west/ch17-modern-design-west.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/13/MinerU_markdown_202612020058805_580aaef9.md` |
| 规模 | 1211 行 / 173 KB |
| SHA256 | `c02ba312c41fd81d7637b868be55f60f61fd5bbabd9b5d88fb2ad28406ba6609` |
| 内容 | 第17章 欧美现代设计 (1900—1917) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch17-modern-design-west.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch18-avant-garde

| 项 | 值 |
|---|---|
| 文件 | `ch18-avant-garde/ch18-avant-garde.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/14/MinerU_markdown_202612020059363_8b844fad.md` |
| 规模 | 810 行 / 92 KB |
| SHA256 | `911614b8a15ca866d5b49a5ef941c4085a5ee5fd53be7d20069753818941891b` |
| 内容 | 第18章 先锋派的艺术与文学 (1897—1918) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch18-avant-garde.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch19-first-world-war

| 项 | 值 |
|---|---|
| 文件 | `ch19-first-world-war/ch19-first-world-war.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/15/MinerU_markdown_202612020059836_9443e30b.md` |
| 规模 | 169 行 / 25 KB |
| SHA256 | `d98f3a8742057c0402f8d8b8f028180c96fcd209f66c65aa428f67f6505c33ee` |
| 内容 | 第19章 第一次世界大战 (1914—1918) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch19-first-world-war.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch20-soviet-union

| 项 | 值 |
|---|---|
| 文件 | `ch20-soviet-union/ch20-soviet-union.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/16/20.md` |
| 规模 | 667 行 / 90 KB |
| SHA256 | `aea39233e0429ee6b4ecd43ee71ade992a323ba576a774d4ff0084c8dbeab039` |
| 内容 | 第20章 苏联 (1905—1928) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch20-soviet-union.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch21-weimar-germany

| 项 | 值 |
|---|---|
| 文件 | `ch21-weimar-germany/ch21-weimar-germany.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/17/MinerU_markdown_202612020100007_ce02a577.md` |
| 规模 | 854 行 / 125 KB |
| SHA256 | `56393e79ff73038f3693b010ed811f42c997ee95691ccf099a6aac506888c5fd` |
| 内容 | 第21章 魏玛德国 (1918—1933) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch21-weimar-germany.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch22-france

| 项 | 值 |
|---|---|
| 文件 | `ch22-france/ch22-france.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/18/MinerU_markdown_202612020100166_cdc28c8f.md` |
| 规模 | 621 行 / 97 KB |
| SHA256 | `b0a9cfeb824cd7c4d0fe5fc44271ebe28535a9c9eb3f801493714a4eccec1d86` |
| 内容 | 第22章 法国 (1918—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch22-france.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch23-britain

| 项 | 值 |
|---|---|
| 文件 | `ch23-britain/ch23-britain.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/19/MinerU_markdown_202612020100854_1324bdf4.md` |
| 规模 | 784 行 / 113 KB |
| SHA256 | `c5a10ef4281d4b61e8e0f1f42abe463a6c61942e6a29169d4657ebdc6459df79` |
| 内容 | 第23章 英国 (1918—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch23-britain.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch24-western-southern-europe

| 项 | 值 |
|---|---|
| 文件 | `ch24-western-southern-europe/ch24-western-southern-europe.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/20/MinerU_markdown_202612020100138_d8fefc9d.md` |
| 规模 | 1220 行 / 205 KB |
| SHA256 | `dcaae3ad5376d0ac8a8d9d39e62dd46b7479f499b35ff631e500f343c068602d` |
| 内容 | 第24章 西欧与南欧 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch24-western-southern-europe.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch25-central-eastern-europe

| 项 | 值 |
|---|---|
| 文件 | `ch25-central-eastern-europe/ch25-central-eastern-europe.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/21/MinerU_markdown_202612020100016_13a514ec.md` |
| 规模 | 1134 行 / 208 KB |
| SHA256 | `468f8d9d36f858e867fccf9c4da80112a713e021287ca811e680cea111b95778` |
| 内容 | 第25章 中欧和东欧 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch25-central-eastern-europe.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch26-scandinavia

| 项 | 值 |
|---|---|
| 文件 | `ch26-scandinavia/ch26-scandinavia.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/22/MinerU_markdown_202612020101086_3dd24d41.md` |
| 规模 | 507 行 / 89 KB |
| SHA256 | `93e367c9406081aec0bdc397f61f1393870270b45845b219da84740cfff24fbc` |
| 内容 | 第26章 斯堪的纳维亚 (1917—1945) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch26-scandinavia.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch27-italy-germany-ussr-portugal

| 项 | 值 |
|---|---|
| 文件 | `ch27-italy-germany-ussr-portugal/ch27-italy-germany-ussr-portugal.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/23/MinerU_markdown_202612020101708_86d53b71.md` |
| 规模 | 1443 行 / 194 KB |
| SHA256 | `0c5b384d662ecf41a5aec756f2c92c07632e08967951182c58cae82c5e34f552` |
| 内容 | 第27章 意大利、德国、苏联和葡萄牙 (1922—1940) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch27-italy-germany-ussr-portugal.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch28-usa

| 项 | 值 |
|---|---|
| 文件 | `ch28-usa/ch28-usa.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/24/MinerU_markdown_202612020101995_83a3ca43.md` |
| 规模 | 2090 行 / 315 KB |
| SHA256 | `4e35a88462a7818406cd22be4a4981af1786f6cdd843a69a0e36db1de02faf5d` |
| 内容 | 第28章 美国 (1917—1941) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch28-usa.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch29-latin-america-north

| 项 | 值 |
|---|---|
| 文件 | `ch29-latin-america-north/ch29-latin-america-north.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/25/MinerU_markdown_202612020101461_3c26bc42.md` |
| 规模 | 1396 行 / 198 KB |
| SHA256 | `a6a56045b8e29ca5febad40103a669679c6df4366c7d045a8e7280825dda34de` |
| 内容 | 第29章 拉丁美洲：古巴、墨西哥和巴西 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch29-latin-america-north.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch30-latin-america-south

| 项 | 值 |
|---|---|
| 文件 | `ch30-latin-america-south/ch30-latin-america-south.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/26/30.md` |
| 规模 | 670 行 / 134 KB |
| SHA256 | `e4037ddd85c4e576dada3c6a401d3ba44d3c79f22beb7709dd1f3273d5d8d05a` |
| 内容 | 第30章 拉丁美洲：智利、阿根廷、乌拉圭等 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch30-latin-america-south.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch31-commonwealth

| 项 | 值 |
|---|---|
| 文件 | `ch31-commonwealth/ch31-commonwealth.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/27/MinerU_markdown_202612020101795_61d41960.md` |
| 规模 | 1233 行 / 224 KB |
| SHA256 | `2c59aa31933fcf97ff5f1a1b23de7434bbfa98a3fae3f96bb98e71593250c2f5` |
| 内容 | 第31章 英联邦国家：加拿大、澳大利亚和新西兰 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch31-commonwealth.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch32-near-middle-east

| 项 | 值 |
|---|---|
| 文件 | `ch32-near-middle-east/ch32-near-middle-east.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/28/MinerU_markdown_202612020102283_31317bcc.md` |
| 规模 | 1709 行 / 241 KB |
| SHA256 | `747d07c4baabcb669a45e3b1f61099ec20d2951d9efce8b212cd1f408ccafaaf` |
| 内容 | 第32章 近东及中东地区 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch32-near-middle-east.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch33-africa

| 项 | 值 |
|---|---|
| 文件 | `ch33-africa/ch33-africa.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/29/MinerU_markdown_202612020102339_80b5f9db.md` |
| 规模 | 1089 行 / 140 KB |
| SHA256 | `45d96eceada64c504f978782e8e1868356b9cd2d3c0c5f31ed5f890017bd81c4` |
| 内容 | 第33章 非洲 (1900—1945) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch33-africa.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch34-asia-india

| 项 | 值 |
|---|---|
| 文件 | `ch34-asia-india/ch34-asia-india.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/30/MinerU_markdown_202612020102743_79073a17.md` |
| 规模 | 708 行 / 79 KB |
| SHA256 | `6565bc669d6027f4f1073b3a14b129cc44f1375ba7d5b2be6db2f15b9873f07f` |
| 内容 | 第34章 亚洲：印度、缅甸及其他地区 (1900—1945) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch34-asia-india.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch35-asia-china

| 项 | 值 |
|---|---|
| 文件 | `ch35-asia-china/ch35-asia-china.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/31/MinerU_markdown_202612020102615_e0e99b6d.md` |
| 规模 | 672 行 / 86 KB |
| SHA256 | `907336179bd89737c21fe719ee7500898bdd60862bef445598df261534f9e15e` |
| 内容 | 第35章 亚洲：中国和暹罗 (1900—1939) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch35-asia-china.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。

---

## ch36-asia-japan

| 项 | 值 |
|---|---|
| 文件 | `ch36-asia-japan/ch36-asia-japan.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/attach/926cd3da320cb6e05a2faed2d614b00e/2026-12/Rec/0408985224c15f76/F/32/MinerU_markdown_202612020102892_1dfd59de.md` |
| 规模 | 940 行 / 150 KB |
| SHA256 | `e32e41b31873ef53a371fbf883387e6e6fa10b570c980ccb14157c1d13077dfc` |
| 内容 | 第36章 亚洲：日本 (1900—1937) |

### 已知缺陷（引用前必读）

- MinerU 导出：图注、版权行混入正文；OCR 标题可能被误识别为 markdown 标题。
- 跨页断裂：机械检测明细见 `03-knowledge/intake/ch36-asia-japan.damage.json`；断裂处引文不得跨行拼读。
- 参考文献栏作者与书名以 apparatus 处理，不单独建卡。
