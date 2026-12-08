# 知识图谱内容核对（2026-12-03；2026-12-04 按新分节复跑）

> 对象：`06-viz/knowledge-graph.html`（默认力导向，可切分层树）
> 方法：`scripts/audit_graph.py` 绕开 `build_explorer.py`，从 `03-knowledge` 源文件重算一遍，再与页面内联数据逐项比对。
> 结论：**数据层 29 项全通过；页面层发现 4 处缺陷，已修并重建。**
> 2026-12-04：63 条图版伪标题登记为不切节（`01-domain/plate-headings.yml`）后重算，
> 归属 656 → 665、待定 38 → 29，本报告数字已按复跑结果更新。

## 一、数据层核对

独立重算的口径：卡片取 `units/**/*.md` 的 frontmatter，主题取 `structure/topics/*.md` 的 `members:auto` 表，关系取 `relations.json`，待定取 `_pending.yml`。

| 项 | 库 | 页面 | 结果 |
|---|---:|---:|---|
| 知识元（卡） | 694 | 694 | 一致，集合相同 |
| 研究主题 | 105 | 105 | 一致，集合相同 |
| 章 | 12 | 12 | 一致 |
| 正式关系（语义边） | 8 | 8 | 三元组逐条相同 |
| 主归属（主题→卡） | 665 | 665 | 边集合完全相同 |
| 待定池 | 29 | 29 | 条目相同：15 `thin_section` + 14 `topic_missing` |
| 孤卡 | 29 | 29 | 与待定池是同一批卡，无第二类孤岛 |
| 类型 | 8 类 | 8 类 | 一致 |

其他一致性检查：

- 节点 ID 无重复；8 条语义边与 665 条归属边的两端都能在节点表里找到，无悬空边。
- 卡片标题、类型、章号与源文件逐张相同（694/694）。
- 主题的研究问题、分节名、所属章与源文件逐条相同（105/105）；主题成员列表与 `members:auto` 表逐条相同。
- 一卡多主题：0 张；同章同名分节：0 组；零成员主题：0 个；成员表指向不存在的卡：0 条。
- 各章卡片数合计 694，各章主题数合计 105；`stats` 六项与重算值全部相同；页头统计取自 `stats`，非写死。
- 待定池 29 张卡确实都没有主题，且节点上都打了 `pending` 标记与说明；未挂主题的卡集合与池内集合完全相等。

## 二、语义边明细

`relations.json` 共 8 条，驳回 0 条，端点缺失 0 条：7 条 `supported`、1 条 `pending`。

| 主语 → 宾语 | 谓词 | 判读 |
|---|---|---|
| christian-jurgensen-thomsen → three-age-system | proposes | supported |
| christopher-stringer → out-of-africa | proposes | supported |
| daniel-wilson → three-age-system | applies | supported |
| erlitou-and-formation-of-chinese-civilization → sarah-allan | authored_by | supported |
| holmgaard-bow → composite-tool | exemplifies | supported |
| lascaux-cave-paintings → lascaux | located_in | supported |
| louis-leakey → olduvai-gorge | discovered_at | supported |
| tassili-n-ajjer → sahara | part_of | **pending** |

8 条谓词均已在 `01-domain/predicates.yml`（`predicate_version: 0.3`）注册并启用，含 2026-12-02 因第二章入库而启用的 `authored_by`。

## 三、页面层缺陷与修复

| # | 缺陷 | 影响 | 修复 |
|---|---|---|---|
| 1 | 主题面板读 `t.basis`，节点字段实际叫 `summary` | 105 个主题的「立题依据」全部显示「（未填）」 | 改读 `summary`，已显示原文依据 |
| 2 | 力导向视图的正式关系只画曲线，无箭头、无谓词 | 方向与关系类型不可见；`pending` 与 `supported` 同形 | 加箭头（落在目标节点外缘）；`pending` 改蓝色虚线 + 浅色箭头；图例增「待定判读」；面板增「图中正式关系」（谓词、方向、判读、依据）；空面板口径改为 7 条已核 / 1 条待定 |
| 3 | 全库视图 22 个主题共用 7 个重复标签 | 「简介」×8、「文献综述」×4 等无法区分 | 重复标签在全库视图补章号（如「简介·3」）；实现时发现力导向节点不带 `chapter` 字段，改由 `topicById` 反查，否则会出现「简介·」空号 |
| 4 | 单主题视图主题名被 14 字硬截 | 长主题名看不全 | 单主题视图放宽到 40 字；其余视图 14→16 字；画布上不再画谓词文字，避免压住节点 |

## 四、已知限制（未改，供判断）

- 主题状态全部为 `provisional`（105/105），图上徽标如实显示。
- 14 张卡没有 `evidence_status`，页面显示 `unverified`；这是库里的实际情况，不是图的问题。
- 类型分布：person 220、term 134、institution 93、publication 91、place 67、work 67、procedure 13、event 9；`concept` 与 `period` 两类登记了名字但没有卡。
- 章视图内有主题因标签避让不画名字（首屏可见的名字少于主题数），悬停、点击或下钻仍可看到全名；这是避让策略的取舍，不是数据缺失。
- 卡片深链需带前缀：`?id=cd:<卡 id>`（裸卡 id 不生效）。

## 五、复跑

```bash
python scripts/build_explorer.py           # 重建页面
python scripts/build_explorer.py --check   # 产物是否与库一致
python scripts/audit_graph.py              # 独立核对（29 项，退 1 表示有差异）
```
