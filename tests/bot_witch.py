# play Witch's Spell levels: build the track with Help, GO, wait for the witch, build the way round with Help, GO again
# usage: python3 tests/bot_witch.py GAME_WITH_HOOKS STYLE [levels, e.g. 1,2,3; default 1-40] [go]
import pathlib,sys,json
from playwright.sync_api import sync_playwright
from common import save_key
U=pathlib.Path(sys.argv[1]).resolve().as_uri();skin=sys.argv[2];lv=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else list(range(1,41))
go=len(sys.argv)>4 and sys.argv[4]=='go'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.evaluate(f"localStorage.setItem('{save_key(sys.argv[1])}',JSON.stringify({{prog:{{1:21}},stars:{{}},skin:'{skin}',muted:true}}))")
    pg.clock.install();pg.reload();pg.clock.run_for(800);pg.evaluate("document.getElementById('title').classList.remove('on')")
    pg.clock.pause_at(pg.evaluate("Date.now()")+50)
    won=0;kinds={'pumpkin':0,'scenery':0,'none':0};bad=[]
    for l in lv:
        pg.evaluate(f"window.__rail.loadLevel(13,{l},true);document.getElementById('modal').classList.remove('on');for(let i=0;i<80;i++)window.__rail.hint()")
        if go:pg.evaluate("window.__W.setSpell('go')")
        pg.clock.run_for(1700);pg.evaluate("window.__rail.startRun()")
        sp=None;built=False
        for k in range(160):
            pg.clock.run_for(150)
            m=pg.evaluate("window.__W.mode()");sp=pg.evaluate("window.__W.sp()")
            if sp and sp['changed'] and not built:
                for i in range(12):pg.evaluate("window.__rail.hint()")
                built=True
                if m=='spell':pg.evaluate("document.getElementById('go').click()")
            if m not in ('run','spell'):break
        m=pg.evaluate("window.__W.mode()")
        kinds['none' if not sp else 'scenery' if sp['ob'] else 'pumpkin']+=1
        if m=='won':won+=1
        else:bad.append((l,m,sp,pg.evaluate("document.getElementById('mcard').innerText.slice(0,120)")))
    print(skin,'go' if go else 'wait','won',won,'of',len(lv),kinds,bad[:3],'errors',errs[:2]);b.close()
