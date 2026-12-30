# play number bonds levels 1-40 with Help's track, at speed, in each style; every one must be won, and every sum toasted
# usage: python3 tests/bot_bonds.py GAME STYLES(e.g. rail,hboat)
import pathlib,sys
from playwright.sync_api import sync_playwright
from common import save_key
U=pathlib.Path(sys.argv[1]).resolve().as_uri();skins=sys.argv[2].split(',')
with sync_playwright() as p:
    b=p.chromium.launch()
    for sk in skins:
        pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(U);pg.evaluate(f"localStorage.setItem('{save_key(sys.argv[1])}',JSON.stringify({{prog:{{1:21}},stars:{{}},skin:'{sk}',muted:true}}))")
        pg.clock.install();pg.reload();pg.clock.run_for(800);pg.evaluate("document.getElementById('title').classList.remove('on')")
        pg.evaluate("window.__toasts=[];const t=document.getElementById('toast');new MutationObserver(()=>{if(t.textContent)window.__toasts.push(t.textContent)}).observe(t,{childList:true,characterData:true,subtree:true})")
        won=0;bad=[]
        for l in range(1,41):
            pg.evaluate(f"window.__toasts.length=0;window.__rail.loadLevel(12,{l},true);document.getElementById('modal').classList.remove('on');for(let i=0;i<80;i++)window.__rail.hint()")
            pg.evaluate("window.__rail.startRun()")
            for k in range(60):
                pg.clock.run_for(500)
                if pg.evaluate("window.__rail.mode")!='run':break
            m=pg.evaluate("window.__rail.mode");sums=pg.evaluate("window.__rail.LV.trains.map(t=>t.friend.sum)");ts=pg.evaluate("window.__toasts.slice()")
            last=pg.evaluate("document.getElementById('toast').textContent")
            if m=='won' and all(s in last for s in sums):won+=1
            else:bad.append((l,m,sums,last,pg.evaluate("document.getElementById('mcard').innerText.slice(0,120)")))
        print(sk,'won',won,'of 40',bad[:3],'errors',errs[:2]);pg.close()
    b.close()
