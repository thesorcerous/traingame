# Safari (iPhone and iPad) draws a dashed line along a curve as a solid line. In Chrome, this counts every dashed stroke
# along a curve, mid-run in a few levels of each stage, in each style, and which drawing function made it. Expect only
# 'render' (the board's own road lines and ripples, already drawn as short straight steps) and, in boats, the willow
# tree ('stk'). Anything else new needs the same short-steps treatment.
# usage: python3 tests/safari_scan.py [styles, default rail,tram,boat,road] [stages, default 1,2,3,4,7,8,5,10,11,6,13]
import json,sys
from playwright.sync_api import sync_playwright
from common import *
INIT=r"""(()=>{const P=CanvasRenderingContext2D.prototype,st=P.stroke,bp=P.beginPath;
 for(const f of ['arc','arcTo','quadraticCurveTo','bezierCurveTo','ellipse']){const o=P[f];P[f]=function(){this.__curvy=true;return o.apply(this,arguments)}}
 P.beginPath=function(){this.__curvy=false;return bp.apply(this,arguments)};
 window.__sites={};
 P.stroke=function(){if(this.__curvy&&this.getLineDash().length){const m=/at (\S+)/.exec((new Error().stack.split('\n')[2]||''));const k=m?m[1]:'?';window.__sites[k]=(window.__sites[k]||0)+1;
   const d=this.getLineDash();this.setLineDash([]);st.apply(this,arguments);this.setLineDash(d);return}
  return st.apply(this,arguments)};})()"""
STY=sys.argv[1].split(',') if len(sys.argv)>1 else ['rail','tram','boat','road']
STG=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [1,2,3,4,7,8,5,10,11,6,13]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script(INIT);pg.goto(GAME_URI);pg.clock.install()
    for skin in STY:
        pg.evaluate(f"localStorage.setItem('{SAVE_KEY}',JSON.stringify({{prog:{{1:21,2:21,3:21,4:21,7:21,8:21,5:21,10:21,11:21,6:41}},stars:{{}},skin:'{skin}',all:true}}))")
        pg.reload();pg.clock.run_for(600);pg.evaluate("document.getElementById('title').classList.remove('on')")
        sk={}
        for s in STG:
            for l in (1,7,14,20):
                pg.evaluate(f"window.__rail.loadLevel({s},{l},true);document.getElementById('modal').classList.remove('on');window.__sites={{}}");pg.clock.run_for(120)
                pg.evaluate("for(let i=0;i<60;i++)window.__rail.hint()");pg.clock.run_for(120)
                pg.evaluate("window.__rail.startRun()");pg.clock.run_for(1500)          # mid-run: trains, boats, cars, pirates moving
                for k,v in pg.evaluate("window.__sites").items():sk[k]=sk.get(k,0)+v
                pg.evaluate("document.getElementById('modal').classList.remove('on')")
        print(skin,'dashed strokes along curves, by caller:',sk)
    print('page errors',errs[:3])
    b.close()
