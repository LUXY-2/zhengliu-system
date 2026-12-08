复现根（replica）——你可以随便写，写坏了也不影响主库
=====================================================

这个目录是从冻结基线里剥出来的干净起点：
  · 01-domain / 02-sources / scripts / tests / intake 齐全，是规矩与材料
  · 03-knowledge/units/*/  全部为空（8 个类型目录）
  · 03-knowledge/evidence/ 全部为空
  · 没有 ledger.yml / _index.json / relations.json / graph.* —— 那是产物，不是输入

启动顺序（第一次进来必须先做这三步）：
  python scripts/ledger.py          # 从 intake/ch01.cases.jsonl 重建 79 对象台账
  python scripts/index.py           # 建立空索引，之后每建完一批都要重跑
  python scripts/batch.py --check   # 此时应显示 42 个待建、0 已建

写在哪：
  卡片     03-knowledge/units/<类型复数>/<slug>.md
  证据表   03-knowledge/evidence/<类型复数>/<slug>.md
  判读     03-knowledge/evidence/<类型复数>/<slug>.review.yml / .claims.jsonl / .bundles.yml

绝对不要做的三件事：
  1. 不要往 ../tree/ 写任何东西（那是冻结基线，只读，改了 verify 会报错）
  2. 不要往绝对路径 D:/WorkBuddy1/2026-11-30-17-05-29/my-agent/ 写任何东西
  3. 不要为了让 pipeline_check 的数字好看而伪造物证文件（graph.html / _index.json 等）

你交回的是：逐卡状态表 + 与基线 tree/ 的逐文件差异清单 + 你判为错误的条目及依据。
