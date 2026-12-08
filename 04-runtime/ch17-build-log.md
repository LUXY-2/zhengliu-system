# 第17章建卡执行记录（2026-12-07）

## 1. 范围

沿用第13—16章的流程，对 `02-sources/ch17-modern-design-west/ch17-modern-design-west.md`
（MinerU 导出，1211 行，正文 L1–L741，参考文献 L742 起）做语义判读后建卡。
本轮只做 ch17；ch18—ch36 未动。

## 2. 结果

| 项 | 数值 |
|---|---:|
| SPEC 提交条目 | 227 |
| admit（建卡数） | 222 |
| reject（判为不入库） | 464（含章节机械候选） |
| 主题 | 20 |
| 待定池新增 | 1 张（飞利浦） |

章内分布（按降级后归属节统计，合计 222）：商业艺术 36、欧洲汽车起源 32、德意志制造联盟 30、
装饰与纯艺术 16、适用性 16、科学的管理 15、早期美国汽车 12、意大利工业的发展 10、
伦敦地铁海报与排版 8、飞机 7、排版与印刷 6、意大利海报与排版 6、福特大规模生产 5、简介 5、
汽车设计其他改进 4、斯堪的纳维亚 4、插图 3、审美标准的缺乏 2、俄罗斯 2、广告商业艺术与印刷 2、
荷兰 1（入待定池）。

## 3. 处理要点

1. **跨章重名 4 项**：德意志制造联盟、亨利·凡·德·维尔德、约瑟夫·霍夫曼、奥托·艾克曼已有卡，本章不再建。
2. **跨章 slug 冲突 5 项**：`hermann-muthesius`（已有卡标题「赫曼·穆特修斯」）、`peter-behrens`（「皮特·伯恩斯」）、
   `j-c-leyendecker`（「J.C.莱恩德克」）、`richard-riemerschmid`（「理查德·瑞莫施密特」）、
   `richard-trevithick`（「理查德·特里维西克」）。同一对象不同译名，`bulk_chapter.py` 以 slug 判重会覆盖老卡，
   故按第13章先例从 SPEC 删除。**遗留**：这 5 张老卡缺本章证据（贝伦斯的 AEG 艺术总监、穆特修斯的制造联盟领导角色等），
   需另做一次「补证据行」而不是重复建卡。
3. **伪标题降级 5 条**（均登记进 `01-domain/plate-headings.yml` 的 `demoted`，并写明归回节与牵连卡）：
   - L326 `Dredolino et Dinko`（德文小说残页）→ 商业艺术，13 卡；
   - L424 `SKEGNESS`（海报页标题）→ 伦敦地铁、海报和排版，4 卡；
   - L445 `ABCDEFGHIJ…`（铁路体字符样本）→ 伦敦地铁、海报和排版，4 卡；
   - L508 `MASSIMO D'AZEGLIO…`（威尼斯字体样张）→ 海报与排版，5 卡；
   - L701 `Pallet`（美国字体样张）→ 排版与印刷，3 卡。
   降级后「伦敦地铁、海报和排版」8 卡、「海报与排版」6 卡各够门槛，补建 ch17-19、ch17-20 两个主题。
4. **薄节**：荷兰节只有飞利浦 1 卡，登记进 `thin_section`，不立主题。
5. **工具修正**：`scripts/auto_topics.py` 原有编号 bug——用「已生成数 + 1」当 topic id，
   补铺新节时编号撞上老文件即 `skip existing` 静默跳过。改为按 `section` 判重、编号取本章最大已用值递增。
   该 bug 对 ch18—ch36 同样有效，已一并修掉。
6. **研究问题**：20 个主题全部按节原文重写成机制性问题，占位问句清零。
7. **状态派生**：`bulk_chapter.py` 写卡时落 `evidence_status: unverified`，与 `status.py` 的派生值
   `source_backed` 不一致（全库 994 张差异）。按既有流程补跑 `python scripts/status.py --write`、
   `python scripts/index.py`，再重建图谱页。后续每章建卡后都要走这三步。

## 4. 门禁

- `python scripts/check_card.py --all`：1690 张，0 项错误。
- `python scripts/check_pipeline.py`：六类 0 项，证据 1955 行 / 陈述 3845 条 / 边 8 条。
- `python scripts/structure.py --check`：PASS（183 主题 / 1658 归属 / 32 待定）。
- `python scripts/build_explorer.py --check`：PASS。
- `python scripts/audit_graph.py`：PASS，relations 8 条、端点缺失 0。
- `python scripts/index.py --check`：4 个派生文件最新。
- `python tests/run_tests.py`：**全部通过**（60 项 PASS，exit 0，耗时约 7 分钟）。
- `python scripts/coverage_audit.py`：环境缺 PyMuPDF，报「无法核对」，与本轮改动无关。

## 5. 已知遗留

- ch18—ch36 共 19 章尚未建卡。
- 上述 5 张同对象老卡缺本章证据，需补 `sources` 行而非新建卡。
- `auto_topics.py` 与 `intake/*.sections.json` 的分节口径仍未读 `plate-headings.yml`，
  伪标题降级后要靠人工补建主题；长章容易漏节。
