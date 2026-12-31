# Does a player's progress on the current main game carry across to the new main game?
# Both versions are served at the same address, so they share the same saved data, as they will on a phone.
# usage: python3 tests/migrate_test.py [OLD main game, default the main game now] [NEW main game, default /tmp/promo/index.html]
#        (make NEW with tests/trial_promote.py)
import json,re,subprocess,time,shutil,pathlib,sys,tempfile
from playwright.sync_api import sync_playwright
from common import ROOT,game,save_key
OLD=game(sys.argv[1] if len(sys.argv)>1 else 'main');NEW=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else '/tmp/promo/index.html')
MIG=tempfile.mkdtemp();KEY=OLD_KEY=save_key(OLD);NEW_KEY=save_key(NEW)   # where each main game keeps progress
srv=subprocess.Popen(['python3','-m','http.server','8765','--bind','127.0.0.1','--directory',MIG],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
URL='http://127.0.0.1:8765/index.html'
BOT=re.search(r'BOT="""(.*?)"""',open(ROOT/'tests'/'play_solutions.py').read(),re.S).group(1)
sols={(S['s'],S['l']):S for S in json.load(open(ROOT/'tests'/'sols.json'))}
LIST="""()=>{const out={};const hs=[...document.querySelectorAll('#levels h3.sh')];
 for(const hd of hs){const t=hd.textContent;let el=hd.nextElementSibling;while(el&&!(el.classList.contains('lk')&&/Finish/.test(el.textContent))&&!el.classList.contains('lg')&&el.tagName!=='H3')el=el.nextElementSibling;
  out[t]=el&&el.classList.contains('lg')?[...el.querySelectorAll('button')].filter(b=>!b.disabled).length:'locked'}return out}"""
def levels(pg):
    pg.evaluate("document.getElementById('title').classList.add('on');document.getElementById('modal').classList.remove('on')");pg.click('#pick');pg.wait_for_timeout(500)
    r=pg.evaluate(LIST);pg.evaluate("document.getElementById('levels').classList.remove('on');document.getElementById('title').classList.add('on')");return r
def state(pg):return pg.evaluate("({save:JSON.parse(localStorage.getItem('"+KEY+"')),names:JSON.parse(localStorage.getItem('my-railway-names')),title:document.getElementById('ttl').textContent,style:document.getElementById('skinb').textContent})")
fails=[]
def check(ok,what):
    print(('ok   ' if ok else 'FAIL ')+what)
    if not ok:fails.append(what)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    shutil.copy(OLD,MIG+'/index.html')
    # --- a new player on today's main game: plays three levels, chooses the canal boats, enters names
    A=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);pa=A.new_page();ea=[];pa.on('pageerror',lambda e:ea.append(str(e)))
    pa.goto(URL);pa.wait_for_timeout(800)
    pa.evaluate("localStorage.setItem('my-railway-names',JSON.stringify({me:'Sam',friends:['Ava','Leo']}))")
    for key in sorted(k for k in sols if k[0]==1)[:3]:
        r=pa.evaluate(BOT,sols[key]);pa.wait_for_timeout(300)
    while 'Boats' not in pa.text_content('#skinb'):pa.click('#skinb');pa.wait_for_timeout(150)
    pa.reload();pa.wait_for_timeout(800)
    beforeA=state(pa);lvA0=levels(pa)
    print('new player before:',beforeA['save']['prog'],len(beforeA['save']['stars']),'stars |',beforeA['title'],'|',beforeA['style'])
    # --- an advanced player: most stages done, sound off, number trains set up, trams
    B=b.new_context(viewport={'width':393,'height':852},device_scale_factor=2);pb=B.new_page();eb=[];pb.on('pageerror',lambda e:eb.append(str(e)))
    pb.goto(URL);pb.wait_for_timeout(600)
    adv={'prog':{'1':21,'2':21,'3':21,'4':21,'7':21,'8':21,'5':14,'6':9},'stars':{f'{s}-{l}':3 if (l%3) else 2 for s in (1,2,3,4,7,8) for l in range(1,21)},'muted':True,'seen':{'1-1':1,'2-1':1},'all':False,'cur':{'s':8,'l':20},'learn':{'what':'numbers','max':20,'lcase':'lower','dots':True},'skin':'tram'}
    pb.evaluate("s=>{localStorage.setItem('"+KEY+"',JSON.stringify(s));localStorage.setItem('my-railway-names',JSON.stringify({me:'Jo',friends:['Max','Bea','Tom']}))}",adv)
    pb.reload();pb.wait_for_timeout(800)
    beforeB=state(pb);lvB0=levels(pb)
    print('advanced player before:',beforeB['save']['prog'],'|',beforeB['title'],'|',beforeB['style'])
    print('   its level list:',lvB0)
    # --- the update arrives: same address, new main game
    shutil.copy(NEW,MIG+'/index.html');KEY=NEW_KEY   # (the new main game may keep progress under a new key)
    for pg in (pa,pb):pg.reload();pg.wait_for_timeout(1200)
    afterA=state(pa);afterB=state(pb);lvA1=levels(pa);lvB1=levels(pb)
    for who,bf,af,l0,l1,errs in (('new player',beforeA,afterA,lvA0,lvA1,ea),('advanced player',beforeB,afterB,lvB0,lvB1,eb)):
        print('--',who)
        check(not errs,'no page errors '+str(errs[:2]))
        for k in ('prog','stars','muted','learn','skin','cur','seen'):
            check(af['save'].get(k)==bf['save'].get(k),f'{k} kept: {str(af["save"].get(k))[:60]}')
        check(af['names']==bf['names'],'names kept: '+str(af['names']))
        check(af['title']==bf['title'],'title kept: '+af['title'])
        check(af['style']==bf['style'],'style kept: '+af['style'])
        if NEW_KEY!=OLD_KEY:check(all(p.evaluate("k=>localStorage.getItem(k)",OLD_KEY) is None for p in (pa,pb)),'progress moved to the new save key and the old key removed')
        done=sum(1 for v in bf['save']['stars'].values() if v>0)
        check(len(af['save'].get('stk',{}))==min(12,done),f"starter stickers: {len(af['save'].get('stk',{}))} for {done} levels finished")
        old_stages={k:v for k,v in l0.items()}
        same=all(l1.get(k)==v for k,v in old_stages.items())
        check(same,'every stage opens exactly as before: '+json.dumps(old_stages))
        print('   new stages:',{k:v for k,v in l1.items() if k not in l0})
    # Roads are now on offer, and Christmas styles in December
    seen=set()
    for i in range(12):
        seen.add(pa.text_content('#skinb'));pa.click('#skinb');pa.wait_for_timeout(120)
    print('styles on offer:',sorted(seen))
    check(any('Roads' in s for s in seen),'Roads can be chosen in the main game')
    b.close()
finally:
    srv.terminate()
print('FAILED' if fails else 'ALL PASS')
