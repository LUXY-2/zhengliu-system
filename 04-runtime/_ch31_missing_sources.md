# 第31章 待补来源、命名存疑与未建卡清单

建章日期 2026-12-08。本章 542 张新卡、33 张已有卡补来源；以下是本章提到但没有落成「第二来源」、没有建卡，或已有卡本身需要区分的对象。

## 一、已补第二来源的同一实体（33 条）

本章对下列对象提供独立事实增量，因此只补来源、不另建卡：`wilfrid-laurier`、`elbert-hubbard`、`massey-harris`、`curtiss-wright`、`toronto-lithographing`、`edward-johnston`、`fred-goudy`、`laszlo-moholy-nagy`、`hupmobile`、`blamire-young`、`raymond-mcgrath`、`rene-lalique`、`norman-lindsay`、`will-bradley`、`esquire`、`gyorgy-kepes`、`lund-humphries`、`lner`、`bulletin-australia`、`j-f-archibald`、`grand-rapids`、`gilbert-rohde`、`charles-robert-ashbee`、`walter-crane`、`henry-ford-automaker`、`eric-gill`、`sunshine-harvester`、`herbert-read`、`art-and-industry`、`australian-art-henry`、`new-zealand-herald`、`jack-beddington`、`erte`。

补源 SPEC 为 `scripts/specs/ch31_sources.py`。frontmatter 首行空行问题 33/33 全部复现，已按字节清掉。

## 二、同名异实体（6 条）

| 已有卡 slug | 已有卡对象 | 本章对象 | 处理 |
|---|---|---|---|
| `silver-arrow` | 流线型轿车「银箭」 | 加拿大 AEA 飞机「银箭」 | 另建 `银箭（飞机）`，slug `silver-dart-aircraft` |
| `zenith-group` | 罗马尼亚先锋艺术团体 Zenith | 澳大利亚收音机品牌 Zenith | 另建 `臻尼斯（收音机）`，slug `zenith-radio` |
| `austral-chile` | 智利《南方》杂志 | 澳大利亚 Austral 汽车 | 另建 `澳斯崔尔（汽车）`，slug `austral-car` |
| `laszlo-moholy-nagy` | 设计师本人 | 伦敦莫霍利-纳吉设计工作室 | 另建 `莫霍利-纳吉设计工作室`，slug `moholy-nagy-studio` |
| `canadian-journal` | 加拿大《Canadian Journal》 | 《The Canadian Magazine》 | 另建 `加拿大杂志（The Canadian Magazine）`，slug `the-canadian-magazine` |
| `prague-school-of-applied-arts` | 布拉格应用艺术学院 | 温哥华装饰与应用艺术学院 | 另建 `温哥华装饰与应用艺术学院`，slug `vancouver-school-of-decorative-and-applied-arts` |

这些卡的 aliases 互指尚未补齐。后续若做实体索引，须先按本表分辨，不能只按中文名合并。

## 三、只作背景提及、未建卡未补源（5 条）

| 对象 | 本章行 | 本章说法 | 已有卡 |
|---|---:|---|---|
| 《时尚》（Vogue） | 534 | 《家》模仿的两种国际时尚刊物之一 | `vogue` |
| 《时尚芭莎》 | 534 | 同上 | `harpers-bazar` |
| 《关于使用部分闲置募集资金进行现金管理的协议》 | 488 | 图版页 OCR 夹入的金融文件标题，非本章知识对象 | 无卡 |
| 「现代」（moderne） | 31 | 家具风格形容词，不是独立命名对象 | 无卡 |
| 「丛林仙子」 | 511 | 与「丛林宝宝」同指 May Gibbs 的桉树坚果宝宝 | 无卡 |

判定标准沿用前章：只有一句带过、没有独立事实增量时不补源，避免稀释证据表信噪比。

## 四、原文存疑（6 处）

1. L187 战争海报艺术家句子开头残缺，只余「E. Nobbs, 1875—1954）完成的」；未据此补人。
2. L259「才批准该法令」句首缺失，未据此建卡。
3. L308「在两次世界大战期间，澳大利亚的工业设计……」句子顺序被图版切乱；相关卡片按可核片段建。
4. L488 夹入与本章无关的金融协议标题，已排除。
5. L656「(604) 平面设计」含页码前缀且无正文，未另立主题。
6. 人名「恩格斯·科克伦」对应 Grace Cochrane，原文译名可疑；按原文建卡，未改源文。

## 五、结构层待办

无新增待定卡。两处伪标题 L359、L490 已从 `exempt` 搬到 `demoted`；全库待定池仍为 55 张，均为前章遗留。
