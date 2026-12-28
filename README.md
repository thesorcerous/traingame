# Train game

A grid-based railway puzzle game for young children. Draw track, spin turntables, switch points and work traffic lights to get every train to its station, avoiding the pirate trains.

The whole game is a single file, `index.html`, with no dependencies and no network requests. Levels are generated, so play is unlimited, and every level is checked to be solvable.

## The game (`/traingame/`)

- **Puzzles**: stages of 20 levels that open one after another: Track Builder, Twisty Track (with double-curve turntables), Traffic Lights, Pirate Trains, Magic Portals, Switch in Time, and Super Mix, which carries on without end.
- **Tunnels**: hills over the track. Short and straight in children's levels; longer in Grown-ups, where they can hide curves and points.
- **Magic Portals**: a train goes into one portal and comes out of the other portal of the same colour.
- **Switch in Time**: the train passes the same piece twice and it must be changed in between. The piece glows and chimes when it is time to tap it.
- **Letters, numbers and pictures**: lettered, numbered or picture trains go to matching stations (lower-case, capitals or mixed; numbers up to 10, 20 or 50; optional ten-frame dots; pictures for toddlers, read aloud).
- **Grown-ups**: harder puzzles where every gem must be collected. Always open.
- **Styles**: Trains, Trams and Boats all year, plus Christmas versions (Santa Train, Santa Tram and Santa Boats, with snow, and Scrooge in place of the pirates) that appear by themselves from 1 to 31 December, going by the device's date.
- **Names**: the player's and friends' names can be entered in the game.
- **Canal ripples** fit each piece exactly and flow on smoothly from piece to piece, the same way as the water next to them. On curves they are drawn as short straight steps, because Safari on iPhone and iPad draws dashes along a true arc as one solid line.

Grown-ups can open every stage by pressing and holding "Pick a level" for 3 seconds.

## Test version (`/traingame/beta/`)

New ideas are tried here first, without affecting the main game. Every stage and level is open from the start. Every style is available all year, including ones not yet in the main game (currently Roads: cars, buses and tractors). It also has the level maker (below), which is not in the main game yet. When the test version is ready, `python3 tools/promote.py` turns it into the main game (keeping the main game's own saved progress and step-by-step unlocking).

Also only in the test version so far:

- **Beat the Clock** (stage 8): a station clock counts down while you get the track ready. Press GO in time for a clock star. When the time runs out, the whistle blows and the trains set off on whatever track is there. The time for each level is worked out from what its answer needs.
- **Rolling Start** (stage 9): after a count of three the train sets off by itself, and you draw and turn the track in front of it as it goes. With two trains, the second sets off five seconds after the first. Every level is checked so a quick player can keep up, and Help puts the next piece right without stopping the trains. Pressing STOP, or Try again after a bump, starts the level again from the beginning: every piece goes back as it was.
- **Against the clock** for Grown-ups: a switch in the level list. Each level gets a firm time limit, and your best time is kept.
- **Sticker book**: finishing a level for the first time wins a sticker (43 of them: animals, things that go, trees, flowers, around town and on the railway). When the book is full, more first wins make the stickers shiny. Players who already have progress start with a few. Tap a sticker to hear its name.
- **Road markings** fit each piece exactly, so the white lines run on smoothly whichever pieces meet.
- **New home-screen pictures**: a modern tram with proper pantographs on the wires, a more detailed train with turning wheels and billowing steam, narrowboats on tow ropes with ducks paddling by, and cars, double-decker buses and tractors along a country lane.
- **Round hay bales** on the farm look like proper rolls of straw, and a pair lies side by side.

## Make your own levels (test version)

- **For children**: put down train sheds and stations, draw the track, add trees, animals and gems. Pressing Play checks the level by itself; if a train can't get home it says why (out loud too), shows the squares, and offers **Fix it for me**. Then choose **Just GO!**, **Puzzle** (some of the track is hidden or turned into spinners), **Tricky puzzle** or **Beat the clock** (a puzzle with a clock).
- **For grown-ups**: everything above plus hidden track (the player must draw it), spinners, double curves, points and crossings (drawn by drawing off or across a track), traffic lights, portals, tunnels and pirate loops, train lengths, pirate speed, a clock (off, relaxed, normal or tight; kept in share links), and an "every gem must be collected" rule. **Check** is optional and gives the same suggestions.
- **Sharing**: Share sends a link (about 160 characters). Whoever opens it plays the level, with the names on their own device; it is also kept in their My levels. Names are never put in the link. On iPhone and iPad an app on the home screen keeps its own storage, so inside the app use *Add from a link* and paste the link.
- The checker searches for track the player could draw and settings for spinners and points, then runs the trains with the game's own rules to choose when to let each train go at a red light. It solves every built-in level, and its solutions win when played in the real game.

## Privacy

Names, progress and made levels are stored only in the browser's local storage on that device. A shared level link carries only the level (no names). Nothing is sent anywhere: the game has no accounts, analytics, adverts or network requests. The main game and the test version keep separate saved progress.

## Installing as an app

Both versions can be installed as apps (Add to Home Screen on iPhone/iPad, "Install app" in Chrome on Android). They work offline after the first visit and update themselves when online.

- Main game: app name "Railway"
- Test version: app name "Rail Test" (orange TEST icon). It has its own offline copy and its own saved progress, so it never affects the main game.
