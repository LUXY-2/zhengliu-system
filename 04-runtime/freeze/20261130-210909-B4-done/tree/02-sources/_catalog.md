# 来源目录

来源只追加，不改写。每条记：文件、校验值、获取方式、已知缺陷、已用范围。

## ch01-prehistory

| 项 | 值 |
|---|---|
| 文件 | `ch01-prehistory/ch01-prehistory.md`（副本，原件未动） |
| 原件路径 | `D:/电脑管家迁移文件/xwechat_files/wxid_vuwsn5z40of322_d08f/msg/file/2026-11/MinerU_markdown_5第1章史前时代_2127337877300948992.md` |
| 规模 | 144 行 / 25 KB |
| SHA256 | `6b63d6de1e1ff59462f4250eeb5ffcad514d8185339342b8e5f8e391b67dcb40` |
| 获取方式 | 用户提供（微信文件，MinerU 导出） |
| 内容 | 设计史 第1章 史前时代：简介 / 语言的发端 / 石器时代的迁徙 / 最早的工具 / 洞穴和岩石绘画 / 参考文献 / 文献综述 |

### 已知缺陷（影响证据定位，引用前必读）

| 编号 | 位置 | 问题 |
|---|---|---|
| 断裂 1 | L12 → L14 | 段末「就像我」句子未完，跨页丢失后续 |
| 断裂 2 | L26 段首 | 「统相区分」缺前半句，应为上一页续行 |
| 断裂 3 | L120 → L126 | 「它们是根」+「据富有想象力的形式组合而来」应连读，中间被标题割断 |
| 错位 | L122–L124 | 「参考文献」「文献综述」两个标题插在正文中，其后仍有 8 段正文 |
| 原文错误 | L56 / L81 / L116 / L130 | Melka Kunrure（通行 Kunture）、Jurgensen Thomsen（通行 Christian Jürgensen Thomsen）、哥姆洞穴 Font-de-Gaume（通译丰德高姆）、胡哈·安那尔（通译休·昂纳） |
| 图版 | L56 / L64 / L71 / L89 / L106 | 5 条图版说明含出土地、年代、藏地，正文未重复，须与正文并列作证据 |

机械检测：`python scripts/intake.py 02-sources/ch01-prehistory/ch01-prehistory.md --damage`，4 处全部命中。

### 已用范围

- 判定表：`03-knowledge/intake/ch01.verdicts.yml`（79 项，82 条引文已逐字反查）
- 建卡：9 张（`python scripts/ledger.py` 的 `cards_on_disk` 为唯一事实；此处手写的数字已漂移过一次，写明日期仅供追溯：2026-11-30 首轮 8 张，同日补 1 张）
- 分类账：`03-knowledge/ledger.yml`（79 个对象逐行；待建卡数看 `admit_without_card`，不要手数）
- 未覆盖：L100–L110 陶器工艺细节、L114 岩画年代争议、L130 文献综述的荐书部分
