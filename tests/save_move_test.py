# The main game used to keep progress under a key with a child's name in it. Check that the main game now moves progress
# from such an old key to its own key (once), removes the old key and leaves everything else alone, and that the test
# version copies progress from the main game (old key or new) on its first run without removing anything.
# The old key here uses a made-up name; the game finds old keys by their shape, not by the name.
# usage: python3 tests/save_move_test.py [MAIN: main|path] [BETA: beta|path] [first part of the old key, default sams]
import json,subprocess,time,shutil,tempfile,sys,pathlib
from playwright.sync_api import sync_playwright
from common import game,save_key
MAIN=game(sys.argv[1] if len(sys.argv)>1 else 'main');BETA=game(sys.argv[2] if len(sys.argv)>2 else 'beta')
WHO=sys.argv[3] if len(sys.argv)>3 else 'sams'
NEW=save_key(MAIN);BKEY=save_key(BETA);OLD2=WHO+'-railway-v2';OLD1=WHO+'-railway-v1'
D=pathlib.Path(tempfile.mkdtemp());(D/'beta').mkdir();shutil.copy(MAIN,D/'index.html');shutil.copy(BETA,D/'beta'/'index.html');(D/'blank.html').write_text('<!DOCTYPE html><title>blank</title>')
srv=subprocess.Popen(['python3','-m','http.server','8766','--bind','127.0.0.1','--directory',str(D)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
U='http://127.0.0.1:8766/'
PROG={'prog':{'1':21,'2':6},'stars':{'1-1':3,'1-2':2,'2-1':1},'clocks':{},'best':{},'gclock':False,'muted':True,'seen':{'1-1':1},'all':False,'cur':None,
      'learn':{'what':'numbers','max':20,'lcase':'lower','dots':False}}
EARLY={'prog':{'1':3},'stars':{'1-1':1},'clocks':{},'best':{},'gclock':False,'muted':False,'seen':{},'all':False,'cur':None}
V1={'unlocked':7,'stars':{'1':3,'2':2},'muted':True}
OTHER={'my-railway-names':json.dumps({'me':'Jo','friends':['Max']}),'my-railway-levels':'[]','another-game-best':'42'}
LIST="""()=>{const out={};const hs=[...document.querySelectorAll('#levels h3.sh')];
 for(const hd of hs){const t=hd.textContent;let el=hd.nextElementSibling;while(el&&!(el.classList.contains('lk')&&/Finish/.test(el.textContent))&&!el.classList.contains('lg')&&el.tagName!=='H3')el=el.nextElementSibling;
  out[t]=el&&el.classList.contains('lg')?[...el.querySelectorAll('button')].filter(b=>!b.disabled).length:'locked'}return out}"""
fails=[]
def check(ok,what):
    print('ok  ' if ok else 'FAIL',what)
    if not ok:fails.append(what)
def open_with(b,path,items):
    """a new device with these things already saved, then open the game at path"""
    ctx=b.new_context(viewport={'width':393,'height':852});pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U+'blank.html');pg.evaluate("o=>{for(const k in o)localStorage.setItem(k,o[k])}",{k:(v if isinstance(v,str) else json.dumps(v)) for k,v in items.items()})
    pg.goto(U+path);pg.wait_for_timeout(1200);return ctx,pg,errs
def stored(pg):return pg.evaluate("()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
def levels(pg):
    pg.evaluate("document.getElementById('title').classList.add('on');document.getElementById('modal').classList.remove('on')");pg.click('#pick');pg.wait_for_timeout(400)
    r=pg.evaluate(LIST);pg.evaluate("document.getElementById('levels').classList.remove('on');document.getElementById('title').classList.add('on')");return r
def first(d):return dict(list(d.items())[:3])
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    print('== main game, progress under an old key (v2)')
    ctx,pg,errs=open_with(b,'',dict(OTHER,**{OLD2:PROG}));st=stored(pg);s=json.loads(st.get(NEW,'null') or 'null')
    check(s is not None and all(s.get(k)==PROG[k] for k in ('prog','stars','muted','learn','seen')),'progress moved to the new key: '+str(s and s.get('prog')))
    check(OLD2 not in st,'the old key has gone')
    check(all(st.get(k)==v for k,v in OTHER.items()),'names, made levels and other things saved on the device left alone')
    lv=levels(pg);check(lv.get('Stage 1: Track Builder')==20 and lv.get('Stage 2: Twisty Track')==6,'the level list shows it: '+str(first(lv)))
    pg.reload();pg.wait_for_timeout(1000);lv2=levels(pg);st2=stored(pg)
    check(lv2==lv and OLD2 not in st2,'and again after reloading');check(not errs,'no page errors '+str(errs[:2]));ctx.close()
    print('== main game, progress from the very first version (v1)')
    ctx,pg,errs=open_with(b,'',{OLD1:V1});st=stored(pg);s=json.loads(st.get(NEW,'null') or 'null')
    check(s is not None and s.get('prog',{}).get('1')==7 and s.get('stars',{}).get('1-1')==3 and s.get('stars',{}).get('1-2')==2 and s.get('muted') is True,'converted and moved: '+str(s and s.get('prog')))
    check(OLD1 not in st,'the old key has gone');lv=levels(pg);check(lv.get('Stage 1: Track Builder')==7,'the level list shows it: '+str(first(lv)));check(not errs,'no page errors '+str(errs[:2]));ctx.close()
    print('== main game, progress already under the new key, and an old key too')
    ctx,pg,errs=open_with(b,'',{NEW:EARLY,OLD2:PROG});st=stored(pg);s=json.loads(st[NEW])
    check(s.get('prog')==EARLY['prog'],'the new key wins: '+str(s.get('prog')));check(OLD2 in st,'the old key is left alone (nothing to move)')
    lv=levels(pg);check(lv.get('Stage 1: Track Builder')==3,'the level list shows the new key: '+str(first(lv)));check(not errs,'no page errors '+str(errs[:2]));ctx.close()
    print('== main game on a new device')
    ctx,pg,errs=open_with(b,'',{});st=stored(pg);lv=levels(pg)
    check(not any(k.endswith('-railway-v2') or k.endswith('-railway-v1') for k in st),'no old keys');check(lv.get('Stage 1: Track Builder')==1,'starts at the beginning: '+str(first(lv)));check(not errs,'no page errors '+str(errs[:2]));ctx.close()
    for label,items,keep in (('the main game\'s old key',{OLD2:PROG},OLD2),('the main game\'s new key',{NEW:PROG},NEW)):
        print('== test version, first run, with progress under '+label)
        ctx,pg,errs=open_with(b,'beta/',items);pg.evaluate("document.getElementById('snd').click();document.getElementById('snd').click()");pg.wait_for_timeout(200);st=stored(pg);s=json.loads(st.get(BKEY,'null') or 'null')   # (the sound button saves)
        check(s is not None and s.get('stars')==PROG['stars'] and s.get('prog')==PROG['prog'],'copied into the test version: '+str(s and s.get('prog')))
        if not (s and s.get('prog')==PROG['prog']):print('   saved on the device:',{k:v[:90] for k,v in st.items()})
        check(keep in st and json.loads(st[keep]).get('prog')==PROG['prog'],'the main game\'s progress left as it was');check(not errs,'no page errors '+str(errs[:2]));ctx.close()
    b.close()
finally:
    srv.terminate()
print('ALL PASS' if not fails else 'FAILED: '+'; '.join(fails))
