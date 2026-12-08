# 第31章 英联邦国家：加拿大、澳大利亚和新西兰 (1900—1939) 建章记录

- 建章日期：2026-12-08
- 原文：`02-sources/ch31-commonwealth/ch31-commonwealth.md`，1233 行（正文 L4—L701，L703 起为参考文献与书目）
- SPEC：`scripts/specs/ch31.py`（542 条）
- 补源 SPEC：`scripts/specs/ch31_sources.py`（33 张已有卡）
- 判定表：`03-knowledge/intake/ch31.verdicts.yml`，773 项（admit 542 / reject 231）

## 1. 规模

| 项 | 数 |
|---|---:|
| 原文行数 | 1233（正文 698 行） |
| 机械候选 | 763（paren_gloss 610、title_quote 124、figure_ref 14、figure_caption 13、date_ago 2） |
| SPEC | 542 |
| 新建卡 | **542** |
| 补来源的已有卡 | 33 |
| 主题 | 24 个 |
| 全库 | 6462 卡／430 主题／6407 归属／55 待定 |

## 2. 结构特点

- **两处伪标题从 `exempt` 搬到 `demoted`**：L359 `FIRST AUSTRALIAN EXHIBITION OF WOMEN'S WORK.` 下 17 张卡回并「艺术与工艺」（L350–L370）；L490 `WALKABOUT AUSTRALIA AND THE SOUTH SEAS` 下 1 张卡回并「旅游图片」（L468–L502）。`demoted` 111→113，`exempt` 16→14。
- **`## 家居空间设计`（L348）是空节**：标题下没有正文卡，内容由 L350 起的「艺术与工艺」承接；不补 `#`，不立主题。
- **`## (604) 平面设计`（L656）含页码前缀**：该节正文为零，主题 `ch31-23` 的 basis 写明此情况，未另立主题。
- **同名「平面设计」跨加拿大与澳大利亚合并**：L179–L190 与 L402–L448 共用主题键 `ch31::平面设计`，只立 `ch31-09`，basis 双标两个区间。
- **`auto_topics.py` 的初版 basis 数字与重算结果不同**：结构层重算后，`ch31-03` 15→12、`ch31-05` 35→33、`ch31-06` 9→7、`ch31-07` 41→39、`ch31-09` 48→45、`ch31-10` 53→46、`ch31-12` 57→50、`ch31-13` 44→42、`ch31-14` 3→17、`ch31-15` 25→24、`ch31-17` 12→13、`ch31-19` 8→7、`ch31-22` 41→40。24 个主题的问题与 basis 已按重算结果改写。

## 3. 补源（33 张）

全部是跨章同实体或译名分歧，未新建卡：`wilfrid-laurier`、`elbert-hubbard`、`massey-harris`、`curtiss-wright`、`toronto-lithographing`、`edward-johnston`、`fred-goudy`、`laszlo-moholy-nagy`、`hupmobile`、`blamire-young`、`raymond-mcgrath`、`rene-lalique`、`norman-lindsay`、`will-bradley`、`esquire`、`gyorgy-kepes`、`lund-humphries`、`lner`、`bulletin-australia`、`j-f-archibald`、`grand-rapids`、`gilbert-rohde`、`charles-robert-ashbee`、`walter-crane`、`henry-ford-automaker`、`eric-gill`、`sunshine-harvester`、`herbert-read`、`art-and-industry`、`australian-art-henry`、`new-zealand-herald`、`jack-beddington`、`erte`。

`add_chapter_source.py` 的 frontmatter 首行空行缺陷 33/33 全部复现，已按字节清掉。

## 4. 三路查重与改名

三路查重共发现原始冲突 46 条。同一实体改补源，不同实体保留新卡并加限定：

- `银箭（飞机）` vs `silver-arrow`（流线型轿车）
- `臻尼斯（收音机）` vs `zenith-group`（艺术团体）
- `澳斯崔尔（汽车）` vs `austral-chile`（智利《南方》）
- `莫霍利-纳吉设计工作室` vs `laszlo-moholy-nagy`（人物）
- `加拿大杂志（The Canadian Magazine）` vs `canadian-journal`
- `温哥华装饰与应用艺术学院` vs `prague-school-of-applied-arts`

《时尚》（Vogue）与《时尚芭莎》在本章只作《家》的参照对象，没有独立事实增量，未建卡、未补源。

## 5. 引文

`check_spec ch31` 542 条 `bad 0`。初版生成器有两处机械问题：SPEC 行末漏逗号导致 Python 隐式字符串拼接；英文名 slug 未转小写导致首字母被正则吃掉。两处已修。补源起点标记均命中，未再出现 OCR 断字导致的失败。

## 6. 门禁

| 项 | 结果 |
|---|---|
| `check_card --all` | 6462 张，0 错 |
| `structure.py --check` | PASS，430 主题／6407 归属／55 待定 |
| `status.py --write` | 6462 张，一致 5920、差异 542（本章新增），已回写 |
| `build_explorer --check` | PASS |
| `index --check` | 4 个派生文件，0 过期 |
| `audit_graph` | 29 项通过，0 不通过；ch31=542 |
| `check_pipeline` | 0 错，证据 6900 行／陈述 13562 条／边 8 条 |
| `ledger --check` | 账本一致，2647 对象／6462 卡／待建 0 |
