# the grown-ups' level maker: a pirate loop with a train across it, and the other grown-up tools
import json
from playwright.sync_api import sync_playwright
from lib import *
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(400)
    pg.click('#makeb');pg.click('[data-a="mknewbig"]');pg.wait_for_timeout(200)
    # pirate loop round columns 2-4, rows 1-5, then a train across it on row 3
    tool(pg,'pirate');drag(pg,[(2,1),(3,1),(4,1),(4,2),(4,3),(4,4),(4,5),(3,5),(2,5),(2,4),(2,3),(2,2),(2,1)])
    print('pirate loop ok:',pg.evaluate("window.__rail.LV.pirates.length"),'pirate entries',pg.evaluate("JSON.stringify(window.__rail.mk.MK.M.pir)"))
    tool(pg,'train');tap(pg,0,3);tap(pg,6,3)
    tool(pg,'track');drag(pg,[(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3)])
    c=cells(pg);print('crossings:',[c[3*7+x]['t']+str(c[3*7+x].get('pl','')) for x in (2,4)])
    pg.click('#mkcheck');pg.wait_for_timeout(1500);print('no light yet:',modal(pg))
    pg.click('[data-a="close"]');tool(pg,'light');tap(pg,1,3)
    pg.click('#mkcheck');pg.wait_for_timeout(2500);print('with a light:',modal(pg))
    pg.screenshot(path=str(OUT)+'/g_pirates.png')
    pg.click('[data-a="mkgo"]');pg.wait_for_timeout(300);r=pg.evaluate(SOLVE);print('pirates played:',r['mode'])
    pg.click('[data-a="mkback"]');pg.wait_for_timeout(200)
    # --- portals: a second train goes in one portal and out of its twin ---
    tool(pg,'train');tap(pg,0,0);tap(pg,6,6)
    tool(pg,'portal');tap(pg,1,0)
    pg.click('#mkcheck');pg.wait_for_timeout(600);print('one portal:',modal(pg));pg.click('[data-a="close"]')
    tap(pg,6,5)
    c=cells(pg);print('portals open:',c[1]['open'],c[5*7+6]['open'])
    pg.click('#mkcheck');pg.wait_for_timeout(2500);print('portals check:',modal(pg))
    if 'Fix it' in modal(pg):pg.click('[data-a="mkfix"]');pg.wait_for_timeout(2500);print('  after fix:',modal(pg))
    pg.screenshot(path=str(OUT)+'/g_portals.png')
    # --- tunnel over bolted track, then check again ---
    if 'Yes' in modal(pg) or 'Not' in modal(pg):pg.click('[data-a="close"]')
    tool(pg,'tunnel');tap(pg,5,3)
    print('tunnel:',cells(pg)[3*7+5].get('tun'),'hills',pg.evaluate('window.__rail.LV.tunnels.length'))
    # --- an open pirate track is reported ---
    tool(pg,'rubber');tap(pg,3,1);pg.click('#mkcheck');pg.wait_for_timeout(600);print('broken loop:',modal(pg))
    pg.click('[data-a="close"]');pg.click('#mkundo');pg.wait_for_timeout(100)
    pg.evaluate("document.getElementById('tools').scrollLeft=1000");pg.wait_for_timeout(100);pg.screenshot(path=str(OUT)+'/g_toolscroll.png')
    print('errors',errs)
    b.close()
