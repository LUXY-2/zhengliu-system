# 结构层（L8）：KU → Topic → Theme → Dimension → Domain

这一层不是分类，是**把卡串成可读的知识**。分类管「这是什么」，结构管「这些放在一起在问什么」。

## 现在的样子

| 层 | 状态 | 存哪 |
|---|---|---|
| Topic 主题 | **5 个，provisional** | `topics/*.md` |
| Theme 主题群 | 休眠 | `themes/_dormant.yml` |
| Dimension 分析维度 | 休眠 | `dimensions/_dormant.yml` |
| Domain 领域 | 休眠 | `domains/_dormant.yml` |

休眠的三层不是没做：每份 `_dormant.yml` 都写了「为什么现在不能醒」和「什么条件下醒」。
空目录才算没做——它会让台账变绿而实际为假，所以契约里明令禁止。

## 主题怎么归的

**证据行落在原文哪一节，就归哪一节。** 每张卡的证据表里都记着 `source_span`（L116 这种行号），
脚本把这些行号对到原文的分节区间上，取行数最多的那一节。规则在
`01-domain/structure-policy.yml` 的 `membership`。

这条依据的强度要看清：它**可复核**（谁都能拿行号去原文核），但它是**编目推断**，
不是手册说的「语义涌现」。所以 5 个主题的 `status` 都是 `provisional`。

## 人写什么，机器写什么

| 内容 | 谁写 |
|---|---|
| 主题的研究问题 | 人（`question` 字段） |
| 主题的 overrides（改归属及理由） | 人 |
| 成员的名单与证据分布表 | 机器（`<!-- members:auto -->` 区） |
| `_index.json`、`04-runtime/structure-map.md` | 机器 |

成员表在标记之间，**手改会被 `--check` 抓出来**。要改归属，改 overrides，不要改表。

## 命令

```bash
python scripts/structure.py            # 重算并写回成员表 / _index.json / 结构图
python scripts/structure.py --check    # 只核验（门禁用这个）
python scripts/structure.py --list     # 看每节归属明细
```

## 两处 override 的来历

`sahara` 与 `tassili-n-ajjer` 的证据行在 L126，按行号属「文献综述」节，但该段是**错接**的
（见 `01-domain/transcription-gaps.yml` 的 moved 记录）：内容讲岩画，行号落综述。
所以改归「洞穴和岩石绘画」，理由写进 `topics/cave-and-rock-art.md` 的 overrides，
必须指到行号，否则门禁红。

## 什么时候该回来改这一层

1. 出现跨节合流的候选——例如「技术复杂度」同时要 T3 与 T4 的卡，说明分节已经不够用；
2. 第二个来源入库，能做跨来源的主题比对；
3. 手册给出 Topic / Theme 的判定细则。

改的时候只改 `topics/*.md` 的问题与 overrides，成员让脚本重算。契约 §1 写着这一层的定位与改法。
