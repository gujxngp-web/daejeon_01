# 저장소에 저장한 분석 결과 JSON을 MVP_개선.html 안에 넣어요. (2026-12-03)
# 사용법: python3 work/MVP_kr/03_MVP/build/embed_results.py
#  - 02_분석결과/*.json 중 keywords 가 있는 것 → 1단계 리뷰 분석 (페이지를 열면 자동으로 추가)
#  - 02_분석결과/*.json 중 cells 와 brand·product 가 있는 것 → 2단계 경쟁사 체크
import json, os, re, hashlib
APR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))  # work/MVP_kr
PAGE = os.path.join(APR, '03_MVP', 'MVP_개선.html')

def load(folder, key):
    out, d = [], os.path.join(APR, folder)
    for f in sorted(os.listdir(d)):
        if not f.endswith('.json'): continue
        raw = open(os.path.join(d, f), encoding='utf-8-sig').read()
        try: o = json.loads(raw)
        except Exception as e: print('JSON 읽기 실패 → 건너뜀:', f, e); continue
        if not isinstance(o, dict) or key not in o: continue
        if key == 'cells' and not (o.get('brand') and o.get('product')):
            print('brand·product 가 없어 건너뜀:', f); continue
        o['_file'] = folder + '/' + f
        o['_sig'] = hashlib.sha1(raw.encode()).hexdigest()[:12]
        out.append(o)
    return out

repo = {'voc': load('02_분석결과', 'keywords'), 'chk': load('02_분석결과', 'cells')}
js = json.dumps(repo, ensure_ascii=False).replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
html = open(PAGE, encoding='utf-8').read()
new, n = re.subn(r'/\*__REPO_START__\*/.*?/\*__REPO_END__\*/', lambda m: '/*__REPO_START__*/const REPO=' + js + ';/*__REPO_END__*/', html, flags=re.S)
if n != 1: raise SystemExit('MVP_개선.html 에서 __REPO_START__ 표시를 못 찾았어요')
open(PAGE, 'w', encoding='utf-8').write(new)
print('넣음: 리뷰 분석', len(repo['voc']), '개 · 경쟁사 체크', len(repo['chk']), '개')
