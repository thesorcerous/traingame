# the level maker on a tablet, upright and on its side: two trains crossing, then play it
import json
from playwright.sync_api import sync_playwright
from lib import *
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,vh,name in [(820,1180,'tab_port'),(1180,820,'tab_land')]:
        ctx=b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=2,has_touch=True)
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(U);pg.wait_for_timeout(400)
        pg.click('#makeb');pg.click('[data-a="mknewbig"]');pg.wait_for_timeout(300)
        # train A along row 3, train B down column 3
        tap(pg,0,3);tap(pg,6,3);tool(pg,'train');tap(pg,3,0);tap(pg,3,6)
        tool(pg,'track');drag(pg,[(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3)])
        drag(pg,[(3,0),(3,1),(3,2),(3,3),(3,4),(3,5),(3,6)])
        drag(pg,[(2,3),(2,4)])                     # a branch: points at (2,3)
        tool(pg,'light');tap(pg,3,2)
        tool(pg,'spin');tap(pg,1,3)
        tool(pg,'hide');drag(pg,[(4,3),(5,3)])
        tool(pg,'gem');tap(pg,5,3);tap(pg,3,5)
        cs=cells(pg);n=7
        print(name,'pieces:',{f'{x},{y}':cs[y*n+x]['t']+('/hide' if cs[y*n+x].get('hide') else '')+('/sig' if cs[y*n+x].get('sig') else '') for (x,y) in [(1,3),(2,3),(3,3),(3,2),(4,3),(5,3),(2,4)]})
        pg.screenshot(path=str(OUT)+f'/{name}_maker.png')
        pg.click('#mkcheck');pg.wait_for_timeout(1500);print(' check:',modal(pg))
        pg.click('[data-a="mkgo"]');pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT)+f'/{name}_play.png')
        r=pg.evaluate(SOLVE);print(' played:',r,modal(pg)[:60])
        # share: no share sheet in this browser, so the link card appears
        pg.click('[data-a="mkshareplay"]');pg.wait_for_timeout(300);link=pg.input_value('#shl');print(' link length',len(link),link[-30:])
        pg.click('[data-a="copylink"]');pg.wait_for_timeout(200)
        # open the link somewhere else
        ctx2=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);pg2=ctx2.new_page();pg2.on('pageerror',lambda e:errs.append('2:'+str(e)))
        pg2.goto(link);pg2.wait_for_timeout(600);print(' opened link:',modal(pg2),'| hash now:',pg2.evaluate('location.hash'))
        pg2.click('[data-a="ok"]');r2=pg2.evaluate(SOLVE);print(' friend played:',r2)
        pg2.screenshot(path=str(OUT)+f'/{name}_friend.png')
        print(' friend keeps',pg2.evaluate('window.__rail.mk.mine.map(r=>r.title+":"+r.mine)'))
        print(' errors',errs)
        ctx.close();ctx2.close()
    b.close()
