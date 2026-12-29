"""Make the main game from the test version.

    python3 tools/promote.py          (run from the repository folder)

Reads beta/index.html and writes index.html with the main game's identity:
its own saved progress and names (so families keep what they have), progressive
unlocking (stages and levels open as they are completed), no "Test version" label,
and the main app's name and colour.
"""
import sys
src=open('beta/index.html',encoding='utf-8').read()
h=src
def R(old,new):
    global h
    if h.count(old)!=1:
        sys.exit(f'promote: expected exactly one of: {old[:70]!r} (found {h.count(old)})')
    h=h.replace(old,new)
R('<meta name="theme-color" content="#a34f00">','<meta name="theme-color" content="#1d5c8f">')
R('<meta name="apple-mobile-web-app-title" content="Rail Test">','<meta name="apple-mobile-web-app-title" content="Railway">')
R('<title>My Railway (test version)</title>','<title>My Railway</title>')
R(' <p style="margin:-8px 0 0;font-size:15px;background:#fff;border-radius:999px;padding:3px 12px;color:#a34f00;font-weight:700">Test version</p>\n','')
R("// Test version: its own storage. On first run it copies progress from the main game, and never writes back to it.\nconst SAVE_KEY='railway-beta-v1';",
  "// The main game's saved progress (same key as earlier versions, so nobody loses progress).\nconst SAVE_KEY='finleys-railway-v2';")
R("const NAMES_KEY='railway-beta-names';","const NAMES_KEY='my-railway-names';")
R("const LEVELS_KEY='railway-beta-levels';","const LEVELS_KEY='my-railway-levels';")
R("const stageOpen=s=>true;   // test version: every stage is open",
  "// A stage opens when the one before it is finished. Super Mix and Magic Portals open after Pirate Trains;\n// Switch in Time after Magic Portals, Beat the Clock after Switch in Time, Rolling Start after Beat the Clock,\n// and the Witch's Spell after Rolling Start.\n// Grown-ups, Number bonds and level 1 of Track Builder are always open.\n"
  "const stageOpen=s=>s<=1||s===6||s===12||save.all||(s===5||s===7?prog(4)>20:s===8?prog(7)>20:s===10?prog(8)>20:s===13?prog(11)>20:prog(s-1)>20);")
R("const levelOpen=(s,l)=>l>=1&&(endless(s)||l<=20);   // test version: every level is open",
  "const levelOpen=(s,l)=>stageOpen(s)&&l>=1&&l<=prog(s)&&(endless(s)||l<=20);")
R("Finish stage ${s===5||s===7?4:SNUM[s]-1} to open this one","Finish stage ${s===5||s===7?4:s===8?SNUM[7]:s===10?SNUM[8]:s===11?SNUM[10]:SNUM[s]-1} to open this one")
R("const hi=endless(s)?Math.max(40,prog(s)+10):20;","const hi=endless(s)?Math.max(s===6?12:20,prog(s)+4):20;")
R("document.title=t+' (test)'}","document.title=t}")
# Styles still being tried out in the test version stay out of the main game. Remove a name here to release it.
NOT_YET_RELEASED=['lisbon','erail','etram','eboat','eroad','hrail','htram','hboat','hroad']   # Roads released to the main game, 28 December 2026; Lisbon Trams, Easter and Halloween still being tried out
R("const TESTING=true;","const TESTING=false;")
R("const HIDE_SKINS=[];","const HIDE_SKINS="+repr(NOT_YET_RELEASED).replace("'",'"')+";")
# Stages still being tried out stay out of the main game's list. Take a number out of here to release it.
HIDDEN_STAGES=[13]   # the Witch's Spell, added to the test version 29 December 2026
if 13 in HIDDEN_STAGES:
    R("const ORDER=[1,2,3,4,7,8,5,10,11,13];","const ORDER=[1,2,3,4,7,8,5,10,11];")
    R("10:11,11:13,13:5};","10:11,11:5};")
    # and the witch's visits to Grown-ups (every fifth level), so those levels stay as they are in the main game
    w=[ln for ln in h.split('\n') if ln.endswith('// the witch visits')]
    if len(w)!=1 or "spell:'go'" not in w[0]:sys.exit("promote: expected one line for the witch's Grown-ups levels")
    R(w[0]+'\n','')
for bad in ('railway-beta','Test version','(test version)','Rail Test'):
    if bad in h: sys.exit(f'promote: {bad!r} is still in the main game')
open('index.html','w',encoding='utf-8').write(h)
print('index.html written from beta/index.html')
