# play the Grown-ups' witch levels like a quick (not superhuman) person: build the track with Help, GO, and when the
# usage: python3 tests/bot_grownups_witch.py GAME_WITH_HOOKS STYLE LEVELS(e.g. 5,10,15) [through|natural|none] [6|13]
# pumpkin lands wait 2.6s, then draw the way round with a finger at 4 squares a second.
#   style 'through': from the square before the way round starts to the square after it ends
#   style 'natural': from the square where it starts to the square where it ends (relies on the pumpkin side going first)
#   style 'none': draw nothing; measure how long there was, and check the train hits the pumpkin and Try again puts it back
import pathlib,sys,json
from playwright.sync_api import sync_playwright
from common import save_key
U=pathlib.Path(sys.argv[1]).resolve().as_uri();skin=sys.argv[2];lv=[int(x) for x in sys.argv[3].split(',')]
style=sys.argv[4] if len(sys.argv)>4 else 'through'
stage=int(sys.argv[5]) if len(sys.argv)>5 else 6   # 13: the children's Witch's Spell (everything waits; press GO after)
DX=[0,1,0,-1];DY=[-1,0,1,0]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.evaluate(f"localStorage.setItem('{save_key(sys.argv[1])}',JSON.stringify({{prog:{{1:21}},stars:{{}},skin:'{skin}',muted:true}}))")
    pg.clock.install();pg.reload();pg.clock.run_for(800);pg.evaluate("document.getElementById('title').classList.remove('on')")
    pg.clock.pause_at(pg.evaluate("Date.now()")+50)   # from here on time only moves when we say (not while the page is being asked things)
    won=0;out=[];bad=[];spare=[]
    for l in lv:
        pg.evaluate(f"window.__rail.loadLevel({stage},{l},true);document.getElementById('modal').classList.remove('on');for(let i=0;i<400;i++)window.__rail.hint();document.getElementById('toast').classList.remove('on')")
        pg.clock.run_for(300);pg.evaluate("window.__rail.startRun()")
        cs=pg.evaluate("window.__H.cs()");r=pg.evaluate("(()=>{const r=document.getElementById('cv').getBoundingClientRect();return [r.left,r.top]})()")
        pt=lambda c:(r[0]+(c[0]+.5)*cs,r[1]+(c[1]+.5)*cs)
        t=0;land=None;done=False;sp=None;enter=None
        while t<90000:
            pg.clock.run_for(50);t+=50
            m=pg.evaluate("window.__W.mode()")
            sp=pg.evaluate("window.__W.sp()") or sp
            if sp and sp['changed'] and land is None:
                land=t;fix=sp['fix'];a=fix[0];R=fix[-1]
                pre=[a[0]+DX[a[2][0]],a[1]+DY[a[2][0]]];post=[R[0]+DX[R[2][1]],R[1]+DY[R[2][1]]]
                cells=[pre]+[f[:2] for f in fix]+[post] if style=='through' else [f[:2] for f in fix]
            if land is not None and enter is None:
                rs=pg.evaluate("window.__W.runs()")
                if any(a[:2] in tr['segs'] for tr in rs):enter=t
            if land is not None and not done and style!='none' and t-land>=(2600 if stage==6 else 1000):
                pg.mouse.move(*pt(cells[0]));pg.mouse.down()
                for c in cells[1:]:
                    pg.clock.run_for(250);t+=250
                    x,y=pt(c);pg.mouse.move(x,y,steps=3)
                pg.mouse.up();done=True
                if stage==13:pg.clock.run_for(300);t+=300;pg.evaluate("document.getElementById('go').click()")
            if m not in ('run','spell'):break
        pg.clock.run_for(1500);t+=1500   # the Oops! or Hooray! box comes a moment later
        m=pg.evaluate("window.__W.mode()");msg=pg.evaluate("document.getElementById('mcard').innerText.slice(0,90)")
        info=dict(l=l,mode=m,land=land and land/1000,plen=sp and len(sp['fix'])-2,ob=sp and sp['ob'],spare=(enter-land)/1000 if land and enter else None)
        if land and enter:
            need=2.6+.25*((len(sp['fix'])-2)+4);spare.append(round((enter-land)/1000-need,2))
        if style=='none':
            ok=(m=='crashed' and ('pumpkin' in msg or 'bumped into' in msg))
            if ok:   # Try again: the pumpkin goes, and the witch comes again
                pg.evaluate("document.querySelector('[data-a=retry]').click()");pg.clock.run_for(300)
                X=sp and pg.evaluate(f"window.__W.cell({sp['x']},{sp['y']})")
                ok=X['t']!='ob' and pg.evaluate("window.__W.mode()")=='edit'
            won+=ok
            if not ok:bad.append((info,msg))
        else:
            if m=='won':won+=1
            else:bad.append((info,msg))
        out.append(info)
    print(skin,style,'ok',won,'of',len(lv),'| spare seconds after the model (min, median):',min(spare) if spare else None,sorted(spare)[len(spare)//2] if spare else None)
    print('no witch:',[o['l'] for o in out if not o['land']],'| scenery moves:',sum(1 for o in out if o['ob']),'| way round squares:',sorted(set(o['plen'] for o in out if o['plen'] is not None)))
    for x in bad[:6]:print('  BAD',x)
    print('errors',errs[:3]);b.close()
