# make a copy of the game with test hooks, for the bots and for sample pictures (the real game has none):
#   window.__T  the home screen, where each train is, a still of the board, the words in any style
#   window.__OB draw one piece of (Halloween) scenery on its own
#   window.__H  draw a still of the board (optionally with extra drawing on top), set the time
#   window.__W  the witch: where she is going, the way round, the trains' squares ahead
# usage: python3 tests/add_hooks.py [GAME: beta|main|path] [OUT, default tests/out/hooks.html]
import sys,pathlib
from common import *
src=game(sys.argv[1] if len(sys.argv)>1 else None);out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else OUT/'hooks.html'
h=src.read_text()
def R(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:60]);h=h.replace(a,b)
R("function titleList(){","window.__T={list:()=>titleList(),t:()=>tNow};function titleList(){")
mark='/* ---------- overlays ---------- */'
R(mark,r"""window.__T.draw=t=>{tNow=t;drawTitle();return tcv.toDataURL('image/png')};
window.__T.pos=tr=>{const p=trainPos(tr,tr.s),q=trainPos(tr,Math.max(0,tr.s-CAR*(tr.cars||1)));return {x:p.x,y:p.y,tx:q.x,ty:q.y,pirate:!!tr.pirate,name:vf(tr).name}};
window.__T.snap=()=>({img:document.getElementById('cv').toDataURL('image/png'),cs,W:document.getElementById('cv').width,runs:runs.map(window.__T.pos)});
window.__T.W=(k,s)=>{const keep=SK;SK=SKINS[k];const r=W(s);SK=keep;return r};window.__T.skins=()=>Object.keys(SKINS).filter(skinOK);
if(typeof autumnTree==='function')window.__OB=(fn,v,S,bg)=>{const cv=document.createElement('canvas');withCanvas(cv,S,()=>{ctx.fillStyle=bg;ctx.fillRect(0,0,S,S);scene({x:0,y:0,deco:v},{tree:autumnTree,patch:pumpkinPatch,toad:toadstools,scare:scarecrow,house:spookyHouse,hay:hayPumpkins,pond:leafyPond,fountain:leafyFountain,crate:pumpkinCrate,stall:toffeeStall,giant:giantPumpkin}[fn])});return cv.toDataURL('image/png')};
window.__H={frame:fn=>{render(0);ctx.setTransform(dpr,0,0,dpr,0,0);if(fn)fn({ctx,cs,witchSprite,spellSwirl,LV,tNow});return document.getElementById('cv').toDataURL('image/png')},
 setT:t=>{tNow=t},toast:m=>toast(m),render:()=>render(0),cs:()=>cs,inHalloween:d=>inHalloween(new Date(d))};
if(typeof spellAhead==='function')window.__W={t:()=>SP?SP.t:null,sp:()=>SP&&{phase:SP.phase,changed:SP.changed,go:SP.go,x:SP.X.x,y:SP.X.y,ob:SP.ob?[SP.ob.x,SP.ob.y]:null,mob:SP.mover?SP.mover.ob:null,fix:SP.fix.map(f=>[f.c.x,f.c.y,f.conns.slice()])},mode:()=>mode,setSpell:v=>{LV.spell=v},lead:n=>spellLeadSq(SPEED*(LV.expert?1.35:1)*(LV.speed||1),n),runs:()=>runs.filter(t=>!t.pirate).map(t=>({i:t.i,s:t.s,n:t.segs.length,state:t.state,segs:t.segs.map(g=>[g.x,g.y])})),diag:()=>runs.filter(t=>!t.pirate).map(tr=>{const A=spellAhead(tr),P=LV.paths[tr.i];return {s:tr.s,n:P.length,state:tr.state,ahead:A.map((o,j)=>{const X=o.c,a=j?A[j-1].c:null;return [X.x,X.y,X.t,X.conns.length,!!X.gem,!!(a&&spellRedraw(a)),spellPlain(X),j>=1?A.slice(0,j).map((_,i)=>spellRedraw(A[i].c)&&spellDetour(A,i,j,true)?i:-1).filter(i=>i>=0):null]})}}),cell:(x,y)=>{const c=cellAt(x,y);return {t:c.t,ob:c.ob,conns:c.conns.slice()}}};
"""+mark)
out.write_text(h);print('made',out)
