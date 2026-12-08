# 第30章 待补来源、命名存疑与未建卡清单

建章日期 2026-12-08。本章 413 张新卡、29 张已有卡补来源；以下是本章提到但没有落成「第二来源」、没有建卡，或卡片命名本身需要区分的对象。

## 一、已有卡命名与同名异实体（18 条，均已改名限定）

本章与既有卡撞中文名时，先按 `name_en` 与原文语境判定是否为同一实体。判为同一实体的补来源，判为不同实体的保留新卡并加限定语。以下 18 条属于后者：

工作（乌拉圭）、南方（阿根廷）、世界（阿根廷）、世界（委内瑞拉）、美术圈（乌拉圭）、红旗（智利）、潘（哥伦比亚）、打印（哥伦比亚）、蜿蜒（智利）、至所有（智利）、美好年代（欧洲）、世纪（智利）、新法兰克福（德国）、我们（阿根廷）、现在（委内瑞拉）、三色（委内瑞拉）、星期六晚邮报（美国）、汉斯·迈耶（包豪斯）。

这些卡的别名互指尚未补齐。后续若做实体合并或别名索引，须先按本表逐条核对，不能只按中文名合并。

## 二、已补第二来源的同一实体（29 条）

本章对下列对象提供独立事实增量，因此只补来源、不另建卡：`exposition-arts-decoratifs-1925`、`american-type-founders`、`morris-fuller-benton`、`jules-cheret`、`gazette-du-bon-ton`、`mauricio-amster`、`charles-loupot`、`oldsmobile`、`oakland`、`frigidaire`、`ernst-may`、`caras-y-caretas`、`manuel-mayol`、`la-prensa`、`erte`、`achille-mauzan`、`leopoldo-metlicovitz`、`gino-boccasile`、`hupmobile`、`attilio-rossi`、`campo-grafico`、`frederick-winslow-taylor`、`principles-of-scientific-management`、`ludwig-hohlwein`、`esquire`、`fantoches`、`michelin`、`paul-poiret`、`norman-rockwell`。

补源 SPEC 为 `scripts/specs/ch30_sources.py`。`add_chapter_source.py` 在 frontmatter 首行插入空行的缺陷本章再次复现，29/29 全部命中，已按字节去掉。

## 三、未建卡、未补源的判定口径

机械候选共 405 条，其中 190 条按 `reject` 处理。判定口径有三种：图号引用与图注说明不单独建卡；相对年代表述不是命名对象；括注指称或书名号文献若只有背景提及、没有独立事实增量，则不补来源，以免稀释证据表信噪比。

本章没有把「一句带过」的跨章对象补成第二来源；若后续章节将其中某个对象写成主体，应从那一章补，而不是回灌本章。

## 四、原文存疑（4 处）

1. 章题 OCR 作「乌拉土」，应为「乌拉圭」；年份括号作 `(1900)… 1939)`。按原文建卡，不改源文。
2. L448「548 美术圈」的「548」是页码残留，标题本身是真节，未登记 `demoted`。
3. 参考文献下的国别标题与正文国节同名，章节主题按 `chapter::section` 键合并，未因此新建主题。
4. `jose-batlle-y-ordonez` 所在「·乌拉圭」节只有 1 卡，已进 `_pending.yml` 的 `thin_section` 池，等本节出现第二张卡再立主题。
