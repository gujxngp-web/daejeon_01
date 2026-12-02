t=open('tpl.html',encoding='utf-8').read()
# --- 1) 데이터: 점수 이유 + 이탈 분석
anchor='var COMP=ARC.filter('
add=r'''var WHY={
proof:{n:"P3가 가장 의심하는 3단계(감정 −2)의 \"정말 효과 있나\"를 바로 풀어 줘요.",p:"수치는 있지만 자체 시험이라 조건 표기가 필요해서 5점이 아닌 4점."},
scale:{n:"찾아볼 때 \"많이 팔린 것\"을 고르는 마음은 있지만, 감정이 크게 꺼지는 단계는 아니라 3점.",p:"판매 수·1위 배지·후기 수 모두 출처가 있어 바로 보여 줄 수 있어요."},
clean:{n:"P2a가 가장 많이 떠나는 지점(감정 −3, 향료)이고 P4도 같은 걱정이라 5점.",p:"무향인 제품이 있지만 일부 제품만이고 반례(카밍 패드)가 있어 3점."},
calmdata:{n:"P4의 감정이 가장 깊이 꺼지는 곳(−4)이라 5점.",p:"진정 효과를 보여 줄 시험 자료를 거의 못 찾아서 2점."},
likeme:{n:"P1이 \"과장 아니야?\"라고 의심하는 단계(−2)이고, 댓글에서 피부 타입 질문이 많아 4점.",p:"상세페이지 후기를 피부 타입으로 거를 수 있고 후기 수도 많아 4점."},
value:{n:"세일 때 사는 습관은 있지만 떠나는 이유는 아니라 3점.",p:"장당 가격·무료배송 조건이 가격표로 확인돼서 4점."},
guide:{n:"P3·P4가 첫 사용에서 헷갈리거나 그만두는 단계(−2)라 4점.",p:"사용법 섹션은 있지만 퍼징·트러블 구분 자료는 후기 1건뿐이라 3점."}};
var RUB={need:["1 · 고객이 거의 신경 안 씀","2 · 원하지만 떠날 이유는 아님","3 · 원하지만 급하지 않음","4 · 의심·불편이 드는 단계(감정 −2)를 풂","5 · 가장 많이 떠나는 바닥(감정 −3 이하)을 풂"],
gap:["1 · 경쟁사 10건 이상이 이미 말함","2 · 7~9건","3 · 5~6건","4 · 2~4건","5 · 0~1건 (거의 아무도 안 함)"],
proof:["1 · 증명 자료 없음","2 · 자료가 거의 없음","3 · 일부 제품만 되거나 반례가 있음","4 · 자료는 있지만 조건 표기가 필요","5 · 출처 있는 숫자·배지로 바로 보여 줄 수 있음"]};
var CHURN=[
{p:"P2a",st:3,why:"향이 너무 강하다 (콜라겐 크림·PDRN 세럼 장미향)",tag:"향료·자극",to:"VT · SKIN1004 (무향 K뷰티)",tob:"",ev:"[데이터] 03 고객여정: \"향료 → 무향 K뷰티(VT·SKIN1004)로 이동\"",pull:"향 걱정 없이 쓸 수 있다는 점",usp:"clean"},
{p:"P2a",st:6,why:"써 봤지만 예전 제품이 더 나았다",tag:"기대 격차",to:"Some By Mi",tob:"",ev:"[데이터] 리뷰 원문 요지 \"다시 Some By Mi로\"",pull:"이미 익숙하고 비교해 본 제품",usp:"likeme"},
{p:"P1",st:5,why:"바이럴만큼은 아니었다 (\"전부 별로였다\")",tag:"기대 격차",to:"다음 트렌드 브랜드 (특정 브랜드는 못 찾음)",tob:"아누아",tn:"2",ev:"[데이터] TikTok Shop 4.5~4.8 vs Ulta 3.0~4.1 평점 차이 / 원인은 [가설]",pull:"예) 아누아 \"30초 만에 글래스 스킨\" 같은 새 결과 약속 (해석)",usp:"likeme"},
{p:"P3",st:6,why:"패드보다 리퀴드 토너를 원함 · 에센셜오일 걱정",tag:"제품 형태",to:"아누아 어성초 77 토너 (해석)",tob:"아누아",tn:"9",ev:"[데이터] 리퀴드 토너 선호 이탈 / 넘어간 곳은 [해석]: 아누아는 같은 모공·진정 토너 대표 (benchmark_후보)",pull:"진정 솔루션 + 임상 수치(보습 97.52%) + 아마존 #1 토너",usp:"clean"},
{p:"P4",st:3,why:"고농도 제품 후기(따갑고 건조)가 브랜드 전체 인상이 됨",tag:"향료·자극",to:"라로슈포제 (해석)",tob:"라로슈포제",tn:"45",ev:"[데이터] 아젤라익산 16% \"따갑고 건조\" 후기 / 넘어간 곳은 [해석]: 벤치마킹표의 \"P4 민감 피부 1순위 대안\"",pull:"피부과 테스트·피부과 의사 추천으로 진정을 증명",usp:"calmdata"},
{p:"P4",st:1,why:"\"메디큐브 쓰고 트러블 났다\" → 브랜드 자체를 피함",tag:"향료·자극",to:"브랜드 회피 (넘어간 곳 못 찾음)",tob:"",ev:"[데이터] 리뷰 원문 요지 (헤어라인·미간 트러블)",pull:"—",usp:"calmdata"},
{p:"P2b",st:3,why:"$269 쓸 가치가 있나 (디바이스 가격)",tag:"가격",to:"못 찾음",tob:"",ev:"[예상 발화] 03 고객여정 / 이탈처 데이터 없음",pull:"—",usp:""}];
'''
assert anchor in t; t=t.replace(anchor,add+anchor,1)
# --- 2) 리스트 항목에 점수 숫자 라벨
o='<span class="mb"><div><i style="width:\'+s.need*20+\'%"></i></div><div><i style="width:\'+s.gap*20+\'%"></i></div><div><i style="width:\'+s.proof*20+\'%"></i></div></span>'
assert o in t
t=t.replace(o,o+'<span class="mbl"><span>필요 \'+s.need+\'</span><span>빈자리 \'+s.gap+\'</span><span>증명 \'+s.proof+\'</span></span>')
# --- 3) 상세 패널 교체
a=t.index('function uspDet(){'); b=t.index('$("ulist").onclick')
det=r'''function rub(k,v){return'<details class="rub"><summary>점수 기준 보기</summary><ol>'+RUB[k].map(function(x,i){return'<li class="'+(i+1==v?"cur":"")+'">'+x+(i+1==v?" ← 지금":"")+'</li>'}).join("")+'</ol></details>'}
function uspDet(){var u=USP.filter(function(x){return x.id==UST.sel})[0]||USP[0],s=sc(u),w=UST.w,ws=w[0]+w[1]+w[2]||1,rank=USP.slice().sort(function(a,b){return total(b)-total(a)}).indexOf(u)+1,W=WHY[u.id]||{};
var ch=CHURN.filter(function(c){return c.usp==u.id});
var o='<div class="card fade" style="margin:0"><div class="row" style="justify-content:space-between"><span class="pill">'+rank+'위 · 종합 '+total(u).toFixed(1)+' / 5</span><span class="note">광고 메시지 USP</span></div>'+
'<div class="quote">"'+esc(u.msg)+'"</div><div class="note">'+esc(u.ko)+'</div>'+
'<div class="calc"><div class="cx"><span class="c1">'+s.need+'</span><small>고객이 원함 ×'+w[0]+'</small></div><b>+</b><div class="cx"><span class="c2">'+s.gap+'</span><small>경쟁 빈자리 ×'+w[1]+'</small></div><b>+</b><div class="cx"><span class="c3">'+s.proof+'</span><small>우리 증명 ×'+w[2]+'</small></div><b>÷ '+ws+' =</b><div class="cx"><span>'+total(u).toFixed(1)+'</span><small>종합</small></div></div>'+
'<div class="why">'+
'<div class="wy"><div class="hd"><b>① 고객이 원하나 · <span class="c1">'+s.need+'점</span></b><span class="row">'+bars(s.need,"f1")+'<input type="range" min="1" max="5" value="'+s.need+'" data-adj="need" aria-label="고객 필요 점수"></span></div><div class="y">'+esc(W.n||"")+'</div><div class="note">근거: '+esc(u.need[1])+'</div>'+rub("need",s.need)+'</div>'+
'<div class="wy"><div class="hd"><b>② 경쟁사가 비워 뒀나 · <span class="c2">'+s.gap+'점</span></b>'+bars(s.gap,"f2")+'</div><div class="y">경쟁사 소재 '+COMP.length+'건 중 <b>'+u.hits.length+'건</b>이 이미 비슷한 말을 해서 '+s.gap+'점이에요. (자동 계산 · 메디큐브는 '+u.ours.length+'건 사용 중)</div>'+
(u.hits.length?'<div class="mini" style="margin-top:8px">'+u.hits.slice(0,10).map(function(r){return DATA.img[r["캡처 파일명"]]?'<img src="'+DATA.img[r["캡처 파일명"]]+'" title="'+esc(r["브랜드"]+" "+r["번호"]+" · "+r["핵심 메시지"])+'" alt="">':""}).join("")+'</div><div class="note" style="font-size:11px">'+u.hits.map(function(r){return esc(r["브랜드"]+" "+r["번호"])}).join(", ")+'</div>':'<div class="note good" style="margin-top:4px">아직 아무 경쟁사도 이 말을 하지 않아요.</div>')+rub("gap",s.gap)+'</div>'+
'<div class="wy"><div class="hd"><b>③ 우리가 증명할 수 있나 · <span class="c3">'+s.proof+'점</span></b><span class="row">'+bars(s.proof,"f3")+'<input type="range" min="1" max="5" value="'+s.proof+'" data-adj="proof" aria-label="증명 점수"></span></div><div class="y">'+esc(W.p||"")+'</div><ul class="ins" style="margin:0">'+u.proof[1].map(function(x){return"<li>"+esc(x)+"</li>"}).join("")+'</ul>'+rub("proof",s.proof)+'</div>'+
'</div><p class="note" style="font-size:12px;margin:-4px 0 10px">①·③ 점수는 자료를 보고 정한 값(해석)이라 막대로 고칠 수 있어요. ②는 아카이브에서 자동으로 세요.</p>'+
(ch.length?'<div class="f"><small>이 USP가 막아 주는 이탈 (C 참고)</small>'+ch.map(function(c){return'<div>'+c.p+' '+PM[c.p].name+' → '+esc(c.to)+' · '+esc(c.why)+'</div>'}).join("")+'</div>':"")+
'<div class="f"><small>뒷받침할 제품 USP (B)</small>'+u.pu.map(function(k){var p=PUSP.filter(function(x){return x.k==k})[0];return'<span class="tag '+(p.t=="강점"?"ok":"warn")+'" style="margin:0 4px 0 0">'+p.t+' · '+esc(p.h)+'</span>'}).join("")+'</div>'+
'<div class="f"><small>조심할 점</small>'+esc(u.risk)+'</div>'+
'<div class="f"><small>퍼소나별로 이렇게 바꿔 말해요</small>'+u.per.map(function(p){return'<div style="margin:4px 0"><b style="color:'+PM[p].c+'">'+p+' '+PM[p].name+'</b> · '+esc(u.angle[p])+'</div>'}).join("")+'</div>'+
'<div class="row" style="margin-top:12px"><button class="pri" id="toPlan">이 USP로 퍼소나별 기획서 만들기 →</button></div></div>';
$("udet").innerHTML=o;$("toPlan").onclick=function(){PL.usp=u.id;PL.pers=u.per.slice();PL.p=u.prod;PL.g=u.g;PL.s=u.stage;plan();showTab("t2")}}
function churnDraw(){var tags={};CHURN.forEach(function(c){tags[c.tag]=(tags[c.tag]||[]);if(tags[c.tag].indexOf(c.p)<0)tags[c.tag].push(c.p)});
var tk=Object.keys(tags).sort(function(a,b){return tags[b].length-tags[a].length});
$("churnSum").innerHTML=tk.map(function(k,i){return kpi([k+(i==0?" · 1위":""),tags[k].length,"","개 퍼소나"])}).join("");countUp($("churnSum"));
$("churn").innerHTML=CHURN.map(function(c,i){var P=PM[c.p],r=c.tob?ARC.filter(function(x){return x["브랜드"]==c.tob&&x["번호"]==c.tn})[0]:null,u=uOf(c.usp);
return'<div class="c" style="--i:'+i+';border-top:4px solid '+P.c+'"><div class="row" style="justify-content:space-between"><b style="color:'+P.c+'">'+c.p+' '+esc(P.name)+'</b><span class="tag">'+c.st+'단계 '+STG[c.st-1]+'</span></div>'+
'<div class="flowx"><span class="fr">메디큐브</span><span class="ar">'+esc(c.tag)+' →</span><span class="fr to">'+esc(c.to)+'</span></div>'+
(r&&DATA.img[r["캡처 파일명"]]?thumb(DATA.img[r["캡처 파일명"]],c.tob):"")+
'<div class="f"><small>왜 떠났나</small>'+esc(c.why)+'</div><div class="f"><small>넘어간 곳이 준 것</small>'+esc(c.pull)+(r?' <span class="note">('+esc(c.tob+" #"+c.tn)+')</span>':"")+'</div><div class="f"><small>근거</small><span class="note">'+esc(c.ev)+'</span></div>'+
(u?'<button data-gu="'+u.id+'" style="margin-top:6px">막을 USP: '+esc(u.name)+' ↑</button>':'<div class="f"><small>막을 USP</small><span class="bad">후보 없음 → 새 USP 필요 (가격 확신)</span></div>')+'</div>'}).join("")}
$("churn").onclick=function(e){var b=e.target.closest("[data-gu]");if(!b)return;UST.sel=b.getAttribute("data-gu");uspDraw();$("ulist").scrollIntoView({behavior:"smooth",block:"start"})};
'''
t=t[:a]+det+t[b:]
# --- 4) HTML 섹션 C
o='<p class="note">용량 단위(매·ml·g)가 달라 단위당 가격은 브랜드끼리 바로 비교할 수 없어요.</p></div>'
assert o in t
t=t.replace(o,o+'''
 <h2>C. 우리 고객은 왜 다른 브랜드로 넘어갔을까</h2>
 <p class="note" style="margin-top:-4px">고객여정지도·리뷰 분석에서 메디큐브를 떠난 이유와 넘어간 곳을 모았어요. [데이터]는 리뷰·판매 자료에 있는 것, [해석]은 넘어간 곳을 추정한 거예요. 카드의 버튼을 누르면 그 이탈을 막는 USP로 올라가요.</p>
 <div class="kpis" id="churnSum"></div>
 <div class="cards" id="churn"></div>''',1)
# --- 5) CSS
css='''.mbl{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;font-size:10px;color:var(--sub);margin-top:2px}
.calc{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0 4px;padding:10px 12px;border-radius:12px;background:var(--bg)}
.calc .cx{text-align:center;min-width:64px}.calc .cx span{display:block;font-size:22px;font-weight:800;line-height:1.1}.calc .cx small{font-size:11px;color:var(--sub)}.calc b{color:var(--sub);font-size:14px}
.c1{color:var(--ac)}.c2{color:var(--ok)}.c3{color:#b7791f}
.wy .y{font-size:14px;font-weight:600;margin-bottom:4px}
.rub{border:0;padding:0;margin:8px 0 0;background:none;box-shadow:none}.rub summary{font-size:12px;color:var(--sub);font-weight:600}.rub ol{margin:6px 0 0;padding-left:0;list-style:none;font-size:12px;color:var(--sub)}.rub li{padding:2px 6px;border-radius:6px}.rub li.cur{background:var(--acs);color:var(--tx);font-weight:700}
.flowx{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:10px 0}.flowx .fr{font-size:13px;font-weight:700;padding:3px 9px;border-radius:8px;background:var(--acs);color:var(--ac)}.flowx .fr.to{background:var(--warnb);color:var(--warn)}.flowx .ar{font-size:12px;color:var(--sub)}
/* motion */'''
t=t.replace('/* motion */',css,1)
t=t.replace('load("research.csv",DATA.csv["research.csv"]);uspDraw();','load("research.csv",DATA.csv["research.csv"]);uspDraw();churnDraw();')
# brief에 넘어가는 곳
o='"\\n· 막아야 할 이탈: "+(J.drop||NF)+'
assert o in t
t=t.replace(o,o+'(function(){var c=CHURN.filter(function(x){return x.p==pid});return c.length?"\\n· 이 퍼소나가 넘어가는 곳: "+c.map(function(x){return x.to+" ("+x.why+")"}).join(" / "):""})()+')
open('tpl.html','w',encoding='utf-8').write(t)
print('ok')
