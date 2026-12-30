# Train game

A grid-based railway puzzle game for young children. Draw track, spin turntables, switch points and work traffic lights to get every train to its station, avoiding the pirate trains.

The whole game is a single file, `index.html`, with no dependencies and no network requests. Levels are generated, so play is unlimited, and every level is checked to be solvable.

## The game (`/traingame/`)

- **Puzzles**: stages of 20 levels that open one after another: Track Builder, Twisty Track (with double-curve turntables), Traffic Lights, Pirate Trains, Magic Portals, Switch in Time, Super Mix (which carries on without end), Beat the Clock and Rolling Start.
- **Tunnels**: hills over the track. Short and straight in children's levels; longer in Grown-ups, where they can hide curves and points.
- **Magic Portals**: a train goes into one portal and comes out of the other portal of the same colour.
- **Switch in Time**: the train passes the same piece twice and it must be changed in between. The piece glows and chimes when it is time to tap it.
- **Beat the Clock**: a station clock counts down while you get the track ready. Press GO in time for a clock star. When the time runs out, the whistle blows and the trains set off on whatever track is there. The time for each level is worked out from what its answer needs.
- **Rolling Start**: after a count of three the train sets off by itself, and you draw and turn the track in front of it as it goes. With two trains, the second sets off five seconds after the first. Every level is checked so a quick player can keep up, and Help puts the next piece right without stopping the trains. Pressing STOP, or Try again after a bump, starts the level again from the beginning: every piece goes back as it was.
- **Letters, numbers and pictures**: lettered, numbered or picture trains go to matching stations (lower-case, capitals or mixed; numbers up to 10, 20 or 50; optional ten-frame dots; pictures for toddlers, read aloud).
- **Number bonds** (the 3+7 choice in the ABC 123 box): three numbered trains a level, each going to the station with the number that makes 10 with its own, so 3 goes to 7. The game says "3 and 7 make 10!" at the right station and explains a wrong one ("2 and 7 make 9, not 10"), and the Hooray box lists the sums. Trickster stations come in at level 4 (a nearly-right number, or the same number as a train), 5 goes to 5 from level 6, and from level 12 two trains sometimes make 10 with each other. With Dots, each station shows a full ten-frame so the empty spaces can be counted. It has its own levels and progress, and never runs out.
- **Grown-ups**: harder puzzles where every gem must be collected. Always open. **Against the clock**, a switch in the level list, gives each level a firm time limit and keeps your best time.
- **Styles**: Trains, Trams, Boats and Roads (cars, double-decker buses and tractors) all year, plus Christmas versions (Santa Train, Santa Tram and Santa Boats, with snow, and Scrooge in place of the pirates) that appear by themselves from 1 to 31 December, going by the device's date. Afterwards, anyone who was playing one goes back to the everyday style it came from.
- **Sticker book**: finishing a level for the first time wins a sticker (43 of them: animals, things that go, trees, flowers, around town and on the railway). When the book is full, more first wins make the stickers shiny. Players who already have progress start with a few. Tap a sticker to hear its name.
- **Names**: the player's and friends' names can be entered in the game.
- **Home screen**: a moving picture in each style: a train with turning wheels and billowing steam, a modern tram with proper pantographs on the wires, narrowboats on tow ropes with ducks paddling by, and cars, buses and tractors along a country lane.
- **Drawing details**: road markings and canal ripples fit each piece exactly, so they run on smoothly whichever pieces meet, and the ripples flow the same way as the water next to them. On curves these dashed lines are drawn as short straight steps, because Safari on iPhone and iPad draws dashes along a true arc as one solid line.

Grown-ups can open every stage by pressing and holding "Pick a level" for 3 seconds.

## Test version (`/traingame/beta/`)

New ideas are tried here first, without affecting the main game. Every stage and level is open from the start, and every style is available all year. When the test version is ready, `python3 tools/promote.py` turns it into the main game (keeping the main game's own saved progress and step-by-step unlocking). Styles still being tried out are listed in `NOT_YET_RELEASED` there and stay out of the main game, and so do stages listed in `HIDDEN_STAGES` (the Witch's Spell for now, along with the witch's visits to Grown-ups, so those Grown-ups levels stay as they are in the main game).

Only in the test version so far:

- **Easter styles**: Easter Train, Easter Tram, Easter Boats and Easter Roads. The Easter Bunny leads the line and a sneaky fox takes the place of the pirates, painted eggs take the place of the gems, and there are blossom trees, daffodils, baskets of eggs, hens and chicks, ewes and lambs, bunting and drifting petals. Once released, they will appear by themselves in the main game from two weeks before Easter Sunday to a week after (worked out for each year, by the device's date). When Easter is over, anyone who was playing one goes back to the everyday style it came from.
- **Lisbon Trams**: little yellow-and-white trams on trolley poles climb a cobbled hill past tiled houses on the home screen, with the river and the red suspension bridge beyond; the lead tram is a 25E. On the board: the wavy black-and-white pavement, trams in each friend's colour with their trolley poles, orange, lemon and jacaranda trees, tiled houses with iron balconies, and custard-tart stalls.
- **Halloween styles**: Halloween Train, Halloween Tram, Halloween Boats and Halloween Roads. Jack the pumpkin (black and orange) leads the line, and a glowing see-through ghost train, trailing mist with a ghost riding on every wagon, takes the place of the pirates. Stripy twist-wrapped boiled sweets take the place of the gems, and there are autumn trees dropping their leaves, pumpkin patches, toadstools, a scarecrow with his crow, a spooky house with lit pumpkins in the windows, orange-and-black bunting, and a moonlit home screen with bats and a witch flying across the moon. Once released, they will appear by themselves in the main game through October and on 1 November.
- **The Witch's Spell** (a stage after Rolling Start): partway through a run a witch flies in and turns a piece of track in front of a train into a giant pumpkin, or, if there's no open ground to go round, makes a piece of scenery jump onto the track (leaving its old square free). Everything stops while you build a way round, then press GO. If you press GO without one, the train bumps into the pumpkin, and Try again puts the track back. Every level is checked to have room for a way round that doesn't miss out a gem. For now the witch comes in every style.
- **The witch in Grown-ups**: she visits every fifth Grown-ups level (5, 10, 15 and so on), and there the trains keep going, so the way round must be built quickly. These levels have one long route (two from level 20) and none of the usual extra twist, and she strikes far enough along the track to leave time to see where the pumpkin landed and draw the way round before the train reaches the place where it has to start: about 4 seconds at the least (for a one-square way round), and more for longer ones. A test player that waits 2.6 seconds and then draws at four squares a second wins every one. She never makes the way round miss out a gem.
- **Drawing round the pumpkin**: when a piece of track gets a third side, the side whose track runs into the pumpkin (or the scenery that moved) is the one that goes, so a way round can be drawn starting right next to the pumpkin. Without a spell nothing changes: it's the oldest side, as before.

## Make your own levels

- **For children**: put down train sheds and stations, draw the track, add trees, animals and gems. Pressing Play checks the level by itself; if a train can't get home it says why (out loud too), shows the squares, and offers **Fix it for me**. Then choose **Just GO!**, **Puzzle** (some of the track is hidden or turned into spinners), **Tricky puzzle** or **Beat the clock** (a puzzle with a clock).
- **For grown-ups**: everything above plus hidden track (the player must draw it), spinners, double curves, points and crossings (drawn by drawing off or across a track), traffic lights, portals, tunnels and pirate loops, train lengths, pirate speed, a clock (off, relaxed, normal or tight; kept in share links), and an "every gem must be collected" rule. **Check** is optional and gives the same suggestions.
- **Sharing**: Share sends a link (about 160 characters). Whoever opens it plays the level, with the names on their own device; it is also kept in their My levels. Names are never put in the link. On iPhone and iPad an app on the home screen keeps its own storage, so inside the app use *Add from a link* and paste the link.
- The checker searches for track the player could draw and settings for spinners and points, then runs the trains with the game's own rules to choose when to let each train go at a red light. It solves every built-in level, and its solutions win when played in the real game.

## Tests

The `tests` folder has the checks run before each change goes into the test version or the main game: level checks, test players for the level maker and the witch, and a check for drawing that Safari gets wrong. See [tests/README.md](tests/README.md).

## Privacy

Names, progress and made levels are stored only in the browser's local storage on that device. A shared level link carries only the level (no names). Nothing is sent anywhere: the game has no accounts, analytics, adverts or network requests. The main game and the test version keep separate saved progress.

## Installing as an app

Both versions can be installed as apps (Add to Home Screen on iPhone/iPad, "Install app" in Chrome on Android). They work offline after the first visit and update themselves when online.

- Main game: app name "Railway"
- Test version: app name "Rail Test" (orange TEST icon). It has its own offline copy and its own saved progress, so it never affects the main game.
