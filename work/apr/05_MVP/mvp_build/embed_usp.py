# tpl.html(=mvp.html 원본)의 3 USP 데이터·점수를 계산해 MVP_개선.html 의 USPD 블록에 넣는다.
import json, re, subprocess, pathlib
H = pathlib.Path(__file__).resolve().parent
tpl = (H / "tpl.html").read_text(encoding="utf-8").split("\n")
page = H.parent / "MVP_개선.html"
html = page.read_text(encoding="utf-8")
data_line = next(l for l in (H.parent / "mvp.html").read_text(encoding="utf-8").split("\n") if l.startswith("var DATA="))
def blk(a, b): return "\n".join(tpl[a-1:b])
start = lambda s: next(i+1 for i,l in enumerate(tpl) if l.startswith(s))
js = "\n".join([data_line, blk(start("function parse"), start("function parse")+5),
  "var ARC=objs(DATA.csv['archive.csv']);",
  blk(start("/* 퍼소나 공통 */"), start("/* 2 USP */")-1),
  blk(start("var USP=["), start("var CHURN=[")-1),
  """var COMP=ARC.filter(function(r){return r["브랜드"]!="메디큐브"});
function hit(u,r){var t=[r["핵심 메시지"],r["훅 문장 원문"],r["오퍼"],r["근거 유형"],r["첫 3초 훅 유형"]].join(" ");return u.re.test(t)&&(!u.ev||(r["근거 유형"]||"").indexOf(u.ev)>=0)}
USP.forEach(function(u){var h=COMP.filter(function(r){return hit(u,r)});u.hn=h.length;u.gap=Math.max(1,5-Math.round(h.length/COMP.length*20));u.hb=h.slice(0,5).map(function(r){return r["브랜드"]});delete u.re;delete u.ev});
process.stdout.write(JSON.stringify({PER:PER.map(function(p){return{id:p.id,name:p.name,t:p.t,c:p.c}}),PROD:PROD,USP:USP,WHY:WHY,RUB:RUB,NC:COMP.length}))"""])
out = subprocess.run(["node", "-"], input=js, capture_output=True, text=True, check=True).stdout
html, n = re.subn(r"/\*__USP_START__\*/.*?/\*__USP_END__\*/", lambda m: "/*__USP_START__*/const USPD=" + out + ";/*__USP_END__*/", html, flags=re.S)
assert n == 1, "USP 블록 없음"
page.write_text(html, encoding="utf-8")
print("USP", len(json.loads(out)["USP"]), "개 넣음")
