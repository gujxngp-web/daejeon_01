# 원래 대시보드(mvp.html)의 "2 경쟁사" 탭을 MVP_개선.html 2단계 아래에 그대로 옮겨 넣어요. (2026-12-03)
# 사용법: python3 work/apr/05_MVP/mvp_build/embed_legacy_comp.py   (tpl.html·mvp.html 을 고친 뒤 다시 돌리면 같이 바뀜)
# - 화면·코드: mvp_build/tpl.html 의 경쟁사 탭 부분 + map.js
# - 자료(CSV·썸네일·원문): 지금 mvp.html 안의 DATA 를 그대로 씀
# - 이름이 겹치지 않게 코드는 함수 안에 가두고, 디자인은 #lg 안에서만 적용
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MVP = os.path.dirname(HERE)
tpl = open(os.path.join(HERE, 'tpl.html'), encoding='utf-8').read()
mapjs = open(os.path.join(HERE, 'map.js'), encoding='utf-8').read()
old = open(os.path.join(MVP, 'mvp.html'), encoding='utf-8').read()
DATA = json.JSONDecoder().raw_decode(old, old.index('var DATA=') + len('var DATA='))[0]
DATA = {'csv': DATA['csv'], 'img': DATA['img'], 'md': {k: DATA['md'][k] for k in ['compare', 'bench', 'pattern', 'pdp']}}

def between(t, a, b, inc_a=True):
    i = t.index(a); j = t.index(b, i + len(a))
    return t[i if inc_a else i + len(a):j]

# ---- 디자인: #lg 안에서만 ----
css = between(tpl, '<style>', '</style>', inc_a=False)
KEEP = ('--bg', '--panel', '--tx', '--sub', '--ln')   # 바탕·글자·선 색은 MVP_개선 것을 그대로 씀
def fixroot(body):
    return ';'.join(d for d in body.split(';') if d.strip() and not d.strip().startswith(KEEP))
SKIP = re.compile(r'^(html|body|\*|main|header|nav|footer|\.app|\.top|\.topin|\.brand|\.logo|#tabs|\.pane)\b')
def pre(sel):
    out = []
    for x in sel.split(','):
        x = x.strip()
        if not x or SKIP.match(x): continue
        out.append('#lg' if x == ':root' else '#lg ' + x)
    return ','.join(out)
def scope(t):
    o, i = [], 0
    while i < len(t):
        j = t.find('{', i)
        if j < 0: break
        sel = t[i:j].strip()
        if sel.startswith('@media') or sel.startswith('@supports'):
            d, k = 1, j + 1
            while d: d += {'{': 1, '}': -1}.get(t[k], 0); k += 1
            inner = scope(t[j + 1:k - 1])
            if inner: o.append(sel + '{' + inner + '}')
            i = k; continue
        if sel.startswith('@'):
            d, k = 1, j + 1
            while d: d += {'{': 1, '}': -1}.get(t[k], 0); k += 1
            o.append(t[i:k]); i = k; continue
        k = t.index('}', j); body = t[j + 1:k]
        sel = re.sub(r'/\*.*?\*/', '', sel, flags=re.S).strip()
        ps = pre(sel)
        if ps: o.append(ps + '{' + (fixroot(body) if sel == ':root' else body) + '}')
        i = k + 1
    return ''.join(o)
css = scope(re.sub(r'/\*.*?\*/', '', css, flags=re.S))
css += ('#lg{--ac:var(--blue);--acs:var(--blues)}#lg .lgh{margin:28px 0 6px}#lg .lgh h2{margin:0;font-size:22px}#lg .lgh p{margin:4px 0 0;color:var(--sub);font-size:13px}'
        '#lg .card{background:var(--panel);border-radius:18px;padding:16px 18px;margin:12px 0}#lg #zoom{display:none;position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:99;cursor:zoom-out}'
        '#lg #zoom img{max-width:92vw;max-height:92vh;position:absolute;inset:0;margin:auto}'
        # MVP_개선 의 .row(키워드 막대 줄)·.form 디자인이 섞이지 않게 되돌림
        '#lg .row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;height:auto;padding:0;width:auto;margin-bottom:0;cursor:auto;border-radius:0;background:none;font-weight:inherit}#lg .row:hover{background:none}#lg .row.sp{justify-content:space-between}'
        '#lg .form{grid-template-columns:repeat(auto-fill,minmax(180px,1fr));align-items:end}#lg .form label.wide{grid-column:span 2}')

# ---- 화면 ----
sec = between(tpl, '<section class="pane" id="t1">', '</section>', inc_a=False)
sec = re.sub(r'<div class="phead">.*?</div>', '<div class="lgh"><h2>원래 경쟁사 탭 (미국·유럽 광고 54건 · 2026-11-19 조사)</h2><p>예전 대시보드의 경쟁사 찾기 · 경쟁 지도 · 소재 카드/표 · 원문을 그대로 옮겼어요. 위의 ①② 체크는 지금 고른 제품 기준이에요.</p></div>', sec, count=1, flags=re.S)

# ---- 코드 ----
js_help = between(tpl, 'var NF="못 찾음";', '/* 탭 */')
js_comp = between(tpl, '/* 1 경쟁사 소재 */', '/* 퍼소나 공통 */')
js_comp = re.sub(r'\$\("mdJourney"\)\.innerHTML=DATA\.md\.journey;\$\("mdGuide"\)\.innerHTML=DATA\.md\.guide;', '', js_comp)
js_find = between(tpl, '/* ===== 2 경쟁사 찾기', 'load("research.csv"')
# 한국 시장도 찾을 수 있게: 브랜드·나라 추가
js_find = js_find.replace('var CTRY=[', 'var CTRY=[["KR","한국"],', 1)
js_find = js_find.replace('var KB=[', 'var KB=[["마몽드","Mamonde"],["이즈앤트리","Isntree"],["메디힐","Mediheal"],["닥터지","Dr.G"],', 1)
js_find = js_find.replace('["아마존 상품","https://www.amazon.com/s?k="+e,"상품·후기"]', '["아마존 상품","https://www.amazon.com/s?k="+e,"상품·후기"],["올리브영","https://www.oliveyoung.co.kr/store/search/getSearchMain.do?query="+encodeURIComponent(FS.b),"국내 상품·리뷰"],["쿠팡","https://www.coupang.com/np/search?q="+encodeURIComponent(FS.b),"국내 상품·리뷰"]', 1)
local = ('var $=function(i){return document.getElementById(i)};function rail(){}'
         'var store={get:function(k){try{return JSON.parse(localStorage.getItem("lg_"+k)||"null")}catch(e){return null}},set:function(k,v){try{localStorage.setItem("lg_"+k,JSON.stringify(v))}catch(e){}}};'
         'function dl(name,text,type){var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([text],{type:type||"text/plain"}));a.download=name;document.body.appendChild(a);a.click();a.remove()}'
         'function csvCell(v){v=String(v==null?"":v);return/[",\\n\\r]/.test(v)?\'"\'+v.replace(/"/g,\'""\')+\'"\':v}')
js_help = js_help.replace('var store={', 'var _unused_store={', 1)
data = json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
code = ('(function(){"use strict";\nvar DATA=' + data + ';\n' + local + '\n' + js_help + '\n' + js_comp + '\n' + mapjs + '\n' + js_find +
        '\nload("research.csv",DATA.csv["research.csv"]);fDraw();drawMap();\n})();')
code = code.replace('"use strict";', '')   # 예전 코드가 느슨한 문법을 써서 끔
block = ('<style>' + css + '</style><div id="lg">' + sec + '<div id="zoom"><img alt=""></div></div><script>' + code + '</script>')

P = os.path.join(MVP, 'MVP_개선.html')
html = open(P, encoding='utf-8').read()
new, n = re.subn(r'<!--__LEGACY_START__-->.*?<!--__LEGACY_END__-->', lambda m: '<!--__LEGACY_START__-->' + block + '<!--__LEGACY_END__-->', html, flags=re.S)
if n != 1: raise SystemExit('MVP_개선.html 에서 __LEGACY_START__ 표시를 못 찾았어요')
open(P, 'w', encoding='utf-8').write(new)
print('원래 경쟁사 탭을 넣었어요:', len(new.encode()) // 1024, 'KB')
