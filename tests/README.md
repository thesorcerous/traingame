# Tests

Tools for checking the game before a change goes into the test version, and before the test version becomes the main game. They are not part of the game and the game never loads them.

## What you need

- Node.js, with `acorn` (`npm install acorn`)
- Python 3 with Playwright and Pillow: `pip install playwright pillow`, then `playwright install chromium`

Run everything from the repository's top folder. Each tool checks the test version (`beta/index.html`) unless told otherwise: Node tools take `beta`, `main` or a file path as their first argument, and the browser tools read `GAME` (for example `GAME=main python3 tests/maker_phone.py`).

## Level checks (Node, a few seconds each)

| Tool | Checks |
|---|---|
| `check_es2015.js [files]` | Every script parses as plain ES2015, so it runs on older iPhones and iPads (no `?.`, `??` or object spread). |
| `test_levels.js [game]` | Every stage's levels are made, and the planned track gets every train home with every gem. Prints `bad 0` when all is well. |
| `test_bonds.js [game]` | Number bonds: three trains, the right numbers on trains and stations, and every level solvable. |
| `test_witch.js [game]` | The Witch's Spell: every level is made, has room for a way round that misses no gem, and is solvable. |
| `test_grownups_witch.js [game] [count] [game without witch]` | Every fifth Grown-ups level has the witch and time to build a way round, and every other Grown-ups level is the same as in the main game. |
| `compare_levels.js A B` | Two game files make exactly the same levels in every stage. |
| `make_solutions.js [game]` | Works out solutions with the game's own level checker, into `tests/sols.json`, for the bots below. Run it again when levels change. |

## In a browser (Python, Playwright)

| Tool | Checks |
|---|---|
| `maker_phone.py` | The children's level maker on a phone: shed, station, track, play it, win. |
| `maker_tablet.py` | The level maker on a tablet, upright and on its side. |
| `maker_grownups.py` | The grown-ups' level maker: pirate loops, crossings and the other tools. |
| `maker_sideways.py` | The level maker on a phone on its side, and in other styles. |
| `fuzz_maker.py [styles] [actions]` | Random taps, drags and tools in the level maker; the level must still save, load and be checked. |
| `play_solutions.py STYLE [0-25]` | Plays every 26th solution from `sols.json` in the real game, tapping traffic lights at the planned times. |
| `bot_bonds.py GAME STYLES` | Plays number bonds levels 1 to 40 with Help's track; each must be won, with every sum said. |
| `safari_scan.py [styles] [stages]` | Finds dashed lines drawn along curves (which Safari draws solid). Only `render` and, in boats, `stk` should appear. |
| `save_move_test.py [main] [beta]` | Progress kept under the main game's old save key (which had a child's name in it) moves to the new key once, and the old key goes; the test version still copies the main game's progress on its first run. |
| `pwa_test.py` | Both versions work as installed apps, each with its own offline copy, and still load offline. |

The witch bots need a copy of the game with test hooks, made by `add_hooks.py` (it writes `tests/out/hooks.html`):

| Tool | Checks |
|---|---|
| `bot_witch.py HOOKS STYLE [levels]` | Witch's Spell levels: build the track, GO, wait for the witch, build the way round, GO again. |
| `bot_grownups_witch.py HOOKS STYLE LEVELS [through, natural or none] [6 or 13]` | The witch in Grown-ups, played like a quick person: waits 2.6 seconds after the pumpkin lands, then draws at four squares a second. `natural` starts the drawing right next to the pumpkin; `none` draws nothing, so the train must hit the pumpkin and Try again must put the track back. |

## Before the test version becomes the main game

1. `python3 tests/trial_promote.py` makes a trial main game in `/tmp/promo`, as `tools/promote.py` will.
2. `node tests/check_es2015.js /tmp/promo/index.html` and `node tests/test_levels.js /tmp/promo/index.html`
3. `node tests/compare_levels.js /tmp/promo/index.html main`: the levels should be the same unless new levels are being released.
4. `python3 tests/migrate_test.py main /tmp/promo/index.html`: players' progress, names and settings carry over, and every stage opens as before.
5. `python3 tests/save_move_test.py /tmp/promo/index.html beta`: progress under an old save key still moves across.

## Hints

- With Playwright's clock, call `page.clock.pause_at(...)` after the page has loaded, so time only moves with `run_for`. Otherwise time also passes while the page is being asked things, and timings come out wrong.
- Pictures of the board are best taken through the hooks (`window.__H.frame()`), because a screenshot moves the clock on.
- Test pictures and other output go in `tests/out/`, which is not saved in the repository.
