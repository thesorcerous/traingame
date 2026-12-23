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

Grown-ups can open every stage by pressing and holding "Pick a level" for 3 seconds.

## Test version (`/traingame/beta/`)

New ideas are tried here first, without affecting the main game. Every stage and level is open from the start. Every style is available all year, including ones not yet in the main game (currently Roads: cars, buses and tractors). When the test version is ready, `python3 tools/promote.py` turns it into the main game (keeping the main game's own saved progress and step-by-step unlocking).

## Privacy

Names and progress are stored only in the browser's local storage on that device. Nothing is sent anywhere: the game has no accounts, analytics, adverts or network requests. The main game and the test version keep separate saved progress.

## Installing as an app

Both versions can be installed as apps (Add to Home Screen on iPhone/iPad, "Install app" in Chrome on Android). They work offline after the first visit and update themselves when online.

- Main game: app name "Railway"
- Test version: app name "Rail Test" (orange TEST icon). It has its own offline copy and its own saved progress, so it never affects the main game.
