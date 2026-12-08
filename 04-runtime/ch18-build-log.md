# 第18章建卡记录（2026-12-08）

原文：`02-sources/ch18-avant-garde/ch18-avant-garde.md`（810 行，MinerU 导出）
章节：第18章 先锋派的艺术与文学（1897—1918）

## 1. 本章的结构缺陷（本次新增的处理方式）

原文 L216—L460 是《费加罗报》1909 年 2 月 20 日版面图的 OCR，图版页替代了正文页，
**意大利未来主义一节的标题随之消失**。后果：L210—L503 这一大段正文（马里内蒂宣言、自由词、
Zang Tumb Tumb、《拉谢巴》、坎吉洛与索菲奇）若按现有标题行分节，会被切进「Les Courses」
「www.csc.com」「LACERBA」等版面伪节，31 张卡挂错节。

按 `structure-policy.yml` §2 的既有口径「来源原文不改写，错在读取方式就改读取方式」，做了两件事：

1. `01-domain/plate-headings.yml` 新增 `restored` 段，登记一条虚拟边界：
   `ch18-avant-garde / L210 / 意大利未来主义`。
   标题不是凭空取的——本章参考文献一节按运动分列书目，L778 的标题正是「意大利未来主义」，
   用的是本章自己的说法。`why` 里写清「标题被图版吃掉」与「标题依据哪一行」。
2. 该版面上 15 条被识别成标题的行（L216 LE FIGARO、L231 SOMMAIRE、L233/L247 PAGE…、
   L262 Le Futurisme、L268 Manifesto da Futurisme、L344 Les Courses、L356 A Travers Paris、
   L360 [Unreadable]、L368 E. DE VILLIEMERANT…、L373 日期抬头、L375 ARCHITECT、
   L394 www.csc.com、L461 LACERBA、L592 封面字样）全部由 `exempt` 改列 `demoted`，
   并回填「受影响的卡」（L394 18 张、L461 8 张、L592 3 张）。

配套代码改动：

- `scripts/structure.py`：新增 `restored_sections()`，`sections()` 把虚拟边界并进标题集；
  `--check` 新增四条校验——四键齐（source/line/title/why）、标题必须含汉字、行号必须在原文内、
  该行不能已经是一个真标题（否则会切出两个同名边界）。
- `scripts/intake.py`：`build()` 接受 `restored` 边界；`restored_boundaries()` 读同一张表。
  注意 `--out` 不给就不写文件，重跑分节必须带 `--out 03-knowledge/intake/ch18-avant-garde`。
- `scripts/auto_topics.py`：修同名节重复铺主题。`covered` 原先只从既有主题文件预填，
  一次运行里不更新，于是正文「意大利未来主义」(L210) 与参考文献「意大利未来主义」(L778)
  各铺出一个主题（ch18-09 / ch18-10），31 张卡被两个主题同时claim。改为建完即 `covered.add(sec)`。

## 2. 建卡

- SPEC：`scripts/specs/ch18.py`，201 条（编译前 203 条，另按跨章已有对象剔除 6 条）。
  引文全部由锚串在原文逐字定位后生成，没有手抄行号，故 `quote` 与行号无失配。
- `bulk_chapter.py`：编译 428 条，admit 197 / reject 231，生成 197 张卡、证据表、claims、review。
- 定义直接取 `claim_text`（ch17 起既已如此），不写占位串。

拒绝的 6 个对象（跨章已有，不重复建）：

| 对象 | 原因 |
|---|---|
| 查尔斯·波德莱尔 | 已有卡 `persons/charles-baudelaire.md` |
| 鲁道夫·库奇 | 已有卡 `persons/rudolf-koch.md`（ch17 表现主义字体） |
| 托马斯·比维克 | slug `thomas-bewick` 已被占 |
| 梅森立体主义 | slug `maison-cubiste` 已在 ch17 建过 |
| 艺术世界 | slug `mir-iskusstva` 已在 ch9 建过 |
| 欧米加工坊 | slug `omega-workshops` 已在 ch17 建过 |

## 3. 主题

9 个主题，按节落成员：

| 主题 | 节 | 卡数 |
|---|---|---:|
| ch18-01 | 简介 | 16 |
| ch18-02 | 表现主义 | 22 |
| ch18-03 | 立体主义和俄耳甫斯主义 | 50 |
| ch18-04 | 俄国的未来主义 | 36 |
| ch18-09 | 意大利未来主义 | 31 |
| ch18-05 | 旋涡主义画派 | 7 |
| ch18-06 | 起源于苏黎世 | 18 |
| ch18-07 | 纽约的杜尚与皮卡比亚 | 14 |
| ch18-08 | 苏黎世达达主义的衰落 | 3 |

- 「达达主义」(L571—572) 只是父级标题，两行正文即转入「起源于苏黎世」，本身 0 卡，不立主题。
- 没有 1 卡薄节，`_pending.yml` 条目数不变（32）。
- 9 个研究问题全部按节原文重写成机制性问题，占位问句清零。例：
  ch18-09「意大利未来主义为何要靠破坏语法与版面来传达速度与同时性，马里内蒂的排版实验又怎样刺激别国的激进排版？」

## 4. 门禁

- `python scripts/check_card.py --all`：1887 张，0 项错误。
- `python scripts/structure.py --check`：PASS（192 主题 / 1855 归属 / 32 待定）。
- `python scripts/build_explorer.py --check`：PASS；图谱页已重建（1170.7 KB）。
- `python scripts/audit_graph.py`：PASS（章内卡数 ch18=197）。
- `python scripts/check_pipeline.py`：机械错误 0。
- `python scripts/ledger.py` 重生成后 `--check`：一致（2647 个对象 / 1887 卡 / 待建 0）。
  首次跑回归时 L3.3「分类账」判红，原因是账本还停在 1690 卡；重生成即恢复，说明这道门禁是活的。
- `python tests/run_tests.py`：**60 项全通过，exit 0**（约 7 分 50 秒）。
- `python scripts/status.py --write` 回写 194 张差异卡的 `evidence_status`，`index.py` 重建索引。

## 5. 遗留（不是本轮结论）

1. 上表 6 个老对象缺本章证据。应按 ch17 先例给老卡补 `sources` 行（波德莱尔的现实主义号召、
   库奇字体在表现主义海报里的承继、比维克木口木刻的衰落），而不是新建卡。
2. `restored` 机制目前只有 ch18 一条。ch24/25/26/27/28/36 都存在「长段正文夹在无标题区间」，
   尚未逐条判明是图版切断了同一节（降级即可）还是真丢了标题（需补 restored）。
   建那几章时要先做这个判断，否则卡会挂到上一节。
3. ch18 的 `节` 与 `参考文献` 子标题同名（意大利未来主义、旋涡主义画派各两次）。
   现有校验按标题字符串匹配，靠「书末小节无卡」兜住；若将来给参考文献建卡，须先改匹配键。
4. ch19—ch36 共 18 章未建。
