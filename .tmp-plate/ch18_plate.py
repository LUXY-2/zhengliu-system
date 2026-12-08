import yaml
from pathlib import Path

p = Path('01-domain/plate-headings.yml')
s = p.read_text(encoding='utf-8')
d = yaml.safe_load(s)
L = Path('02-sources/ch18-avant-garde/ch18-avant-garde.md').read_text(encoding='utf-8').splitlines()
FUT = '意大利未来主义'
moved, keep = [], []
for x in d['exempt']:
    if x.get('source') == 'ch18-avant-garde':
        ln = int(x['line'])
        x = dict(x)
        x['raw'] = L[ln - 1].lstrip('#').strip()
        x['falls_back'] = '起源于苏黎世' if ln == 592 else FUT
        if ln == 592:
            x['why'] = ('第18章《安替比林先生的第一次天体冒险》封面字样被 OCR 识别成标题，'
                        '其下是达达出版物正文；降级后归回「起源于苏黎世」')
        else:
            x['why'] = ('第18章《费加罗报》版面图被 OCR 切成多个标题，其下是未来主义正文段；'
                        '未来主义一节的标题在原文里已丢失（该页被版面图替代，见 restored L210），'
                        '这些伪标题不清掉，未来主义的卡会散挂到「Les Courses」等版面伪节下')
        moved.append(x)
    else:
        keep.append(x)
d['exempt'] = keep
d['demoted'].extend(moved)
d['demoted'].append({
    'source': 'ch18-avant-garde', 'line': 373,
    'raw': L[372].lstrip('#').strip(), 'falls_back': FUT,
    'why': '第18章《费加罗报》版面里的日期抬头被 OCR 识别成标题；同 216—394 的版面伪标题，一并降级',
})
d.setdefault('restored', [])
d['restored'].append({
    'source': 'ch18-avant-garde', 'line': 210, 'title': FUT,
    'why': ('意大利未来主义一节的标题在 OCR 中丢失：该页是《费加罗报》1909年2月20日版面图（L216—L394），'
            '标题与正文同页，标题字被图版吃掉。本章参考文献一节按运动分列书目，其中 L778 的标题正是'
            '「意大利未来主义」，故按本章自己的说法把边界补在 L210（马里内蒂发表宣言那句之前），原文一字未改'),
})
d['meta']['updated'] = '2026-12-08'
blocks = []
for k in ('restored', 'demoted', 'exempt'):
    blocks.append(k + ':' + chr(10) + ''.join(
        yaml.safe_dump([e], allow_unicode=True, sort_keys=False) for e in d[k]))
head = s.split('restored:')[0].split('demoted:')[0]
p.write_text(head + (chr(10) * 2).join(blocks) + chr(10), encoding='utf-8')
print('demoted', len([x for x in d['demoted'] if x['source'] == 'ch18-avant-garde']),
      'restored', len(d['restored']))
