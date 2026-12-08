# 第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭 (1900—1939) 建章记录

- 建章日期：2026-12-08
- 原文：`02-sources/ch30-latin-america-south/ch30-latin-america-south.md`，670 行（正文 L4—L505，L506 起为参考文献）
- SPEC：`scripts/specs/ch30.py`（442 条 → 29 条改补源 → **413 条**）
- 补源 SPEC：`scripts/specs/ch30_sources.py`（29 张已有卡）
- 判定表：`03-knowledge/intake/ch30.verdicts.yml`，603 项（admit 413 / reject 190）

## 1. 规模

| 项 | 数 |
|---|---:|
| 原文行数 | 670（正文 502 行） |
| 机械候选 | 405（paren_gloss 274、title_quote 116、figure_ref 7、figure_caption 7、date_ago 1） |
| SPEC | 442 → 413 |
| 新建卡 | **413** |
| 类型分布 | 见 index.py 全库统计 |
| 主题 | 24 个 |
| 全库 | 5920 卡／406 主题／5865 归属／55 待定 |

## 2. 结构特点

- **章题 OCR 有错字**：原文首行「乌拉土」应为「乌拉圭」，年份作 `(1900)… 1939)`。按原文建卡，不改源文。
- **三个空的 `## 平面设计`（L82／L226／L526）**：ch30 没有；ch30 只有一个 `## 平面设计`（L97），内容由后续各节承担。主题 `ch30-05` 的 37 张卡按编目归在此节，basis 已写明此限制。
- **伪标题 `548 美术圈`（L448）**：前缀「548」是 OCR 页码残留，标题含汉字是真节，按 lost_headings 不改原文、不登记 demoted。主题 `ch30-20` 的 basis 写明此情况。
- **参考文献下的国别标题与正文同名**：L512 智利、L590 阿根廷、L640 哥伦比亚、L644 委内瑞拉、L655 乌拉圭，均与正文国节同名。按 `chapter::section` 键合并，但这些节下无卡，不影响主题。
- **`jose-batlle-y-ordonez`**：「·乌拉圭」节（L440—L447）只有 1 卡，进 `_pending.yml` thin_section 池。

## 3. 补源（29 张）

全部为跨章同实体译名分歧，未新建卡：`exposition-arts-decoratifs-1925`、`american-type-founders`、`morris-fuller-benton`、`jules-cheret`、`gazette-du-bon-ton`、`mauricio-amster`、`charles-loupot`、`oldsmobile`、`oakland`、`frigidaire`、`ernst-may`、`caras-y-caretas`、`manuel-mayol`、`la-prensa`、`erte`、`achille-mauzan`、`leopoldo-metlicovitz`、`gino-boccasile`、`hupmobile`、`attilio-rossi`、`campo-grafico`、`frederick-winslow-taylor`、`principles-of-scientific-management`、`ludwig-hohlwein`、`esquire`、`fantoches`、`michelin`、`paul-poiret`、`norman-rockwell`。

原中文名改动加国别限定（同名不同实体）：工作（乌拉圭）、南方（阿根廷）、世界（阿根廷）、世界（委内瑞拉）、美术圈（乌拉圭）、红旗（智利）、潘（哥伦比亚）、打印（哥伦比亚）、蜿蜒（智利）、至所有（智利）、美好年代（欧洲）、世纪（智利）、新法兰克福（德国）、我们（阿根廷）、现在（委内瑞拉）、三色（委内瑞拉）、星期六晚邮报（美国）、汉斯·迈耶（包豪斯）。

## 4. 引文

`check_spec ch30` 首轮 43 条 MISS，多为行号偏差（候选行号来自段落序号而非物理行）和 OCR 断字（「奥斯卡·王 尔德」式）。批量修正后归零，最终 413 条 `bad 0`。补源起点标记有一处 OCR 插空格（「意 大利画家」），缩短标记后通过。

## 5. 门禁

| 项 | 结果 |
|---|---|
| `check_card --all` | 5920 张，0 错 |
| `structure.py --check` | PASS，406 主题／5865 归属／55 待定 |
| `status.py --write` | 5920 张，一致 5507、差异 413（本章新增），已回写 |
| `build_explorer --check` | PASS |
| `index --check` | 4 个派生文件，0 过期 |
| `audit_graph` | 29 项通过，0 不通过 |
| `check_pipeline` | 0 错，证据 6325 行／陈述 12445 条／边 8 条 |
| `ledger --check` | 账本一致，2647 对象／5920 卡／待建 0 |
