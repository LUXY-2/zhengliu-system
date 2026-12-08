---
topic_id: cave-and-rock-art
question: 洞穴岩画是怎样被发现的，又凭什么被断代到旧石器时代？
section: 洞穴和岩石绘画
status: provisional
basis: 成员的证据行多数落在原文「洞穴和岩石绘画」节（L112–L121）
overrides:
  - ku: sahara
    to: 洞穴和岩石绘画
    from: 文献综述
    line: L126
    reason: >-
      原文 L126 属「文献综述」节，但该段是错接的（见 transcription-gaps.yml 的 moved 记录）：
      「欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原……」内容讲的是岩画，
      行号在综述节、内容属绘画节。按行号会归错，故 override，理由指到具体行号。
  - ku: tassili-n-ajjer
    to: 洞穴和岩石绘画
    from: 文献综述
    line: L126
    reason: >-
      与 sahara 同段同源。阿杰尔高原的岩画与拉斯科、阿尔塔米拉属同一叙述序列，
      只因错接段落落在综述节才被行号判到别处。
---

# 洞穴岩画：发现与断代

这一簇有三个能各自回答的问题，合起来是一个：**岩画凭什么进历史**。

- **发现**：`altamira`、`lascaux`、`pech-merle`、`font-de-gaume`、`el-castillo`、
  `auditorium-cave` 各自对应一处遗址与一次发现；
- **断代**：`vallon-pont-d-arc` 与 `lascaux` 的 `historical_context` 给出
  「公元前 40000—10000 年」这条区间；
- **解释**：`lascaux-cave-paintings` 是唯一带诠释争议的作品卡；
- **超出欧洲**：`arnhem-land`、`olary` 把范围拉到澳洲，`sahara`、`tassili-n-ajjer`
  拉到北非——**这两张是 override 进来的，不是按行号归的**。

## 成员

<!-- members:auto -->

| ku | 名称 | 类型 | 证据行 | 本卡证据分布 |
|---|---|---|---:|---|
| altamira | 阿尔塔米拉 | place | 6 | 洞穴和岩石绘画 6 |
| arnhem-land | 阿纳姆地 | place | 8 | 洞穴和岩石绘画 8 |
| auditorium-cave | 中央邦礼堂洞穴 | place | 7 | 洞穴和岩石绘画 7 |
| el-castillo | 卡斯蒂约 | place | 6 | 洞穴和岩石绘画 6 |
| font-de-gaume | 哥姆洞穴 | place | 4 | 洞穴和岩石绘画 4 |
| lascaux | 拉斯科 | place | 6 | 洞穴和岩石绘画 6 |
| lascaux-cave-paintings | 拉斯科洞窟壁画 | work | 9 | 洞穴和岩石绘画 8；文献综述 1 |
| olary | 欧莱里 | place | 7 | 洞穴和岩石绘画 7 |
| pech-merle | 佩什摩尔 | place | 5 | 洞穴和岩石绘画 5 |
| sahara | 撒哈拉沙漠 | place | 7 | 文献综述 7 |
| tassili-n-ajjer | 阿杰尔高原 | place | 6 | 文献综述 6 |
| vallon-pont-d-arc | 瓦隆蓬达尔克 | place | 8 | 洞穴和岩石绘画 8 |

<!-- /members:auto -->

## 为什么这一簇值得先立

它是全库唯一「同一个地方有两张卡」的地方：`lascaux`（地点）与
`lascaux-cave-paintings`（作品），由 `located_in` / `contains` 一对谓词相连。
主题层在这里第一次不是把卡堆在一起，而是**给一组已经互连的卡一个共同问题**。

## 两处 override 的代价

`sahara` 与 `tassili-n-ajjer` 是本章唯一两张靠人工判断改归属的卡。若不 override，
它们会落进「文献综述」主题，与四部通史著作并列——那是明显的错位。
代价是：这一簇的成员不能纯靠脚本重算得出，必须读 override 理由。
门禁为此要求每条 override 都指到行号，否则红。
