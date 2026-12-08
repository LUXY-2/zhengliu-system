#!/usr/bin/env python3
"""第3章语义判定表生成器（Agent 语义判断的机器可读落档）。

分工：本文件写 name/expect/role/verdict/引文/note；脚本补 features（按 expect 推导）
并做引文逐字校验。产出 ch03.verdicts.yml，之后照常走 verdicts.py --check-quotes。
"""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "02-sources/ch03-classical-byzantine/ch03-classical-byzantine.md"
OUT = ROOT / "03-knowledge/intake/ch03.verdicts.yml"
LINES = SRC.read_text(encoding="utf-8").splitlines()

F = {
    "term": {"word_identity": True},
    "procedure": {"repeatable_operation": True},
    "event": {"one_time_occurrence": True},
    "person": {"single_natural_person": True},
    "institution": {"collective": True, "charter_or_office_based": True},
    "place": {"geographic_entity": True},
    "publication": {"text_form": True, "bibliographic_identity": True},
    "work": {"made_artifact": True},
    "artifact_type": {"artifact_class": True},
    "archaeological_culture": {"archaeological_assemblage": True},
    "species": {"species_or_population": True},
}

E: list[dict] = []


def add(name, expect, role, verdict, quotes, note, feats=None):
    """quotes: [(line, substring), ...]"""
    for ln, q in quotes:
        if q not in LINES[ln - 1]:
            raise SystemExit(f"[引文不命中] {name} L{ln}: {q}")
    feats = dict(F[expect.split(":", 1)[1]]) if feats is None else feats
    E.append({
        "name": name, "expect": expect, "role": role, "verdict": verdict,
        "features": feats,
        "evidence": [{"line_start": ln, "line_end": ln, "quote": q} for ln, q in quotes],
        "note": note,
    })


# ══════ 缺口：考古学文化 ══════
add("哈尔斯塔特文化", "gap:archaeological_culture", "subject", "pending",
    [(154, "哈尔斯塔特文化中青铜、铁及金制品以青铜容器、头盔、盾牌及马饰为特点")],
    "有命名遗址、年代与器物组合，8 类无位。归 gap.archaeological_culture。")
add("拉坦诺文化", "gap:archaeological_culture", "subject", "pending",
    [(156, "它在公元前450年到公元1世纪间得到了蓬勃发展，之后被罗马帝国征服")],
    "有年代、地域分布与金属器组合。归 gap。")
add("欧洲铁器时代", "gap:archaeological_culture", "subject", "pending",
    [(154, "他们把欧洲铁器时代划分为前罗马时期和罗马时期")],
    "分期＋器物组合（前罗马／罗马两期），归 gap。")
add("罗马铁器时代", "gap:archaeological_culture", "subject", "pending",
    [(158, "罗马铁器时代特指斯堪的纳维亚半岛、德国北部及荷兰")],
    "有地域、时段与器物风格，归 gap。")
add("日耳曼铁器时代", "gap:archaeological_culture", "subject", "pending",
    [(160, "罗马铁器时代之后是日耳曼铁器时代，亦被称为欧洲民族大迁徙时期")],
    "有承继时序与族群，归 gap。")

# ══════ 缺口：器类 ══════
for nm, ln, q, nt in [
    ("双耳瓶", 26, "双耳瓶是一个带有凸起把手的大体量圆形贮存容器", "有器类定义，非单件。"),
    ("大酒壶", 26, "大酒壶是一个像水壶一样的容器，底部为圆形，瓶颈处较薄且有壶口", "有器类定义。"),
    ("基里克斯", 26, "基里克斯（kylix）是一种颈短面宽的水杯", "有器类定义；图3.01 是单件实例，另建卡。"),
    ("克里斯莫斯椅", 43, "比如同女性相关的克里斯莫斯椅（kismos）或者轻便座椅", "椅类形制，非单件。"),
    ("X型折叠椅", 57, "X型折叠椅同埃及早期的椅子具有相似之处", "器类，第2章另有单件折叠椅卡。"),
    ("克尔利斯椅", 101, "如地方法官使用的克尔利斯椅（sella curulis），这种X型折叠椅类似于埃及人和希腊人此前的设计", "有职官关联与形制。"),
    ("直轮水磨", 93, "直轮水磨开始在罗马帝国被广泛应用", "机器器类，有年代与用途。"),
    ("螺旋压榨机", 59, "希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来", "装置器类，另记压榨工序。"),
    ("风轮", 59, "能够带动机械部件运转的风轮（风力驱动设备的雏形）", "装置器类。"),
    ("投石器", 73, "这些设备包括能显著提高弓的投掷能力的投石器", "攻城器类。"),
    ("龟盾攻城车", 73, "以轮子驱动攻击要塞城墙的龟盾攻城车", "攻城器类，有结构描述。"),
    ("攻城槌", 73, "即一种通过绳索悬挂在木框上的大型木桩", "攻城器类，有构造。"),
    ("床弩炮", 97, "包括一种射击远程目标的投射工具床弩炮（ballista）", "投射器类。"),
    ("轻弩炮", 97, "一类由马车驱动的可移动火炮，轻弩炮（carroballista）", "投射器类。"),
    ("蝎式弩", 97, "蝎式弩（scorpio），是一种小型类似弹弓的武器", "投射器类，可单人操作。"),
    ("基础机械装置（齿轮、螺丝、杠杆）", 59, "他们制造了如齿轮、螺丝及杠杆等基础机械装置", "三种机械器类合记，原文同句列举。"),
    ("阿基米德机械模型（杠杆秤、滑轮组、蜗杆）", 59, "创造出如杠杆秤、滑轮组以及可以使齿轮通过螺纹和轮齿之间作用移动的蜗杆等模型", "三种模型合记，原文同句。"),
]:
    add(nm, "gap:artifact_type", "subject", "pending", [(ln, q)], nt)

# ══════ 术语 ══════
TERMS = [
    ("banausoi", 6, "希腊人把他们称为“banausoi”（意，手工匠人），或者以一项技能为生的体力劳动者", "希腊对手工艺人的统称，有释义与阶层指向。"),
    ("器物制造者", 10, "即身处这一阶层中的各种行业手艺人共享了同一个社会身份——器物制造者（makers of things）", "原文明确定义为共享社会身份。"),
    ("音标字母", 79, "希腊文化依赖于音标字母，它包括同代表音节或单词结合起来的音标", "有构成定义。"),
    ("安色尔字体", 81, "被称为安色尔字体（uncials）的圆形文字", "有字形特征与年代。"),
    ("罗马法律体系", 16, "罗马法律体系是市场经济发展的主要组成部分，因为它为罗马帝国国内经济活动提供了统一且清晰的框架", "作为制度概念有功能定义。"),
    ("罗马字母", 124, "罗马字母曾被称为库迈字母（Cumaean），这是从一种西方样式——希腊文字系统发展而来", "有来源、演变与别名，另取 L148 补演变。"),
    ("方形大写字体", 150, "方形大写字体（capitalis quadrata）及简写大写字体", "两种简略字体的定义句，各自的用途见同段。"),
    ("简写大写字体", 150, "简写大写字体（capitalis rustica，图3.07）", "有字形名称与图版。"),
    ("王室碑文", 150, "在公元1世纪到公元3世纪期间，王室碑文在整个罗马帝国兴起", "有年代与公开声明功能的陈述。"),
    ("罗马标识", 114, "但商人开始把这些图形当作象征性标志用来传达商店、酒馆抑或整个商贸系统的特点", "有符号系统定义与功能。"),
    ("罗马海报 libelli", 120, "被称为 libelli 的罗马海报用于宣传在售地产、公布潜逃债务人及招领失物", "有名称、载体与三类用途。"),
    ("造字师", 122, "负责文字排布的人员被称为“造字师”（ordinator）", "有职业定义与分工。"),
    ("星月标志", 168, "但拜占庭选择将星星和新月作为标志。该市徽拥有很长的历史，可追溯至苏美尔时期", "有图形、归属与历史。"),
    ("欧洲民族大迁徙时期", 160, "这一时期持久的战事从罗马衰落起绵延到大约公元800年", "有起止时间与参与者。"),
    ("中世纪", 160, "中世纪时期对历史学家来说是从罗马衰落开始持续至公元1000年左右", "有分期定义。"),
]
for nm, ln, q, nt in TERMS:
    qs = [(ln, q)]
    if nm == "罗马字母":
        qs.append((148, "在中世纪时又添加了三个字母，而这26个字母构成了现今的罗马字母表"))
    add(nm, "type:term", "subject", "admit", qs, nt)

# ══════ 作品 ══════
WORKS = [
    ("执矛人", 10, "波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）", "有设计者、比例特征。"),
    ("阿玛西斯基里克斯杯", 34, "希腊雅典赤陶基里克斯（水杯），杯面显示一个马厩的场景", "图3.01 单件，另取图注作者与年代。"),
    ("赫格索石碑克里斯莫斯椅浮雕", 53, "赫格索（Hegeso）石碑上的克里斯莫斯椅浮雕，约公元前420年", "图3.02 单件浮雕，有年代。"),
    ("克罗斯比·加勒特头盔", 95, "克罗斯比·加勒特头盔（Crosby Garret Helmet）是这些装备中的最佳典范", "青铜阅兵头盔，有面甲与象征。"),
    ("波特兰花瓶", 103, "公元前1世纪的波特兰花瓶（Portland Vase）就是很好的例子", "有年代、材料与图像。"),
    ("汽转球", 67, "汽转球，最初由希罗（亚历山大）设计，1 世纪", "图3.03 单件，另取 L59 构造。"),
    ("古讷斯楚普大锅", 156, "拉坦诺文化后期的金属制品古讷斯楚普大锅（Gundestrip Cauldron），这件银制器皿出土于丹麦希默兰半岛", "有材料、出土地与浮雕面板。"),
    ("维吉尔梵蒂冈抄本简写大写字体", 141, "维吉尔梵蒂冈抄本上的简写大写字体，约 400 年", "图3.07 写本实例，有年代。"),
]
for nm, ln, q, nt in WORKS:
    qs = [(ln, q)]
    if nm == "阿玛西斯基里克斯杯":
        qs.append((34, "作者为画家阿玛西斯（Amasis）"))
    if nm == "汽转球":
        qs.append((59, "后者包括带有底部热源的蓄水池和两喷嘴旋转球上作为旋转节点的直管"))
    add(nm, "type:work", "subject", "admit", qs, nt)

# ══════ 人物 ══════
PERSONS = [
    ("柏拉图", 8, "柏拉图在其哲学论著《理想国》中提及体力劳动者时说，正如手工劳作压垮了他们的身体，呆板的生活同时摧毁了他们的思想", "有明确观点归属。"),
    ("波留克列特斯", 10, "波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）", "有作品归属与设计特征。"),
    ("普鲁塔克", 18, "罗马年代史编撰者普鲁塔克（Plutarch）曾写道，一个有天分的年轻人不会渴望成为一个伟大的艺术家", "有身份与观点归属。"),
    ("埃克塞基亚斯", 26, "埃克塞基亚斯（Exekias）既是陶艺家也是画家", "有双重职业身份。"),
    ("菲隆", 59, "拜占庭的菲隆（Philon，约公元前280—公元前220年）是其中最为著名的发明家", "有年代、身份与著作，另取 L170。"),
    ("特西比乌斯", 59, "亚历山大的特西比乌斯（Ctesibius，公元前285—公元前222年）撰写了第一本关于压缩空气的论著，并制造了第一台气泵", "有著述与器械发明。"),
    ("阿基米德", 59, "阿基米德（Archimedes，公元前287—公元前212年），最初作为数学家被人熟知", "有年代、身份与机械模型。"),
    ("希罗", 59, "亚历山大的希罗（Hero，约10-70年）是重要的理论家及多产的实验者", "有年代、身份与论著。"),
    ("亚当·卢卡斯", 93, "正如亚当·卢卡斯（Adam Lucas）提到的，2世纪前半叶，直轮水磨开始在罗马帝国被广泛应用", "原文引用其技术史判断。"),
    ("拜占斯", 166, "他们以希腊国王“拜占斯”（Byzas）之名为其命名", "有命名归属。"),
    ("康斯坦丁大帝", 166, "康斯坦丁于330年在这里重建皇宫", "有年代与行为。"),
]
for nm, ln, q, nt in PERSONS:
    qs = [(ln, q)]
    if nm == "菲隆":
        qs.append((170, "编撰了大型力学著作《力学纲要》（Mechanike Syntaxis）"))
    add(nm, "type:person", "subject", "admit", qs, nt)

# ══════ 地点 ══════
PLACES = [
    ("希腊", 6, "大约在公元前8世纪到公元5世纪这段时间内，希腊和罗马经历了兴盛和衰亡", "全章论述对象，另取 L12 发明观。"),
    ("罗马", 14, "到公元前6世纪，首都罗马已经成为活跃的贸易和运输中心", "有城市职能与扩张史。"),
    ("帕特农神庙", 45, "这种关注也体现在对帕特农神庙的设计上（彩图5）", "建筑按 place，另取 L10。"),
    ("赫库兰尼姆", 116, "赫库兰尼姆（Herculaneum）古城和庞贝（Pompeii）古城的废墟中发现了一些标识", "有出土标识。"),
    ("庞贝", 120, "在庞贝废墟中的房屋和商店墙壁上也发现了类似公告", "有出土公告，另取 L116。"),
    ("哈尔斯塔特遗址", 154, "尤其是在奥地利的上奥地利州哈尔斯塔特（Hallstatt）遗址中，这里的铁剑和匕首是死者的陪葬品", "有出土器物。"),
    ("拜占庭", 166, "公元前667年，希腊殖民者发现了后来作为拜占庭帝国首都的城市", "有建城、更名与地理。"),
]
for nm, ln, q, nt in PLACES:
    qs = [(ln, q)]
    if nm == "希腊":
        qs.append((12, "或许是希腊人最早认识到在理解社会运转的过程中有必要对艺术和科技进行阐释"))
    if nm == "帕特农神庙":
        qs.append((10, "例如波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）或者帕特农神庙（Parthenon）"))
    if nm == "庞贝":
        qs.append((116, "赫库兰尼姆（Herculaneum）古城和庞贝（Pompeii）古城的废墟中发现了一些标识"))
    add(nm, "type:place", "subject", "admit", qs, nt)

# ══════ 工序 ══════
add("罗马金属模具铸造", "type:procedure", "subject", "admit",
    [(99, "金属工匠的其中一项工作内容便是塑模，然后再制出模具。铸造后的金属器件还需经过车床反转及切割")],
    "有输入、步骤与产出。")
add("罗马玻璃切削", "type:procedure", "subject", "admit",
    [(103, "罗马人还精通玻璃切削，将玻璃表层制成浮雕图形")],
    "有操作与产出，波特兰花瓶为例。")
add("螺旋压榨工艺", "type:procedure", "subject", "admit",
    [(59, "希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来，以及从葡萄中萃取红酒")],
    "有输入（橄榄／葡萄）、装置与产出。")

# ══════ 事件 ══════
add("维苏威火山爆发", "type:event", "subject", "admit",
    [(120, "公元 79 年维苏威火山（Mt. Vesuvius）爆发，庞贝一片狼藉")],
    "有年代、地点与后果。")
add("罗马陷落", "type:event", "subject", "admit",
    [(20, "直至公元476年罗马陷落，德国侵略者废黜罗慕路斯·奥古斯都（Romulus Augustus）大帝")],
    "有年代与参与者。")

# ══════ 出版物（文献综述 + 书目栏） ══════
PUBS = [
    ("广告通史", 178, "亨利·桑普森（Henry Sampson）《广告通史》（A History of Advertising from Earliest Times）一书，这本书于19世纪出版并于1974年再次印刷", 242, "Sampson, Henry. A History of Advertising from Earliest Times. London: Chatto and Windus, 1874"),
    ("机器、力量及古代经济", 178, "安德鲁·威尔森（Andrew Wilson）《罗马研究期刊92(2002)》（Journal of Roman Studies）中关于罗马战争装备的文章“机器、力量及古代经济”", 252, "Wilson, Andrew, “Machines, Power and the Ancient Economy,” Journal of Roman Studies 92 (2002)."),
    ("希腊古典时期贸易和工业", 178, "R.J.霍伯（R.J.Hopper）的《希腊古典时期贸易和工业》（Trade and Industry in Classical Greece and Alison Burford）", 214, "Hopper, R. J. Trade and Industry in Classical Greece. London: Thames and Hudson, 1979."),
    ("希腊和罗马社会中的手工艺人", 178, "埃立森·伯福德（Alison Burford）的《希腊和罗马社会中的手工艺人》（Craftsmen in Greek and Roman Society）", 190, "Burford, Alison. Craftsmen in Greek and Roman Society. Ithaca, NY: Cornell University Press, 1972."),
    ("工程社会史", 178, "W.H.G.阿米蒂奇（W.H.G. Armytage）的《工程社会史》（A Social History of Engineering）", 184, "Armytage, W. H. G. A Social History of Engineering. Cambridge, MA: MIT Press, 1961."),
    ("人类及制造者：科技及工程史", 178, "R.J.福布斯（R.J. Forbes）的《人类及制造者：科技及工程史》（Man the Maker: A History of Technology and Engineering）", 196, "Forbes, R. J. Man the Maker: A History of Technology and Engineering."),
    ("科技：世界史", 178, "丹尼尔·黑德里克（Daniel Headrick）的《科技：世界史》（Technology: A World History）", 202, "Headrick, Daniel R. Technology: A World History."),
    ("科技与西方文明", 178, "梅尔文·克兰兹伯格（Melvin Kranzberg）和卡罗尔·W.珀塞尔（Carroll W. Pursell Jr.）的《科技与西方文明》卷一", 220, "Kranzberg, Melvin and Carroll W. Pursell Jr., eds. Technology and Western Civilization, Vol. 1."),
    ("世界文明中的科技和精巧的迷宫", 178, "阿诺德·佩西（Arnold Pacey）的《世界文明中的科技和精巧的迷宫：科技发展过程中的观念和理想主义》", 238, "Pacey, Arnold. Technology in World Civilization. Cambridge, MA: MIT Press, 1990."),
]
for nm, l1, q1, l2, q2 in PUBS:
    add(nm, "type:publication", "subject", "admit", [(l1, q1), (l2, q2)],
        "文献综述段给出用途，书目栏给出作者／题名／出版者／年份，书目身份齐全。")

# ══════ pending：无完整书目身份的著作 ══════
for nm, ln, q, nt in [
    ("理想国", 8, "柏拉图在其哲学论著《理想国》中提及体力劳动者时说", "只有作者与题名，无出版项，不满足 bibliographic_identity。"),
    ("气体力学", 59, "他的论著包括《气体力学》（Pneumatics）", "只有作者与题名，书目身份不足。"),
    ("折光仪", 59, "《折光仪》（Dioptra）", "同上。"),
    ("弹弩", 59, "《弹弩》（Belopoica）", "同上。"),
    ("力学", 59, "《力学》（Mechanics）", "同上。"),
    ("力学纲要", 170, "编撰了大型力学著作《力学纲要》（Mechanike Syntaxis）", "有作者、题名与内容概述，无出版项。"),
]:
    add(nm, "type:publication", "subject", "pending", [(ln, q)], nt)

# ══════ reject：人物（actor / mention_only / apparatus） ══════
REJ_PERSON = [
    ("伯里克利", 14, "当希腊文化在雅典伯里克利（Pericles）的统治下繁荣发展之时", "context", "只作时代背景。"),
    ("菲狄亚斯", 18, "尤其当他们看过雕塑家菲狄亚斯（Phidias）", "context", "仅列举。"),
    ("罗慕路斯·奥古斯都", 20, "德国侵略者废黜罗慕路斯·奥古斯都（Romulus Augustus）大帝", "context", "事件中的被废者，无独立陈述。"),
    ("欧弗洛尼奥斯", 26, "其他人如欧弗洛尼奥斯（Euphronios）或用首字母缩写A.D.的只是画家", "mention_only", "仅署名举例。"),
    ("阿玛西斯", 34, "作者为画家阿玛西斯（Amasis）", "mention_only", "仅图注署名，作品另建卡。"),
    ("赫格索", 53, "赫格索（Hegeso）石碑上的克里斯莫斯椅浮雕", "mention_only", "仅图注人名。"),
    ("伊特鲁亚人", 14, "希腊人通过伊特鲁亚人（Etruscans）留给罗马人极其重要的遗产", "actor", "族群，8 类无位，不建卡。"),
    ("凯尔特人", 156, "凯尔特人（Celts）和高卢人（Gauls）均属于已知的拉坦诺文化族群", "actor", "族群，归 gap 文化的外延。"),
    ("高卢人", 156, "凯尔特人（Celts）和高卢人（Gauls）均属于已知的拉坦诺文化族群", "actor", "同上。"),
    ("西哥特人", 160, "如凯尔特人（Celts）、西哥特人（Visigoths）、东哥特人（Ostrogoths）", "actor", "迁徙族群列举。"),
    ("东哥特人", 160, "西哥特人（Visigoths）、东哥特人（Ostrogoths）、汪达尔人（Vandals）", "actor", "同上。"),
    ("汪达尔人", 160, "东哥特人（Ostrogoths）、汪达尔人（Vandals）、法兰克人（Franks）", "actor", "同上。"),
    ("法兰克人", 160, "汪达尔人（Vandals）、法兰克人（Franks）、盎格鲁-撒克逊人（Anglo-Saxons）", "actor", "同上。"),
    ("盎格鲁-撒克逊人", 160, "法兰克人（Franks）、盎格鲁-撒克逊人（Anglo-Saxons）及匈奴人（Huns）", "actor", "同上。"),
    ("匈奴人", 160, "盎格鲁-撒克逊人（Anglo-Saxons）及匈奴人（Huns），将大部分精力用于战争", "actor", "同上。"),
    ("阿里斯托芬与亚里士多德", 24, "阿里斯托芬、亚里士多德等作家也会参考悬挂在店铺上方公共标示牌上的图像", "mention_only", "仅作读者例证。"),
]
for nm, ln, q, role, nt in REJ_PERSON:
    add(nm, "type:person", role, "reject", [(ln, q)], nt)

# 仅提及的地点
for nm, ln, q, nt in [
    ("奥林匹亚", 18, "或奥林匹亚的波留克列特斯（Polykleitos）", "仅作雕像收藏地提及。"),
    ("锡拉库扎", 95, "他们在锡拉库扎（Syracuse）、雷焦（Reggio）及其他城市建造了大规模装甲工厂", "仅作工厂所在地列举。"),
    ("雷焦", 95, "他们在锡拉库扎（Syracuse）、雷焦（Reggio）及其他城市建造了大规模装甲工厂", "同上。"),
    ("希默兰半岛", 156, "这件银制器皿出土于丹麦希默兰半岛（Himmerland）", "仅作出土地提及。"),
    ("维苏威火山", 120, "公元 79 年维苏威火山（Mt. Vesuvius）爆发", "火山本体仅作事件地点，事件另建卡。"),
]:
    add(nm, "type:place", "context", "reject", [(ln, q)], nt)

# 已有卡／仅题材
for nm, tp, ln, q, role, nt in [
    ("三排桨座战船", "type:work", 75, "尤其是三排桨座战船(trireme)", "mention_only", "第2章已有 athenian-trireme 卡，跨章去重。"),
    ("吹制玻璃技术", "type:procedure", 103, "玻璃吹制技术的发明彻底改变了这一过程", "mention_only", "第2章已有 glassblowing 卡，跨章去重。"),
    ("古代世界的科技", "type:publication", 178, "亨利·霍奇思（Henry Hodges）的《古代世界的科技》（Technology in the Ancient World）", "source_document", "第2章已有 technology-in-the-ancient-world 卡。"),
    ("艺术史", "type:publication", 244, "Stokstad, Marilyn. Art History. New York:", "apparatus", "第2章已有 art-history 卡，且这里书目不全。"),
]:
    add(nm, tp, role, "reject", [(ln, q)], nt)

for nm, ln, q, nt in [
    ("阿亚克斯与赫拉克勒斯", 41, "例如阿亚克斯（Ajax）或赫拉克勒斯（Hercules）的功绩", "作品题材，非研究对象。"),
    ("美娜德与萨提尔", 101, "动物头部或者美娜德与萨提尔（maenads and satyrs）的半身像", "家具装饰题材。"),
    ("酒神巴克斯", 116, "酒神巴克斯（Bacchus）踩葡萄的场景", "标识题材。"),
    ("丘比特", 116, "描绘了带着一双鞋的丘比特", "标识题材。"),
    ("萨珊王朝", 168, "波斯萨珊王朝（Sassanid Empire）就将它做在了硬币上", "仅作星月符号的早期使用者，polity 候选未启用。"),
    ("罗马帝国", 14, "到公元2世纪，罗马帝国从近东的幼发拉底河扩展至非洲北部", "政治实体，type-registry 的 polity 仍是候选，不建卡。"),
]:
    add(nm, "type:person" if nm in ("阿亚克斯与赫拉克勒斯", "美娜德与萨提尔", "酒神巴克斯", "丘比特", "萨珊王朝") else "type:place",
        "subject_matter" if nm in ("阿亚克斯与赫拉克勒斯", "美娜德与萨提尔", "酒神巴克斯", "丘比特") else "context",
        "reject", [(ln, q)], nt)

# 书目栏作者（apparatus）
for nm, ln, q in [
    ("W.H.G.阿米蒂奇", 184, "Armytage, W. H. G."),
    ("埃立森·伯福德", 190, "Burford, Alison."),
    ("R.J.福布斯", 196, "Forbes, R. J."),
    ("丹尼尔·黑德里克", 202, "Headrick, Daniel R."),
    ("亨利·霍奇", 208, "Hodges, Henry."),
    ("R.J.霍伯", 214, "Hopper, R. J."),
    ("梅尔文·克兰兹伯格", 220, "Kranzberg, Melvin"),
    ("J.G.兰德尔", 226, "Landels, J. G."),
    ("让-菲利普·莱维", 232, "Lévy, Jean-Philippe."),
    ("A.海亚特·梅约", 236, "Mayor, A. Hyatt."),
    ("阿诺德·佩西", 238, "Pacey, Arnold."),
    ("亨利·桑普森", 242, "Sampson, Henry."),
    ("玛丽莲·斯托克斯塔德", 244, "Stokstad, Marilyn."),
    ("克里斯汀·米切尔·哈夫洛克", 248, "Havelock, Christine Mitchell."),
    ("安德鲁·威尔森", 252, "Wilson, Andrew"),
]:
    add(nm, "type:person", "apparatus", "reject", [(ln, q)], "参考文献栏作者，与著作卡以 authored_by 连接，不单独建卡。")


meta = {
    "chapter": "第3章 古典时期和早期拜占庭",
    "source_file": "C:/Users/luxy1/Desktop/MinerU_markdown_第3章_古典时期和早期拜占庭_2128415618221846528.md",
    "source_lines": 252,
    "judged": "2026-12-03",
    "judge": "agent（未经人工复核）",
    "rules_applied": "01-domain/admission.yml 四问 + 01-domain/decision-tree.yml v0.3",
    "note": "行号以 252 行原件为准（文件末无换行符，wc -l 报 251）。图注与版权行计入行号。",
}
head = """# 设计史 第3章 语义判定表 v1
# Agent 语义判断；脚本只校验自洽与引文可查。
# 每条必须有 evidence（行号 + 逐字引文）；引文由 scripts/verdicts.py --check-quotes 反查原文。
# 特征只写 true 的项；未写＝false。
# role: subject / actor / context / source_document / mention_only / subject_matter / apparatus
# verdict: admit / pending / reject
#
# 本表由 scripts/build_ch03_verdicts.py 生成；引文在生成时逐字校验过。

"""
OUT.write_text(head + yaml.safe_dump({"meta": meta, "entries": E}, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
print(f"写出 {OUT}：{len(E)} 条判定，{sum(len(x['evidence']) for x in E)} 条引文")
