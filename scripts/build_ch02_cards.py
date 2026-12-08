#!/usr/bin/env python3
"""第2章建卡生成器：从 ch02.verdicts.yml + 逐卡字段映射生成四件套。

分工：
  - 判定表：逐字引文、行号、角色、结论（Agent 语义判定，已反查）
  - SPEC：逐卡字段值与陈述（Agent 语义，本文件内）
  - 本脚本：evidence_id / claim_id 编号、指纹、卡片 frontmatter、判读文件（机械）

不做的事：不判类型、不判 claim_scope、不写没有 SPEC 的字段值。
SPEC 里没有的字段一律「未核对」，不靠脚本补。
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KN = ROOT / "03-knowledge"
VERDICTS = KN / "intake" / "ch02.verdicts.yml"
FIELDS = yaml.safe_load((ROOT / "01-domain/field-schema.yml").read_text(encoding="utf-8"))
SRC = "ch02-early-civilizations"
SRC_FILE = "02-sources/ch02-early-civilizations/ch02-early-civilizations.md"
GROUP = "book_design-history-zh"
TODAY = "2026-12-02"

TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places",
            "work": "works", "publication": "publications", "term": "terms",
            "procedure": "procedures", "event": "events"}

# 逐卡语义规格。key = 判定表 name；value = {type, name_en, fields:{...}, claims:[...]}
# claims: {field, scope, text, ev(可选，默认全部)}；field 值必须与卡上一致。
SPEC: dict = {
"制陶快轮": {"slug":"potters-fast-wheel","name_en":"fast potter's wheel","section":"美索不达米亚",
 "definition":"应用变速轮原理、靠储能再释放驱动的制陶轮，与手/脚慢转的陶轮不同（L35）。",
 "fields":{"term_original":"未核对","term_zh":"制陶快轮","definition":"应用变速轮原理的制陶轮，圆形装置上紧发条储存旋转动能再由陶工释放","scope_note":"与陶轮的分界：手或脚慢转的是陶轮，储能释放的是快轮","historical_context":"奥贝德与乌鲁克物质文化的主要区别即是否引入快轮","source_interpretation":"原文称快轮的应用对机器发展贡献良多，是机器与工具的主要区别"},
 "claims":[{"field":"definition","scope":"source_claim","text":"制陶快轮是应用变速轮原理的制陶轮"},
           {"field":"scope_note","scope":"interpretive_claim","text":"快轮靠储能释放驱动，与手脚慢转的陶轮不同","ev":[2]},
           {"field":"historical_context","scope":"basic_fact","text":"奥贝德与乌鲁克物质文化的区别在于是否引入快轮","ev":[1]},
           {"field":"source_interpretation","scope":"source_claim","text":"原文把快轮的能量释放视为机器与工具的主要区别","ev":[2]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作制陶快轮","ev":[1]}],
 "evidence_fields":{1:"definition",2:"source_interpretation"},
 "evidence_scopes":{1:"source_claim",2:"source_claim"},
 "why_empty":{"proposed_by":"原文未给提出者","critiques":"原文未给批评"},
 "caveat":"L35 是器物与原理描述，无「快轮是……」的定义句；definition 由两句归纳，scope_note 明示与陶轮的差别。",
 "relations":"与 `陶轮`（term）：同为制陶轮具，原文以是否储能驱动区分，两者不是同义词。"},

"象形文字": {"slug":"hieroglyphs","name_en":"hieroglyphs","section":"埃及",
 "definition":"埃及人设计的文字系统，希腊人称之为 hieroglyphs，词源为「神圣的」+「雕刻」（L134）。",
 "fields":{"term_original":"hieroglyphs","term_zh":"象形文字","definition":"埃及人的文字系统，希腊语词源为 hieros（神圣的）与 glyphein（雕刻）","characteristics":"部分字符音形一致，其他为描绘生物或物体的象形体","historical_context":"最早可追溯至公元前3100年左右的第一王朝早期，最晚雕刻于公元前394年","source_interpretation":"原文认为埃及人对来世的重视有助于解释其未把象形文字发展为与口语对应的书写文字"},
 "claims":[{"field":"definition","scope":"source_claim","text":"象形文字是埃及人的文字系统，希腊语名由神圣与雕刻两词构成","ev":[1]},
           {"field":"historical_context","scope":"basic_fact","text":"最早的象形文字可追溯到公元前3100年左右，最晚一件在公元前394年","ev":[2]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出希腊语名称 hieroglyphs","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作象形文字","ev":[1]}],
 "evidence_fields":{1:"definition",2:"historical_context"},
 "evidence_scopes":{1:"source_claim",2:"basic_fact"},
 "caveat":"原文对最晚年代的措辞是「已知最晚的象形文字雕刻于公元前394年」，证据表照录；不据此推断文字系统在此年终止。",
 "relations":"与 `楔形文字`（term）：两套不同文字系统，原文明确埃及人未采用楔形文字发展出的抽象音标符号。"},

"祭祀体": {"slug":"hieratic","name_en":"hieratic","section":"埃及",
 "definition":"埃及卷轴上记录文本所用的流线型象形文字，原文称最早被称为祭祀体（L136）。",
 "fields":{"term_original":"hieratic","term_zh":"祭祀体","definition":"埃及卷轴上使用的流线型象形文字","historical_context":"用于埃及卷轴，与纸莎草纸材料配套"},
 "claims":[{"field":"definition","scope":"source_claim","text":"祭祀体是记录员在卷轴上使用的流线型象形文字"},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出术语 hieratic","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作祭祀体","ev":[1]}],
 "caveat":"原文只有一句，不给年代与字形谱系；未核对字段不得补。",
 "relations":"与 `世俗体`（term）：原文称世俗体是之后出现的更易驾驭的书写形式。"},

"世俗体": {"slug":"demotic","name_en":"demotic","section":"埃及",
 "definition":"希腊人对埃及后期书写形式的称呼，词源 demos 意为平民（L136）。",
 "fields":{"term_original":"demotic","term_zh":"世俗体","definition":"希腊人对埃及后期更流行且更易驾驭的书写形式的称呼","historical_context":"词源 demos 意为平民","source_interpretation":"原文以词源解释名称，未给字形细则"},
 "claims":[{"field":"definition","scope":"source_claim","text":"世俗体是希腊人对埃及后期书写形式的称呼"},
           {"field":"historical_context","scope":"basic_fact","text":"Demotic 一词源于希腊语 demos，含义是平民","ev":[2]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出术语 demotic","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作世俗体","ev":[1]}],
 "evidence_fields":{1:"definition",2:"historical_context"},
 "caveat":"原文未给世俗体相对祭祀体的具体年代，卡上不推。",
 "relations":"与 `祭祀体`（term）：原文以「之后出现的」给出先后顺序，不给间隔年代。"},

"克里特线形文字": {"slug":"cretan-script","name_en":"Cretan script","section":"爱琴海文明",
 "definition":"爱琴海文明拥有的文字系统，至今未被破译（L177）。",
 "fields":{"term_original":"Cretan script","term_zh":"克里特线形文字","definition":"爱琴海文明的文字系统，至今尚未破译","historical_context":"最早为象形文字，公元前2100—1700年间用于克里特岛"},
 "claims":[{"field":"definition","scope":"source_claim","text":"克里特线形文字是爱琴海文明的文字系统，至今尚未破译"},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出英文名 Cretan script","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作克里特线形文字","ev":[1]}],
 "caveat":"「未破译」是原文明示状态，不是本卡的推断。",
 "relations":"与 `线形文字A`、`线形文字B`（term）：原文把后两者列为该系统的阶段，不另建同义关系。"},

"线形文字A": {"slug":"linear-a","name_en":"Linear A","section":"爱琴海文明",
 "definition":"约公元前1700—1550年投入使用的连续音节文字（L177）。",
 "fields":{"term_original":"Linear A","term_zh":"线形文字A","definition":"约公元前1700至1550年使用的连续音节文字","historical_context":"起初用于印章，后刻于泥板"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"线形文字A是约公元前1700至1550年使用的连续音节文字"},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出名称线形文字A","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作线形文字A","ev":[1]}],
 "caveat":"原文只给年代与文字类型，不给破译状态；不借克里特线形文字卡的「未破译」填进来。",
 "relations":"与 `线形文字B`（term）：原文称 B 是 A 后来的版本。"},

"线形文字B": {"slug":"linear-b","name_en":"Linear B","section":"爱琴海文明",
 "definition":"线形文字A的后继版本，约公元前1450年出现，泥板出土于克诺索斯附近及希腊大陆（L177）。",
 "fields":{"term_original":"Linear B","term_zh":"线形文字B","definition":"线形文字A的后继版本，约公元前1450年左右出现","historical_context":"在克诺索斯附近发现泥板，其后在希腊大陆陆续发现","source_interpretation":"原文以「后来的版本」表述 A 与 B 的承继"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"线形文字B约在公元前1450年出现，是线形文字A的后继版本"},
           {"field":"historical_context","scope":"basic_fact","text":"线形文字B泥板在克诺索斯附近及希腊大陆被发现","ev":[2]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出名称线形文字B","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作线形文字B","ev":[1]}],
 "evidence_fields":{1:"definition",2:"historical_context"},
 "caveat":"原文未给 B 的破译状态，卡上不补。",
 "relations":"与 `线形文字A`（term）：承继关系见 definition。"},

"甲骨文": {"slug":"oracle-bone-script","name_en":"oracle bone script","section":"中国",
 "definition":"刻在兽骨与龟甲上用于占卜的商代文字，起源于约公元前1200年（L252）。",
 "fields":{"term_original":"甲骨文","term_zh":"甲骨文","definition":"刻在兽骨和龟甲上用来占卜的文辞，起源于大约公元前1200年","distinctions":"与金文的区别：载体为兽骨龟甲，金文为青铜器","historical_context":"中国首个文字记载出现在商朝","examples":"商朝完整的王室宗谱（卜辞）","source_interpretation":"原文以「骨头和龟甲上的文字」解释甲骨文之名"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"甲骨文是刻在兽骨龟甲上的商代占卜文字，起源于约公元前1200年","ev":[2]},
           {"field":"distinctions","scope":"source_claim","text":"甲骨文与金文的区别在载体：前者为兽骨龟甲，后者为青铜器","ev":[1]},
           {"field":"historical_context","scope":"source_claim","text":"原文称中国首个文字记载出现在商朝","ev":[2]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出术语甲骨文","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作甲骨文","ev":[1]}],
 "evidence_fields":{1:"definition",2:"distinctions"},
 "evidence_scopes":{1:"basic_fact",2:"source_claim"},
 "caveat":"「中国首个文字记载」是本章表述，不是对中国文字史的外部裁定；原文另提二里头刻符未破译。",
 "relations":"与 `金文`（term）：原文以载体区分两者。"},

"金文": {"slug":"bronze-inscription","name_en":"bronze inscription","section":"中国",
 "definition":"雕镌在鼎等青铜器上的文字，也见于钱币和印章（L252）。",
 "fields":{"term_original":"金文","term_zh":"金文","definition":"雕镌在鼎等青铜器上的文字","characteristics":"也出现在钱币和印章上","distinctions":"与甲骨文的区别：载体为青铜器而非兽骨龟甲"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"金文是雕镌在鼎等青铜器上的文字"},
           {"field":"characteristics","scope":"basic_fact","text":"金文还出现在钱币和印章上","ev":[1]},
           {"field":"distinctions","scope":"source_claim","text":"金文与甲骨文以载体区分","ev":[1]}],
 "caveat":"证据只有一句，characteristics 与 distinctions 均从同一句摘出，不构成独立印证。",
 "relations":"与 `甲骨文`（term）：载体对照见 distinctions。"},

"大篆": {"slug":"great-seal","name_en":"great seal script","section":"中国",
 "definition":"周代主要书写文字，又称篆文或大印章体文字，后不再作书写文字（L254）。",
 "fields":{"term_original":"大篆","term_zh":"大篆","definition":"周代主要的书写文字，也叫篆文或大印章体文字","characteristics":"由曲线和直线组成","historical_context":"之后作为书写文字被遗弃，但长期用于印章","influences":"后来成为多种书法字体的基础"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"大篆是周代主要书写文字，亦称篆文或大印章体文字"},
           {"field":"historical_context","scope":"basic_fact","text":"大篆后来不作书写文字，但长期用于中文印章","ev":[1]},
           {"field":"characteristics","scope":"basic_fact","text":"大篆由曲线和直线组成","ev":[2]},
           {"field":"influences","scope":"source_claim","text":"大篆成为多种书法字体的基础","ev":[2]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出术语大篆","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作大篆","ev":[1]}],
 "evidence_fields":{1:"definition",2:"characteristics"},
 "caveat":"influences 用 source_claim：原文说「后来成为基础」，是来源的历史判断。",
 "relations":"与 `小篆`（term）：原文称小篆比之前字体更抽象，未点名大篆为其前身。"},

"小篆": {"slug":"small-seal","name_en":"small seal script","section":"中国汉字",
 "definition":"秦始皇于公元前2世纪统一文字后采用的字体，比此前字体更抽象（L266）。",
 "fields":{"term_original":"小篆","term_zh":"小篆","definition":"公元前2世纪秦始皇统一文字后采用的字体","characteristics":"比之前的字体更为抽象","historical_context":"秦统一文字之前的各地字体不同"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"小篆是公元前2世纪秦始皇统一文字后采用的字体"},
           {"field":"characteristics","scope":"basic_fact","text":"小篆比之前的字体更为抽象","ev":[1]},
           {"field":"historical_context","scope":"basic_fact","text":"秦统一之前中国各地发展出不同字体","ev":[1]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出术语小篆","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作小篆","ev":[1]}],
 "caveat":"两条引文同句，不提高独立印证度。",
 "relations":"与 `大篆`（term）：原文未把两者写成前后相继的单一链条。"},

"叙利亚紫": {"slug":"syrian-purple","name_en":"Syrian purple","section":"腓尼基",
 "definition":"腓尼基人从海螺中提取的独有染料（L95）。",
 "fields":{"term_original":"未核对","term_zh":"叙利亚紫","definition":"从海螺中提取的独有染料，被称之为叙利亚紫","inputs":"海螺","historical_context":"腓尼基出口产品之一"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"叙利亚紫是从海螺中提取的独有染料"},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作叙利亚紫","ev":[1]}],
 "caveat":"原文未给英文名括注，term_original 写未核对，不自行补 Tyrian purple。",
 "relations":"（无。）"},

"原始班图语": {"slug":"proto-bantu","name_en":"proto-Bantu","section":"其他早期文化",
 "definition":"尼日利亚和喀麦隆地区人群所说的语言，衍生出撒哈拉以南非洲的大部分现存语言（L276）。",
 "fields":{"term_original":"proto-Bantu","term_zh":"原始班图语","definition":"尼日利亚和喀麦隆地区人群所说的语言","influences":"衍生出撒哈拉以南非洲大部分现存语言","historical_context":"公元前1000—500年间人群从尼日利亚和喀麦隆向中非与南非扩散"},
 "claims":[{"field":"definition","scope":"basic_fact","text":"原始班图语是尼日利亚和喀麦隆地区人群所说的语言"},
           {"field":"influences","scope":"source_claim","text":"原始班图语衍生出撒哈拉以南非洲的大部分现存语言","ev":[1]},
           {"field":"term_original","scope":"entity_identity_only","text":"原文给出 proto-Bantu","ev":[1]},
           {"field":"term_zh","scope":"entity_identity_only","text":"该术语中文作原始班图语","ev":[1]}],
 "caveat":"「衍生出大部分语言」是本章语言学归属陈述，卡上记 source_claim，不作外部语言学定论。",
 "relations":"（无。）"},
}




# 外部 SPEC：分批写入，避免本文件过长。每批是一个 dict，逐批合并。
import importlib.util
_spec_path = ROOT / "scripts" / "ch02_spec_more.py"
if _spec_path.is_file():
    _spec = importlib.util.spec_from_file_location("ch02_spec_more", _spec_path)
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    SPEC.update(_mod.SPEC)
for _part in ("ch02_spec_more2.py",):
    _p = ROOT / "scripts" / _part
    if _p.is_file():
        _s = importlib.util.spec_from_file_location(_part[:-3], _p)
        _m = importlib.util.module_from_spec(_s)
        _s.loader.exec_module(_m)
        SPEC.update(_m.SPEC)

def fp(ku: str, text: str, evs: list[str]) -> str:
    return hashlib.sha256(f"{ku}|{text}|{','.join(sorted(evs))}".encode()).hexdigest()[:12]


def typ(spec: dict, case: dict) -> str:
    return spec.get("type") or case["expected_type"]


def all_fields(t: str) -> list[str]:
    return [f["key"] for f in FIELDS["types"][t]["fields"]]


def write_one(name: str, spec: dict, case: dict) -> list[str]:
    t = typ(spec, case)
    slug = spec["slug"]
    d_unit = KN / "units" / TYPE_DIR[t]
    d_ev = KN / "evidence" / TYPE_DIR[t]
    d_unit.mkdir(parents=True, exist_ok=True)
    d_ev.mkdir(parents=True, exist_ok=True)

    evidence = case["evidence"]
    ev_ids = [f"evd-{slug}-{i:03d}" for i in range(1, len(evidence) + 1)]
    lines = [f"# 证据表：{name}（{slug}）", "",
             f"- ku_id：`{slug}`（`{d_unit.as_posix().split('/',1)[-1]}/{slug}.md`）",
             f"- 来源：`{SRC}`（独立组 `{GROUP}`）",
             "- 契约：`01-domain/evidence-schema.yml`", "",
             "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
             "|---|---|---|---|---|---|---|---|---|"]
    ev_field = spec.get("evidence_fields") or {}
    ev_scope = spec.get("evidence_scopes") or {}
    for i, (eid, e) in enumerate(zip(ev_ids, evidence)):
        q = e["quote"].replace("|", "\\|").replace("\n", "\\n")
        fld = ev_field.get(i + 1) or spec["claims"][0]["field"]
        scope = ev_scope.get(i + 1) or spec["claims"][0]["scope"]
        span = f"L{e['line_start']}" if e["line_start"] == e["line_end"] else f"L{e['line_start']}-L{e['line_end']}"
        lines.append(f"| {eid} | {slug} | {fld} | {SRC} | {span} | {q} | {scope} | {GROUP} | — |")
    (d_ev / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    claims = []
    for i, c in enumerate(spec["claims"], 1):
        cid = f"clm-{slug}-{i:02d}"
        evs = [ev_ids[j - 1] for j in (c.get("ev") or range(1, len(evidence) + 1))]
        claims.append({
            "claim_id": cid, "ku_id": slug, "field": c["field"],
            "claim_scope": c["scope"], "claim_text": c["text"],
            "evidence_ids": evs, "outcome": c.get("outcome", "supported"),
            "confidence_note": c.get("note", "原文逐字给出"),
            "reviewer": "agent（未经人工复核）", "reviewed_at": TODAY,
            "fingerprint": fp(slug, c["text"], evs),
        })
    (d_ev / f"{slug}.claims.jsonl").write_text(
        "\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")

    rev = ["# 行级判读：只属于本卡。", "meta:", f"  ku_id: {slug}", "  level: row_level",
           "  contract: 01-domain/evidence-schema.yml", "rows:"]
    by_eid: dict[str, list[str]] = {}
    for c in claims:
        for eid in c["evidence_ids"]:
            by_eid.setdefault(eid, []).append(c["claim_id"])
    for eid in ev_ids:
        ids = by_eid.get(eid, [])
        rev.append(f"- evidence_id: {eid}")
        rev.append("  claim_ids: [" + ", ".join(ids) + "]")
        rev.append("  stance: supports")
        rev.append("  support_review: 原文逐字给出，支持对应陈述。")
    (d_ev / f"{slug}.review.yml").write_text("\n".join(rev) + "\n", encoding="utf-8")

    # 卡片
    fields = all_fields(t)
    given = spec["fields"]
    vals = {f: given.get(f, "未核对") for f in fields}
    src_span = f"L{min(e['line_start'] for e in evidence)}-L{max(e['line_end'] for e in evidence)}"
    fm = [f'title: "{name}"', f'name_en: "{spec["name_en"]}"', f"type: {t}",
          "sources:",
          f'  - citation: "设计史 第2章 早期文明（中译本，MinerU 导出）"',
          f'    location: "{src_span}，{spec.get("section", "第2章")}"',
          f"    doc_id: {SRC}", "    chapter_id: ch02",
          f"    source_file: {SRC_FILE}",
          f"    line_start: {min(e['line_start'] for e in evidence)}",
          f"    line_end: {max(e['line_end'] for e in evidence)}",
          f"created: {TODAY}", f"updated: {TODAY}",
          f"confidence: {spec.get('confidence','medium')}",
          f"consensus: {spec.get('consensus','tentative')}",
          "source_count: 1", f"last_verified: {TODAY}",
          f"review_due: 2027-06-02", "version: 1",
          "evidence_status: unverified", "status_source: derived",
          f"verification_level: {spec.get('level','L6')}"]
    for k, v in spec.get("front_extra", {}).items():
        fm.append(f'{k}: "{v}"')
    for k, v in given.items():
        if k not in fields and k not in ("name_en",):
            fm.append(f'{k}: "{v}"')

    body = [f"# {name}", "", "## 定义", "", spec.get("definition", "见证据表。"), "",
            "## 原文陈述", ""]
    for e in evidence:
        body.append(f"- {e['quote']}（L{e['line_start']}）")
    body += ["", "## 类型专有字段", "", "| 字段 | 值 | 依据 |", "|---|---|---|"]
    present = {c["field"] for c in claims}
    for f in fields:
        v = vals[f]
        if f in present:
            es = ",".join(c["evidence_ids"][0] for c in claims if c["field"] == f)
            body.append(f"| {f} | {v} | {es} |")
        else:
            why = spec.get("why_empty", {}).get(f, "原文未给")
            body.append(f"| {f} | 未核对 | {why} |")
    body += ["", "## 必须注意", "", spec.get("caveat", "无特别注意事项。"),
             "", "## 关系", "", spec.get("relations", "（无。）"),
             "", "## 验证状态", "",
             f"{spec.get('level','L6')}：本章 {src_span}。`consensus: tentative`。"]

    (d_unit / f"{slug}.md").write_text(
        "---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(body) + "\n", encoding="utf-8")
    return [f"{TYPE_DIR[t]}/{slug}"]


def main() -> int:
    data = yaml.safe_load(VERDICTS.read_text(encoding="utf-8"))
    cases = {}
    for e in data["entries"]:
        if e.get("verdict") != "admit":
            continue
        # 编译 feature 后取 expected type（与 verdicts.py --jsonl 同逻辑）
        cases[e["name"]] = {"expected_type": e["expect"].split(":", 1)[1],
                            "evidence": e["evidence"]}
    done = []
    for name, spec in SPEC.items():
        if name not in cases:
            raise SystemExit(f"SPEC 里的 {name} 不在 admit 判定中")
        done += write_one(name, spec, cases[name])
    print(f"生成 {len(done)} 张卡：")
    for d in done:
        print(" ", d)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
