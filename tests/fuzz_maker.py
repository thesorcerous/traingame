# tap, drag and pick tools at random in the level maker, checking the level still saves, loads and can be checked
# usage: python3 tests/fuzz_maker.py [styles, e.g. rail,hboat,road] [actions per style, default 250]
import random,json,sys
from playwright.sync_api import sync_playwright
from lib import *
random.seed(7)
CHECK="""()=>{const K=window.__rail.mk,M=K.MK.M;const a=K.encodeMade(M),D=K.decodeMade(a);if(!D)return 'decode failed';const b=K.encodeMade(D);if(a!==b)return 'round trip differs';
 const V=K.madeToLV(D,K.madeDescs(D),true);K.solveLevel(V,{budget:20000});return 'ok'}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    STY=sys.argv[1].split(',') if len(sys.argv)>1 else ['rail','boat','road','tram'];N=int(sys.argv[2]) if len(sys.argv)>2 else 250
    for skin,kid in ((s,i%2==0) for i,s in enumerate(STY)):   # children's and grown-ups' makers in turn
        ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(U);pg.evaluate("skin=>localStorage.setItem('"+SAVE_KEY+"',JSON.stringify({prog:{1:21,2:21,3:21,4:21,7:21,8:21,5:21,10:21,11:21,6:41},stars:{},skin,all:true}))",skin);pg.reload();pg.wait_for_timeout(500);pg.click('#makeb');pg.click('[data-a="mknewkid"]' if kid else '[data-a="mknewbig"]');pg.wait_for_timeout(200)
        tools=pg.evaluate("[...document.querySelectorAll('.tool')].map(b=>b.dataset.tool)")
        bad=[];n=pg.evaluate('window.__rail.LV.size')
        for i in range(N):
            r=random.random()
            if r<.12:
                t=random.choice(tools);pg.evaluate(f"document.querySelector('[data-tool=\"{t}\"]').click()")
            elif r<.55:
                tap(pg,random.randrange(n),random.randrange(n))
            elif r<.9:
                x,y=random.randrange(n),random.randrange(n);path=[(x,y)]
                for k in range(random.randint(1,7)):
                    d=random.choice([(1,0),(-1,0),(0,1),(0,-1)]);x=min(n-1,max(0,x+d[0]));y=min(n-1,max(0,y+d[1]));path.append((x,y))
                drag(pg,path)
            elif r<.95:pg.evaluate("document.getElementById('mkundo').click()")
            else:
                pg.evaluate("document.getElementById('modal').classList.remove('on')")
            if pg.evaluate("document.getElementById('modal').classList.contains('on')"):pg.evaluate("document.getElementById('modal').classList.remove('on')")
            if i%25==0:
                res=pg.evaluate(CHECK)
                if res!='ok':bad.append((i,res))
            if errs:break
        st=pg.evaluate("(()=>{const M=window.__rail.mk.MK.M;const c={};M.cells.forEach(e=>c[e.t]=(c[e.t]||0)+1);return {trains:M.trains.length,pir:M.pir.length,cells:c}})()")
        print('kid' if kid else 'grown-up','actions',i+1,'problems',bad[:3],'errors',errs[:2]);print('   board at the end',st)
        # finally a full check and play attempt must not throw
        pg.evaluate("document.getElementById('mkcheck').click()" if not kid else "document.getElementById('mkplay').click()");pg.wait_for_timeout(3000)
        print('   check said:',modal(pg)[:120],'errors',errs[:2])
        ctx.close()
    b.close()
