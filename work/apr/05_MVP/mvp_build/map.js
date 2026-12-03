/* ---------- ① 경쟁 지도 (hook_chart · positioning 내용을 이 화면 데이터로 다시 계산) ---------- */
var HT=["문제 공감","반전","질문","결과 먼저","감각","인물","해당 없음"];
var BRS=[];ARC.forEach(function(r){if(BRS.indexOf(r["브랜드"])<0)BRS.push(r["브랜드"])});
var SC=objs(DATA.csv["score.csv"]);
var BCOL={"메디큐브":"var(--me)","아누아":"#2f7d6d","조선미녀":"#b7791f","디오디너리":"#5b5f97","라로슈포제":"#3b82c4","세라비":"#8a6d5b","라네즈":"#7c6bb0"};
var MAP={m:"hook",pos:"score",show:{}};BRS.forEach(function(b){MAP.show[b]=1});
function hookOf(v){return(v||"").split(";").map(function(s){s=s.trim();for(var i=0;i<HT.length;i++)if(s.indexOf(HT[i])==0)return HT[i];return s?"규칙 밖":""}).filter(Boolean)}
function med(a){a=a.slice().sort(function(x,y){return x-y});var m=a.length>>1;return a.length?(a.length%2?a[m]:(a[m-1]+a[m])/2):0}
function jump(brand,q){if(S.name!="archive.csv")load("archive.csv",DATA.csv["archive.csv"]);S.brand=brand||"";S.q="";$("q").value="";S.f=q?{col:/^(M-)?\d+$/.test(q)?"번호":"첫 3초 훅 유형",val:q}:null;render();
if($("outBox"))$("outBox").open=true;$("out").scrollIntoView({behavior:"smooth",block:"start"})}
$("mapTabs").onclick=function(e){var m=e.target.getAttribute&&e.target.getAttribute("data-m");if(m){MAP.m=m;drawMap()}};
function drawMap(){[].forEach.call($("mapTabs").children,function(b){b.className=b.getAttribute("data-m")==MAP.m?"on":""});
$("mapOut").innerHTML='<div class="note" style="margin-bottom:8px">'+MAPHELP[MAP.m]+'</div>'+({hook:mHook,ev:mEv,run:mRun,pos:mPos})[MAP.m]()}
var MAPHELP={hook:"<b>이걸 보면</b> 브랜드별로 광고 첫 3초를 어떤 방식으로 시작하는지(문제 공감·질문·인물 등) 알 수 있어요. 숫자가 큰(진한) 칸이 자주 쓰는 방식이고, 눌러서 실제 광고를 볼 수 있어요.",ev:"<b>이걸 보면</b> 경쟁사가 \"왜 사야 하는지\"를 무엇으로 믿게 하는지(성분 설명·수치·후기·전문가 등) 알 수 있어요.",run:"<b>이걸 보면</b> 광고가 얼마나 오래 걸려 있는지 알 수 있어요. 오래 걸린 광고는 계속 돈을 쓸 만큼 반응이 있다는 신호일 수 있어서 먼저 볼 만해요(해석).",pos:'<b>이걸 보면</b> 각 브랜드가 "누구에게(가로), 어떤 약속으로(세로)" 말하는지 지도로 볼 수 있어요. 점이 없는 빈 자리는 아직 아무도 안 노린 곳일 수 있어요.'};
$("mapOut").onclick=function(e){var el=e.target.closest("[data-j]");if(el){var j=el.getAttribute("data-j").split("|");jump(j[0],j[1]);return}
var p=e.target.closest("[data-pm]");if(p){MAP.pos=p.getAttribute("data-pm");drawMap();return}
var s=e.target.closest("[data-sb]");if(s){var b=s.getAttribute("data-sb");MAP.show[b]?delete MAP.show[b]:MAP.show[b]=1;drawMap()}};

function mHook(){var C={},tot={},cols=HT.slice();BRS.forEach(function(b){C[b]={}});
ARC.forEach(function(r){hookOf(r["첫 3초 훅 유형"]).forEach(function(h){if(cols.indexOf(h)<0)cols.push(h);C[r["브랜드"]][h]=(C[r["브랜드"]][h]||0)+1;if(r["브랜드"]!="메디큐브")tot[h]=(tot[h]||0)+1})});
var mx=0;BRS.forEach(function(b){cols.forEach(function(h){mx=Math.max(mx,C[b][h]||0)})});
var o='<div class="tw"><table class="hm"><thead><tr><th>브랜드</th>'+cols.map(function(h){return"<th>"+h+"</th>"}).join("")+'</tr></thead><tbody>'+
BRS.map(function(b){return'<tr><td><b style="color:'+(b=="메디큐브"?"var(--me)":"inherit")+'">'+esc(b)+'</b></td>'+cols.map(function(h){var v=C[b][h]||0;
return v?'<td class="v" data-j="'+esc(b)+'|'+esc(h)+'" title="'+esc(b+" · "+h+" "+v+"건 → 카드 보기")+'" style="background:color-mix(in srgb,var(--ac) '+Math.round(v/mx*70+8)+'%,transparent)">'+v+'</td>':'<td class="nf">·</td>'}).join("")+'</tr>'}).join("")+'</tbody></table></div>';
var top=Object.keys(tot).filter(function(h){return h!="해당 없음"}).sort(function(a,b){return tot[b]-tot[a]});
var me=Object.keys(C["메디큐브"]||{}).filter(function(h){return h!="해당 없음"}).sort(function(a,b){return C["메디큐브"][b]-C["메디큐브"][a]});
var none=top.filter(function(h){return!(C["메디큐브"]||{})[h]});
return o+'<ul class="ins"><li>경쟁사가 가장 많이 쓴 훅: <b>'+top.slice(0,3).map(function(h){return h+" "+tot[h]+"건"}).join(" · ")+'</b></li>'+
'<li>메디큐브가 가장 많이 쓴 훅: <b>'+(me.slice(0,2).map(function(h){return h+" "+C["메디큐브"][h]+"건"}).join(" · ")||"없음")+'</b></li>'+
(none.length?'<li>경쟁사는 쓰는데 메디큐브엔 없는 훅: <b>'+none.join(", ")+'</b> → 5단계 실험 후보</li>':"")+'<li class="note">한 줄에 훅이 여러 개(;)면 각각 셌어요. 사람이 골라 모은 63줄이라 시장 전체를 대표하진 않아요.</li></ul>'}

function mEv(){var T=["성분·사양","수치","비교","후기","전문가","인증","해당 없음"],C={광고:{},오가닉:{}},N={광고:0,오가닉:0};
ARC.forEach(function(r){var k=r["유형"];if(!C[k])return;N[k]++;(r["근거 유형"]||"").split(";").forEach(function(s){s=s.trim();var h=T.filter(function(x){return s.indexOf(x)==0})[0];if(h)C[k][h]=(C[k][h]||0)+1})});
var o='<div class="note" style="margin-bottom:6px">광고 '+N.광고+'건 · 오가닉 '+N.오가닉+'건 중 그 근거를 쓴 비율 (상세페이지 제외)</div>';
o+=T.map(function(h){return'<div class="f" style="display:grid;grid-template-columns:80px 1fr;gap:8px;align-items:center"><small style="font-size:12px">'+h+'</small><div>'+
["광고","오가닉"].map(function(k){var v=C[k][h]||0,p=N[k]?Math.round(v/N[k]*100):0;return'<div style="display:flex;align-items:center;gap:6px;font-size:12px"><span style="width:42px;color:var(--sub)">'+k+'</span><span style="height:10px;border-radius:5px;width:'+Math.max(2,p*2)+'px;background:'+(k=="광고"?"var(--ac)":"var(--sub)")+'"></span>'+v+'건 ('+p+'%)</div>'}).join("")+'</div></div>'}).join("");
var a=C.광고,top=Object.keys(a).filter(function(h){return h!="해당 없음"}).sort(function(x,y){return a[y]-a[x]})[0];
return o+'<ul class="ins"><li>광고에서 가장 많이 쓴 근거는 <b>'+top+'</b>예요. 근거 없이 분위기만 보여 주는 광고도 '+(a["해당 없음"]||0)+'건이에요.</li><li>인증 근거는 거의 없어요 → 민감 피부 퍼소나(P4)에게 데이터·인증으로 말하는 자리가 비어 있어요 (해석).</li></ul>'}

function mRun(){var R=ARC.filter(function(r){return r["유형"]=="광고"&&n(r["게재 기간(일)"])>0}),mx=0;R.forEach(function(r){mx=Math.max(mx,n(r["게재 기간(일)"]))});mx=Math.ceil(mx/50)*50;
var W=640,L=80,rh=30,H=BRS.length*rh+30,x=function(v){return L+v/mx*(W-L-16)},all=[],o='<svg viewBox="0 0 '+W+' '+H+'" width="100%" role="img" aria-label="브랜드별 광고 게재 기간">';
for(var g=0;g<=mx;g+=50)o+='<line x1="'+x(g)+'" x2="'+x(g)+'" y1="4" y2="'+(H-22)+'" stroke="var(--ln)"/><text x="'+x(g)+'" y="'+(H-6)+'" text-anchor="middle">'+g+'일</text>';
BRS.forEach(function(b,i){var y=14+i*rh,rs=R.filter(function(r){return r["브랜드"]==b}),v=rs.map(function(r){return n(r["게재 기간(일)"])});if(b!="메디큐브")all=all.concat(v);
o+='<text x="4" y="'+(y+4)+'" style="font-weight:600;fill:'+(b=="메디큐브"?"var(--me)":"var(--tx)")+'">'+esc(b)+'</text>';
if(v.length)o+='<line x1="'+x(med(v))+'" x2="'+x(med(v))+'" y1="'+(y-9)+'" y2="'+(y+9)+'" stroke="var(--tx)" stroke-width="2"/>';
rs.forEach(function(r){o+='<circle class="pt" data-j="'+esc(b)+'|'+esc(r["번호"])+'" cx="'+x(n(r["게재 기간(일)"]))+'" cy="'+y+'" r="6" fill="'+BCOL[b]+'" fill-opacity=".75"><title>'+esc(r["번호"]+" · "+r["게재 기간(일)"]+"일 · "+r["첫 3초 훅 유형"])+'</title></circle>'})});
o+='</svg>';var me=ARC.filter(function(r){return r["브랜드"]=="메디큐브"&&r["유형"]=="광고"}).map(function(r){return n(r["게재 기간(일)"])});
var long=R.filter(function(r){return r["브랜드"]!="메디큐브"&&n(r["게재 기간(일)"])>=50});
return o+'<ul class="ins"><li>점 = 광고 1건, 세로 막대 = 브랜드 중앙값. 점을 누르면 그 광고 카드로 가요.</li><li>메디큐브 중앙값 <b>'+med(me)+'일</b> vs 경쟁사 중앙값 <b>'+med(all)+'일</b>.</li><li>경쟁사 광고 중 50일 넘게 걸려 있는 것 <b>'+long.length+'건</b>: '+long.map(function(r){return'<a href="#" data-j="'+esc(r["브랜드"])+'|'+esc(r["번호"])+'">'+esc(r["브랜드"]+" "+r["번호"])+'('+r["게재 기간(일)"]+'일)</a>'}).join(", ")+' → 오래 걸린 광고는 잘 되는 소재일 가능성이 있어 먼저 볼 후보예요 (해석).</li></ul>'}

var HAND={AX:{a3:{name:"대상 단서 건수",lo:0,hi:6,mid:3.5,low:"좁은 대상",high:"여러 하위 고객",f:function(v){return v+"건"}},a1:{name:"진정 약속 비중",lo:0,hi:40,mid:15,low:"결과",high:"진정",f:function(v){return v+"%"}},a2:{name:"데이터 근거 비중",lo:0,hi:100,mid:50,low:"사람 근거",high:"데이터 근거",f:function(v){return v+"%"}}},
BR:{"메디큐브":{a3:3,a1:0,a2:33},"아누아":{a3:4,a1:33,a2:33},"조선미녀":{a3:5,a1:11,a2:25},"디오디너리":{a3:1,a1:0,a2:60}},
MAPS:{m1:{t:"맵1 대상×약속",x:"a3",y:"a1",use:"누가 어떤 하위 고객에게 어떤 걱정(결과 vs 진정)으로 말을 거는지. P4 민감 피부 자리가 비었는지 볼 때.",read:["메디큐브는 결과 × 좁은 대상 칸이에요. 대상 단서는 스페인어 2건·여성 레이스 1건뿐이고 진정 약속은 없어요 (M-01~M-09).","진정 × 좁은 대상 칸은 비어 있어요. 아누아가 진정 × 여러 하위 고객 칸에 가장 가까워요 (#6, #8, #9).","조선미녀는 대상을 가장 많이 나눠 말하지만 진정 약속은 상세 #18뿐이에요."]},
m2:{t:"맵2 대상×근거",x:"a3",y:"a2",use:"대상을 넓힌 브랜드가 의심을 어떤 근거(사람 vs 데이터)로 푸는지.",read:["대상을 넓힌 조선미녀·아누아는 사람 근거가 많아요.","디오디너리는 대상은 좁지만 수치·임상 같은 데이터 근거가 많아요 (#21, #25, #27).","데이터 × 여러 하위 고객 칸은 비어 있어요."]},
m3:{t:"맵3 약속×근거",x:"a1",y:"a2",use:"어떤 약속(결과 vs 진정)을 어떤 근거로 뒷받침하는지. CJM 3단계 의심 해소와 짝지어 볼 때.",read:["디오디너리는 결과 약속을 데이터로 뒷받침해요.","진정 × 데이터 칸은 비어 있어요. 민감 피부 신중파의 의심을 데이터로 푸는 자리가 비어 있다는 해석이에요 (#9, #45).","메디큐브는 진정 0%, 데이터 근거 33%예요."]}}};
function mPos(){var o='<div class="row" style="margin-bottom:6px"><button data-pm="score" class="'+(MAP.pos=="score"?"on":"")+'">점수 기반 (7곳)</button>'+["m1","m2","m3"].map(function(k){return'<button data-pm="'+k+'" class="'+(MAP.pos==k?"on":"")+'">'+HAND.MAPS[k].t+' (손 배치 4곳)</button>'}).join("")+'</div>';
var W=520,H=380,X0=60,X1=W-20,Y0=H-50,Y1=20,pts=[],xa,ya,side="";
if(MAP.pos=="score"){xa={name:"대상 폭 (1 한 고객 → 5 여러 하위 고객)",lo:0.8,hi:4,mid:3,low:"한 고객에게",high:"여러 하위 고객에게",f:function(v){return v.toFixed(2)}};ya={name:"약속 방향 (1 결과 → 5 진정)",lo:0.8,hi:4,mid:3,low:"결과",high:"진정",f:function(v){return v.toFixed(2)}};
o+='<div class="row" style="margin-bottom:6px"><label>브랜드</label>'+BRS.map(function(b){return'<button data-sb="'+esc(b)+'" class="'+(MAP.show[b]?"on":"")+'">'+esc(b)+'</button>'}).join("")+'</div>';
BRS.forEach(function(b){if(!MAP.show[b])return;var it=SC.filter(function(r){return r["브랜드"]==b}),A=it.map(function(r){return n(r["대상 폭 점수(1~5)"])}).filter(Boolean),
B=it.filter(function(r){return!r["약속 방향 제외 여부"]&&n(r["약속 방향 점수(1~5, 1=결과 5=진정)"])}).map(function(r){return n(r["약속 방향 점수(1~5, 1=결과 5=진정)"])});
if(!A.length||!B.length)return;var ax=A.reduce(function(s,v){return s+v},0)/A.length,by=B.reduce(function(s,v){return s+v},0)/B.length;
pts.push({b:b,x:ax,y:by,nb:B.length,items:it.filter(function(r){return!r["약속 방향 제외 여부"]})})});
side='<b>읽는 법</b><ul class="ins"><li>점 = 브랜드 평균, 작은 점 = 소재 1건. 큰 점을 누르면 그 브랜드 카드로 가요.</li><li>n이 작은 브랜드(4건 등)는 소재 하나만 바뀌어도 위치가 크게 움직여요.</li><li>점수는 한 사람이 매긴 주관 평가예요(score.csv). 성과와는 관계없어요.</li></ul>'+
'<b>지금 위치</b><ul class="ins">'+pts.slice().sort(function(a,b){return b.y-a.y}).map(function(p){return'<li><b style="color:'+BCOL[p.b]+'">'+esc(p.b)+'</b> 대상 '+p.x.toFixed(1)+' · 약속 '+p.y.toFixed(1)+' (n='+p.nb+')</li>'}).join("")+'</ul>'}
else{var M=HAND.MAPS[MAP.pos];xa=HAND.AX[M.x];ya=HAND.AX[M.y];
Object.keys(HAND.BR).forEach(function(b){pts.push({b:b,x:HAND.BR[b][M.x],y:HAND.BR[b][M.y]})});
side='<b>무엇을 보나</b><p class="note">'+M.use+'</p><b>읽히는 것 (해석)</b><ul class="ins">'+M.read.map(function(s){return"<li>"+esc(s)+"</li>"}).join("")+'</ul><p class="note">점선 기준선은 칸을 나누려는 임의 값이에요.</p>'}
var px=function(v){return X0+(v-xa.lo)/(xa.hi-xa.lo)*(X1-X0)},py=function(v){return Y0-(v-ya.lo)/(ya.hi-ya.lo)*(Y0-Y1)};
var s='<svg viewBox="0 0 '+W+' '+H+'" width="100%" role="img" aria-label="포지셔닝 맵"><rect x="'+X0+'" y="'+Y1+'" width="'+(X1-X0)+'" height="'+(Y0-Y1)+'" fill="none" stroke="var(--ln)"/>'+
'<line x1="'+px(xa.mid)+'" x2="'+px(xa.mid)+'" y1="'+Y1+'" y2="'+Y0+'" stroke="var(--sub)" stroke-dasharray="4 4" opacity=".5"/><line x1="'+X0+'" x2="'+X1+'" y1="'+py(ya.mid)+'" y2="'+py(ya.mid)+'" stroke="var(--sub)" stroke-dasharray="4 4" opacity=".5"/>'+
'<text x="'+X0+'" y="'+(Y0+16)+'">← '+xa.low+'</text><text x="'+X1+'" y="'+(Y0+16)+'" text-anchor="end">'+xa.high+' →</text><text x="'+((X0+X1)/2)+'" y="'+(H-8)+'" text-anchor="middle" style="font-weight:600">'+xa.name+'</text>'+
'<text x="'+(X0-6)+'" y="'+(Y0)+'" text-anchor="end">'+ya.low+'</text><text x="'+(X0-6)+'" y="'+(Y1+10)+'" text-anchor="end">'+ya.high+'</text><text transform="translate(14 '+((Y0+Y1)/2)+') rotate(-90)" text-anchor="middle" style="font-weight:600">'+ya.name+'</text>';
if(MAP.pos=="score")pts.forEach(function(p){p.items.forEach(function(r,i){var a=n(r["대상 폭 점수(1~5)"]),c=n(r["약속 방향 점수(1~5, 1=결과 5=진정)"]);if(a&&c)s+='<circle cx="'+(px(a)+((i%3)-1)*5)+'" cy="'+(py(c)+((i%2)?4:-4))+'" r="3" fill="'+BCOL[p.b]+'" opacity=".3"><title>'+esc(r["번호"]+" "+r["대상 폭 근거"]+" / "+r["약속 방향 근거"])+'</title></circle>'})});
var used=[];pts.forEach(function(p){var cx=px(p.x),cy=py(p.y),ly=cy+4;while(used.some(function(u){return Math.abs(u[0]-cx)<70&&Math.abs(u[1]-ly)<13}))ly+=13;used.push([cx,ly]);s+='<g class="pt" data-j="'+esc(p.b)+'|"><circle cx="'+cx+'" cy="'+cy+'" r="'+(p.b=="메디큐브"?11:9)+'" fill="'+BCOL[p.b]+'" stroke="var(--card)" stroke-width="2"><title>'+esc(p.b+" · "+xa.f(p.x)+" / "+ya.f(p.y))+'</title></circle><text x="'+(cx+13)+'" y="'+ly+'" style="fill:var(--tx);font-weight:600">'+esc(p.b)+'</text></g>'});
return o+'<div class="mapg"><div>'+s+'</svg></div><div>'+side+'</div></div>'}
