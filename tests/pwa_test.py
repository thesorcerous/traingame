# both versions as installable apps: each has its own service worker, manifest and offline copy, and still loads offline
# usage: python3 tests/pwa_test.py   (serves the repository's folder itself, on port 8765)
from playwright.sync_api import sync_playwright
import json,subprocess,time
from common import ROOT
srv=subprocess.Popen(['python3','-m','http.server','8765','--bind','127.0.0.1','--directory',str(ROOT.parent)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
BASE=f'http://localhost:8765/{ROOT.name}/'
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(); pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    out={}
    for name,url in (('main',BASE),('beta',BASE+'beta/')):
        pg.goto(url); pg.wait_for_timeout(1500)
        pg.reload(); pg.wait_for_timeout(800)   # second load is controlled by the service worker
        out[name]={
         'title':pg.title(),
         'controller':pg.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL"),
         'manifest':pg.evaluate("fetch(document.querySelector('link[rel=manifest]').href).then(r=>r.json()).then(m=>m.id+' | '+m.name+' | '+m.start_url+' | '+m.scope)"),
         'caches':pg.evaluate("caches.keys()"),
         'started':pg.evaluate("!!window.__rail")}
    regs=pg.evaluate("navigator.serviceWorker.getRegistrations().then(rs=>rs.map(r=>r.scope))")
    # offline: both still load from their own saved copies
    ctx.set_offline(True)
    for name,url in (('main',BASE),('beta',BASE+'beta/')):
        pg.goto(url); pg.wait_for_timeout(1200)
        out[name]['offline_title']=pg.title(); out[name]['offline_started']=pg.evaluate("!!window.__rail")
    ctx.set_offline(False)
    print(json.dumps(out,indent=1)); print('registrations',regs); print('errors',errs)
srv.terminate()
