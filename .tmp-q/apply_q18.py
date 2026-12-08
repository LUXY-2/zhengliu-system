# -*- coding: utf-8 -*-
"""重写 ch18 九个主题的研究问题：只动 frontmatter 的 question 与正文 H1。"""
import re
from pathlib import Path

import yaml

Q = {
    "ch18-01": "先锋派为何先在法国绘画与象征主义诗歌中成形，又怎样把主体素材与技巧的关系推到形式可以脱离具象的地步？",
    "ch18-02": "表现主义为何以木版画为主要载体，用粗直的线条与手绘字体抵抗已经主导大众传播的机械复制？",
    "ch18-03": "立体主义为何从分析性拆解走到拼贴与综合，俄耳甫斯主义与视觉诗又怎样把新的时空体验落到页面布局，而它在布拉格为何只落成切面装饰？",
    "ch18-04": "俄国未来主义者为何用手工小册子与 zaum 破坏书籍设计的惯例，却没有提出一套可与马里内蒂相比的视觉印刷理论？",
    "ch18-05": "旋涡主义画派为何以比马里内蒂克制的排版攻击英国的文化传统，《爆炸》又为何只出两期就随战争而散去？",
    "ch18-06": "苏黎世达达的出版物为何在图形上比意大利或俄国的未来主义更有秩序，同时诗与木刻又怎样承担对屈辱时代的挑衅？",
    "ch18-07": "杜尚与皮卡比亚为何把换一个上下文当作制造意义的手段，这种概念做法又怎样为后来的拼贴与照相蒙太奇开路？",
    "ch18-08": "皮比亚的《391》与迁居巴黎的扎拉，如何把苏黎世达达的挑衅排版转成超现实主义的前史？",
    "ch18-09": "意大利未来主义为何要靠破坏语法与版面来传达速度与同时性，马里内蒂的排版实验又怎样刺激别国的激进排版？",
}

TOPICS = Path("03-knowledge/structure/topics")
for tid, q in Q.items():
    assert ":" not in q and "#" not in q, tid
    p = TOPICS / f"{tid}.md"
    s = p.read_text(encoding="utf-8")
    m = re.search(r"^question: .*$", s, re.M)
    assert m, tid
    old = m.group(0)[len("question: "):]
    s = s[:m.start()] + "question: " + q + s[m.end():]
    assert ("# " + old) in s, (tid, "正文 H1 与 frontmatter 不同步")
    s = s.replace("# " + old, "# " + q, 1)
    p.write_text(s, encoding="utf-8")
    fm = p.read_text(encoding="utf-8").split("---", 2)[1]
    assert yaml.safe_load(fm)["question"] == q, tid
print("rewritten", len(Q))
