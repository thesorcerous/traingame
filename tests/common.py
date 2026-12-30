# shared by the browser tests: where the game is, and where test pictures go
#   the game tested is the test version (beta/index.html) unless GAME=main, GAME=beta or GAME=<path> is set,
#   e.g.  GAME=main python3 tests/maker_phone.py
import os,re,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'tests'/'out';OUT.mkdir(exist_ok=True)
def game(arg=None):
    p=arg or os.environ.get('GAME') or 'beta'
    p={'beta':ROOT/'beta'/'index.html','main':ROOT/'index.html'}.get(p,p)
    return pathlib.Path(p).resolve()
GAME=game();GAME_URI=GAME.as_uri()
def save_key(path=GAME):
    """the localStorage key the game keeps its progress under (each version has its own)"""
    m=re.search(r"const SAVE_KEY='([^']+)'",pathlib.Path(path).read_text());return m.group(1) if m else 'railway-beta-v1'
SAVE_KEY=save_key()
