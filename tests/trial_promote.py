# make a trial main game from the test version, as tools/promote.py will, without touching the repository
# usage: python3 tests/trial_promote.py [OUT folder, default /tmp/promo]   -> OUT/index.html
# then:  node tests/test_levels.js /tmp/promo/index.html
#        node tests/compare_levels.js /tmp/promo/index.html main     (should be the same, unless new levels are released)
#        node tests/check_es2015.js /tmp/promo/index.html
#        python3 tests/migrate_test.py main /tmp/promo/index.html
import shutil,subprocess,sys,pathlib
from common import ROOT
out=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/promo')
shutil.rmtree(out,ignore_errors=True);(out/'beta').mkdir(parents=True);(out/'tools').mkdir()
shutil.copy(ROOT/'beta'/'index.html',out/'beta'/'index.html');shutil.copy(ROOT/'tools'/'promote.py',out/'tools'/'promote.py')
subprocess.run([sys.executable,'tools/promote.py'],cwd=out,check=True)
print('trial main game:',out/'index.html')
