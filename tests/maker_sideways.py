# the level maker on a phone on its side, and in other styles
from playwright.sync_api import sync_playwright
from lib import *
with sync_playwright() as p:
    b=p.chromium.launch()
    # phone on its side
    ctx=b.new_context(viewport={'width':844,'height':390},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(300);pg.click('#makeb');pg.click('[data-a="mknewbig"]');pg.wait_for_timeout(200)
    tap(pg,0,3);tap(pg,6,3);drag(pg,[(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3)])
    pg.screenshot(path=str(OUT)+'/l_phone.png');ctx.close()
    # styles: Santa Boats and Trams, children's maker
    for skin in ['xboat','xrail','tram','road']:
        ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(skin+':'+str(e)))
        pg.goto(U);pg.evaluate(f"localStorage.setItem('{SAVE_KEY}',JSON.stringify({{prog:{{1:1}},stars:{{}},skin:'{skin}'}}))");pg.reload();pg.wait_for_timeout(300)
        pg.click('#makeb');pg.click('[data-a="mknewkid"]');pg.wait_for_timeout(200)
        tap(pg,0,1);tap(pg,5,4);drag(pg,[(0,1),(1,1),(2,1),(2,2),(2,3),(2,4),(3,4),(4,4),(5,4)])
        tool(pg,'nature');tap(pg,4,1);tap(pg,1,4);tap(pg,4,1)
        tool(pg,'gem');tap(pg,2,3)
        pg.screenshot(path=str(OUT)+f'/s_{skin}.png');ctx.close()
    print('errors',errs)
    b.close()
