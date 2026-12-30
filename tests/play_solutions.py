# play the checker's solutions (tests/sols.json, from make_solutions.js) in the real game, with a bot that taps lights
# at the planned times. usage: python3 tests/play_solutions.py STYLE [OFFSET 0-25]  (every 26th level from OFFSET)
import json,sys,pathlib
from playwright.sync_api import sync_playwright
from common import *
sols=json.load(open(ROOT/'tests'/'sols.json'))
u=GAME_URI
BOT="""(S)=>new Promise(res=>{const R=window.__rail;R.loadLevel(S.s,S.l,true);const V=R.LV;
 for(const q of S.set){const c=V.cells[q[0]];if(q[1]==='conns')c.conns=q[2].slice();else if(q[1]==='rot'){c.rot=q[2];c.conns=q[3].slice()}else c.sel=q[2]}
 R.startRun();const t0=performance.now(),w={},pend=[];
 function tick(){const now=(performance.now()-t0)/1000;R.cueFix();
  for(const tr of R.runs){if(tr.pirate)continue;const wi=w[tr.i]||0;
   if(tr.waitCell&&tr.waitCell.signal.red){const rt=(S.rel[tr.i]||[])[wi];if(rt!==undefined&&rt!==null&&now>=rt){tr.waitCell.signal.red=false;pend.push({tr,c:tr.waitCell});w[tr.i]=wi+1}}}
  for(let i=pend.length-1;i>=0;i--){const p=pend[i];if(p.tr.segs.some(g=>g.x===p.c.x&&g.y===p.c.y)){p.c.signal.red=true;pend.splice(i,1)}}
  if(R.mode==='run'&&now<150)requestAnimationFrame(tick);else res({mode:R.mode,t:now,msg:(document.getElementById('mcard').textContent||'').slice(0,90)})}
 requestAnimationFrame(tick)})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(u);pg.evaluate("localStorage.setItem('"+SAVE_KEY+"',JSON.stringify({prog:{1:21,2:21,3:21,4:21,7:21,8:21,5:21,10:21,11:21,6:41},stars:{},skin:'"+sys.argv[1]+"',all:true}))");pg.reload();pg.wait_for_timeout(500);pg.evaluate("document.getElementById('title').classList.remove('on')")
    won=0;fails=[]
    for S in sols[int(sys.argv[2])::26]:
        r=pg.evaluate(BOT,S)
        if r['mode']=='won':won+=1
        else:
            pg.wait_for_timeout(1300);msg=pg.evaluate("document.getElementById('mcard').textContent.slice(0,100)")
            fails.append((S['s'],S['l'],r['mode'],round(r['t'],1),msg))
        pg.evaluate("document.getElementById('modal').classList.remove('on')")
    print('won',won,'of',len(sols[int(sys.argv[2])::26]));[print('FAIL',f) for f in fails];print('errors',errs[:3])
    b.close()
