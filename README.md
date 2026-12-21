# Train game

A grid-based railway puzzle game for young children. Draw track, spin turntables, switch points and work traffic lights to get every train to its station, avoiding the pirate trains.

The whole game is a single file, `index.html`, with no dependencies and no network requests. Levels are generated, so play is unlimited, and every level is checked to be solvable.

## Main game (`/traingame/`)

- **Puzzles**: five stages of 20 levels (Track Builder, Twisty Track, Traffic Lights, Pirate Trains, Super Mix), with Super Mix carrying on without end.
- **ABC 123**: lettered and numbered trains go to matching stations (lower-case, capitals or mixed; numbers up to 10, 20 or 50; optional ten-frame dots).
- **Grown-ups**: harder puzzles where every gem must be collected.
- **Names**: the player's and friends' names can be entered in the game.

## Test version (`/traingame/beta/`)

New ideas are tried here first, without affecting the main game. Every stage and level is open from the start. It adds:

- **Tunnels**: hills over the track. Short and straight in children's levels; longer in Grown-ups, where they can hide curves and points.
- **Magic Portals** (new stage): a train goes into one portal and comes out of the other portal of the same colour.
- **Switch in Time** (new stage): the train passes the same piece twice and it must be changed in between. The piece glows and chimes when it is time to tap it.
- **Double-curve turntables**: two curves in one square; a route can use both, one train at a time.
- **Styles**: Trains, Trams, Boats, and Christmas versions (Santa Train and Santa Tram, with snow, and Scrooge in place of the pirates).
- **Letters, numbers and pictures**: the matching game also has a Pictures setting for toddlers (apple, dog, fish, ...), with each picture's name read aloud.

## Privacy

Names and progress are stored only in the browser's local storage on that device. Nothing is sent anywhere: the game has no accounts, analytics, adverts or network requests. The main game and the test version keep separate saved progress.

## Installing as an app

Both versions can be installed as apps (Add to Home Screen on iPhone/iPad, "Install app" in Chrome on Android). They work offline after the first visit and update themselves when online.

- Main game: app name "Railway"
- Test version: app name "Rail Test" (orange TEST icon). It has its own offline copy and its own saved progress, so it never affects the main game.
