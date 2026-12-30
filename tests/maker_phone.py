# children's flow on a phone: shed, station, track, play it, win
import pathlib,json
from playwright.sync_api import sync_playwright
from common import *
u=GAME_URI
def geo(pg):
    b=pg.eval_on_selector('#cv','e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width]}');n=pg.evaluate('window.__rail.LV.size');return b[0],b[1],b[2]/n
def pt(pg,x,y):
    L,T,c=geo(pg);return L+c*(x+.5),T+c*(y+.5)
def tap(pg,x,y):pg.touchscreen.tap(*pt(pg,x,y));pg.wait_for_timeout(120)
def drag(pg,cells):
    X,Y=pt(pg,*cells[0]);pg.mouse.move(X,Y);pg.mouse.down()
    for (a,b2) in cells[1:]:
        X2,Y2=pt(pg,a,b2)
        for k in range(1,5):pg.mouse.move(X+(X2-X)*k/4,Y+(Y2-Y)*k/4)
        X,Y=X2,Y2
    pg.mouse.up();pg.wait_for_timeout(150)
def modal(pg):return pg.evaluate("document.getElementById('modal').classList.contains('on')?document.getElementById('mcard').innerText.replace(/\\n+/g,' | '):''")
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(u);pg.wait_for_timeout(400)
    pg.tap('#makeb');pg.tap('[data-a="mknewkid"]');pg.wait_for_timeout(300)
    tap(pg,0,2);tap(pg,5,4)
    drag(pg,[(0,2),(1,2),(2,2),(3,2),(3,3),(3,4),(4,4),(5,4)])
    pg.screenshot(path=str(OUT)+'/k_drawn.png')
    print('cells',json.dumps([c['t']+str(c.get('conns','')) for c in pg.evaluate('window.__rail.mk.MK.M.cells')[12:18]]))
    pg.tap('#mkplay');pg.wait_for_timeout(500);print('modal:',modal(pg));pg.screenshot(path=str(OUT)+'/k_tricky.png')
    pg.tap('[data-a="tr0"]');pg.wait_for_timeout(400);print('modal:',modal(pg))
    print('playing',pg.evaluate('!!window.__rail.LV.made'),pg.inner_text('#lvl'),'|',pg.inner_text('#task'))
    pg.tap('#go');pg.wait_for_timeout(9000);print('after GO modal:',modal(pg));pg.screenshot(path=str(OUT)+'/k_won.png')
    pg.tap('[data-a="mkback"]');pg.wait_for_timeout(300);print('back in maker',pg.evaluate('window.__rail.mk.MK.on'))
    # a tree in the way
    pg.tap('[data-tool="nature"]');tap(pg,2,2)
    pg.tap('#mkplay');pg.wait_for_timeout(600);print('modal:',modal(pg));pg.screenshot(path=str(OUT)+'/k_tree.png')
    pg.tap('[data-a="mkfix"]');pg.wait_for_timeout(800);print('after fix:',modal(pg))
    print('mine',pg.evaluate('window.__rail.mk.mine.length'))
    print('errors',errs)
    b.close()
