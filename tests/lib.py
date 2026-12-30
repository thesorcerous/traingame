# helpers for the level maker tests: tap and drag on the board
from common import *
U=GAME_URI
def geo(pg):
    b=pg.eval_on_selector('#cv','e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width]}');n=pg.evaluate('window.__rail.LV.size');return b[0],b[1],b[2]/n
def pt(pg,x,y):
    L,T,c=geo(pg);return L+c*(x+.5),T+c*(y+.5)
def tap(pg,x,y):pg.mouse.click(*pt(pg,x,y));pg.wait_for_timeout(100)
def drag(pg,cells):
    X,Y=pt(pg,*cells[0]);pg.mouse.move(X,Y);pg.mouse.down()
    for (a,b2) in cells[1:]:
        X2,Y2=pt(pg,a,b2)
        for k in range(1,5):pg.mouse.move(X+(X2-X)*k/4,Y+(Y2-Y)*k/4)
        X,Y=X2,Y2
    pg.mouse.up();pg.wait_for_timeout(150)
def tool(pg,t):pg.click(f'[data-tool="{t}"]');pg.wait_for_timeout(80)
def modal(pg):return pg.evaluate("document.getElementById('modal').classList.contains('on')?document.getElementById('mcard').innerText.replace(/\\n+/g,' | '):''")
def cells(pg):return pg.evaluate('window.__rail.mk.MK.M.cells')
# play the level on screen with Help until it says the track is done, then GO and let lights go when safe-ish
SOLVE="""()=>new Promise(res=>{const R=window.__rail;for(let i=0;i<60;i++)R.hint();
 const V=R.LV,sol=V.solution;R.startRun();const t0=performance.now(),w={},pend=[];
 function tick(){const now=(performance.now()-t0)/1000;R.cueFix();
  for(const tr of R.runs){if(tr.pirate)continue;const wi=w[tr.i]||0;
   if(tr.waitCell&&tr.waitCell.signal.red){const rt=sol&&(sol.rel[tr.i]||[])[wi];if(rt!==undefined&&rt!==null&&now>=rt){tr.waitCell.signal.red=false;pend.push({tr,c:tr.waitCell});w[tr.i]=wi+1}}}
  for(let i=pend.length-1;i>=0;i--){const p=pend[i];if(p.tr.segs.some(g=>g.x===p.c.x&&g.y===p.c.y)){p.c.signal.red=true;pend.splice(i,1)}}
  if(R.mode==='run'&&now<90)requestAnimationFrame(tick);else setTimeout(()=>res({mode:R.mode,t:now}),1200)}
 requestAnimationFrame(tick)})"""
