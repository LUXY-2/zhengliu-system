#!/usr/bin/env python3
"""三路查重：中文名 / slug / name_en（NFKD 去变音符）。"""
import importlib.util, re, sys, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ch = sys.argv[1]
sp = importlib.util.spec_from_file_location(ch, ROOT / "scripts/specs" / f"{ch}.py")
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)

def norm(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())

def fm(p):
    t = p.read_text(encoding='utf-8')
    if not t.startswith('---'): return {}, ''
    import yaml
    try: d = yaml.safe_load(t.split('---',2)[1]) or {}
    except Exception: d = {}
    m = re.search(r'^\|\s*(?:name_original|official_name|title_original|term_original|event_original|modern_name)\s*\|\s*(.*?)\s*\|', t, re.M)
    cands = []
    if m:
        cands.append(m.group(1))
    if d.get('name_en'):
        cands.append(str(d['name_en']))
    ne = ''
    for raw in cands:
        lm = re.search(r'[A-Za-z][A-Za-zÀ-ÿ0-9 .,&\'\-—:()]+', raw)
        got = lm.group(0) if lm else raw
        if got and got != '原文未给英文名':
            ne = got
            break
    return d, ne

old = {}
for p in ROOT.glob('03-knowledge/units/*/*.md'):
    d, ne = fm(p)
    if not d: continue
    old[p.stem] = (d.get('title') or p.stem, d.get('type') or '', str(ne))

spec = []
for raw in m.ADMIT:
    p = [x.strip() for x in raw.split('|')]
    spec.append(dict(name=p[0], type=p[1], line=p[2], quote=p[3], slug=p[4], ne=p[5], field=p[6], claim=p[7]))
seen = {}
for i, s in enumerate(spec):
    seen.setdefault((s['name'], 'name'), []).append(i)
    seen.setdefault((s['slug'], 'slug'), []).append(i)
    if s['ne'] and s['ne'] != '原文未给英文名':
        seen.setdefault((norm(s['ne']), 'en'), []).append(i)

print('== 1 SPEC 内部重名')
for (v, k), ids in seen.items():
    if len(ids) > 1: print(f'  {k} {v} -> {[spec[i]["name"] for i in ids]}')

print('== 2 slug 撞已有')
for s in spec:
    if s['slug'] in old: print(f"  {s['slug']}  {s['name']} vs {old[s['slug']][0]}({old[s['slug']][1]})")
print('== 3 name_en 撞已有')
for s in spec:
    e = norm(s['ne']) if s['ne'] != '原文未给英文名' else ''
    for slug, (t, ty, one) in old.items():
        if e and one and e == norm(one) and slug != s['slug']:
            print(f"  {s['ne']} [{s['name']}] vs {t}({ty}) {one} [{slug}]")
print('== 4 中文名撞已有')
for s in spec:
    for slug, (t, ty, one) in old.items():
        if s['name'] == t and slug != s['slug']:
            print(f"  {s['name']} [{s['slug']}] vs [{slug}]({ty})")
print('== 5 统计')
print('  新卡', len(spec), '已有卡', len(old))