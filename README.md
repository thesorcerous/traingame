# Train game

A grid-based railway puzzle game for young children. Draw track, spin turntables, switch points and work traffic lights to get every train to its station, avoiding the pirate trains.

- **Puzzles**: five stages of 20 levels (Track Builder, Twisty Track, Traffic Lights, Pirate Trains, Super Mix), with Super Mix carrying on without end.
- **ABC 123**: lettered and numbered trains go to matching stations (lower-case, capitals or mixed; numbers up to 10, 20 or 50; optional ten-frame dots).
- **Grown-ups**: harder puzzles where every gem must be collected.
- **Names**: the player's and friends' names can be entered in the game. They are stored only in that browser's local storage and are never sent anywhere. The page makes no network requests.

The whole game is the single file `index.html`, with no dependencies. Levels are generated, so play is unlimited.

## Installing as an app

Both versions can be installed as apps (Add to Home Screen on iPhone/iPad, "Install app" in Chrome on Android). They work offline after the first visit and update themselves when online.

- Main game: `/traingame/`, app name "Railway"
- Test version: `/traingame/beta/`, app name "Rail Test" (orange TEST icon). It has its own offline copy and its own saved progress, so it never affects the main game.
