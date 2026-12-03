import json, os, re, csv, base64, html, sys
# 사용법: python3 build.py [썸네일 폴더]   (2026-12-02 폴더 정리 후 경로 자동 찾기로 바꿈)
# 썸네일 폴더를 안 주면 지금 mvp.html 안에 들어 있는 썸네일을 그대로 다시 써요. (2026-12-03, 클라우드에서도 다시 만들 수 있게)
APR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))  # work/apr
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))         # work/apr/05_MVP
TH = sys.argv[1] if len(sys.argv) > 1 else None
def F(name):
    for root, dirs, files in os.walk(APR):
        if '_보관' in root: continue
        if name in files: return os.path.join(root, name)
    raise FileNotFoundError(name)
rd = lambda p: open(p, encoding='utf-8-sig').read()

def js(o):
    return json.dumps(o, ensure_ascii=False).replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')

def inl(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r'(?<![">])(https?://[^\s<)|]+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', s)
    return s

def md(t, shift=1):
    out, lines, i = [], t.split('\n'), 0
    while i < len(lines):
        l = lines[i].rstrip()
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                c = [x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', x) for x in c if x): rows.append(c)
                i += 1
            h = '<div class="tw"><table><thead><tr>' + ''.join('<th>%s</th>' % inl(x) for x in rows[0]) + '</tr></thead><tbody>'
            h += ''.join('<tr>' + ''.join('<td>%s</td>' % inl(x) for x in r) + '</tr>' for r in rows[1:])
            out.append(h + '</tbody></table></div>'); continue
        m = re.match(r'(#+)\s+(.*)', l)
        if m: out.append('<h%d>%s</h%d>' % (min(6, len(m.group(1)) + shift), inl(m.group(2)), min(6, len(m.group(1)) + shift)))
        elif re.match(r'\s*[-*]\s+', l): out.append('<li>%s</li>' % inl(re.sub(r'\s*[-*]\s+', '', l, count=1)))
        elif re.match(r'\d+\.\s', l): out.append('<li>%s</li>' % inl(l))
        elif l.startswith('>'): out.append('<p class="note">%s</p>' % inl(l.lstrip('> ')))
        elif l.strip() in ('---', ''): pass
        else: out.append('<p>%s</p>' % inl(l))
        i += 1
    return re.sub(r'((?:<li>.*?</li>)+)', r'<ul>\1</ul>', '\n'.join(out).replace('</li>\n<li>', '</li><li>'))

def section(t, start, end=None):
    a = t.index(start); b = t.index(end, a) if end else len(t)
    return t[a:b]

# --- 고객여정 표 파싱 (퍼소나별 단계 → 속마음/이탈/기회)
J = rd(F('03_고객여정지도_v2.md'))
JM = {}
for key, start, end in [('P1', '### P1', '### P3'), ('P3', '### P3', '### P2'), ('P2', '### P2', '### P4'), ('P4', '### P4', '## 3.')]:
    for l in section(J, start, end).split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('|') and re.match(r'\d ', c[0] or ''):
            n = c[0][0]
            if key == 'P2': JM.setdefault('P2', {})[n] = {'mind': c[1], 'drop': c[3], 'opp': c[4]}
            else: JM.setdefault(key, {})[n] = {'mind': c[2], 'drop': c[4], 'opp': c[5]}

imgs = {}
if TH:
    for f in sorted(os.listdir(TH)):
        imgs[__import__('unicodedata').normalize('NFC', f[:-4] + '.png')] = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(TH, f), 'rb').read()).decode()
else:
    old = open(os.path.join(OUT, 'mvp.html'), encoding='utf-8').read()
    imgs = json.JSONDecoder().raw_decode(old, old.index('var DATA=') + len('var DATA='))[0]['img']
    print('썸네일 폴더 없음 → 기존 mvp.html 썸네일', len(imgs), '장 재사용')

def jsons(folder, key):
    # 폴더 안 JSON 중 key 가 있는 것만 자동으로 읽어 화면에 넣어요 (2026-12-03, 복사·붙여넣기 없이 반영)
    out, d = [], os.path.join(APR, folder)
    for f in sorted(os.listdir(d)):
        if not f.endswith('.json'): continue
        try: o = json.loads(rd(os.path.join(d, f)))
        except Exception as e:
            print('JSON 읽기 실패 → 건너뜀:', f, e); continue
        if isinstance(o, dict) and key in o:
            o['_file'] = folder + '/' + f; out.append(o)
    return out

DATA = {
  'voc': jsons('04_퍼소나', 'keywords'),
  'kwcheck': jsons('02_경쟁사조사', 'cells'),
  'csv': {k: rd(F(k)) for k in ['research.csv', 'archive.csv', 'comment_summary.csv', 'score.csv', 'price_table.csv']},
  'img': imgs,
  'md': {
    'compare': md(rd(F('compare.md'))),
    'bench': md(section(rd(F('benchmark_후보.md')), '## 1.', '## 출처')),
    'pattern': md(section(rd(F('pattern_심화.md')), '## 0.')),
    'pdp': md(section(rd(F('pdp_해부.md')), '# 3부')),
    'journey': md(section(J, '## 2.')),
    'guide': md(section(rd(F('05_상황별_퍼소나_적용가이드.md')), '## 1.')),
  },
  'jm': JM,
}
t = open(os.path.join(os.path.dirname(__file__), 'tpl.html'), encoding='utf-8').read()
out = t.replace('/*__DATA__*/null', js(DATA)).replace('/*__MAPJS__*/', open(os.path.join(os.path.dirname(__file__), 'map.js'), encoding='utf-8').read())
open(os.path.join(OUT, 'mvp.html'), 'w', encoding='utf-8').write(out)
print(len(out.encode()) // 1024, 'KB', {k: len(v) for k, v in JM.items()}, 'VOC', len(DATA['voc']), '키워드 체크', len(DATA['kwcheck']))
