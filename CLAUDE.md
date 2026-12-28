# Mole game (working title: Mole Mayhem)

Turn-based artillery game: an improved take on the 1995 Worms formula, with original characters.
Three moles each, destructible garden island, you against a bot. Made for phones in portrait.
Goal: launch on iOS as a free game with microtransactions. A browser version comes first.

## Run it
- `python3 -m http.server 8000`, then open http://localhost:8000
- Tests: `pip install playwright && playwright install chromium`, then `python3 tests/smoke.py`

## Code
Everything is in `index.html`: plain JavaScript and canvas, no build step, no libraries.
Google Fonts (Lilita One, Nunito) load from the web, with fallbacks. Sections, in order:
- `WP` weapons (name, ammo, how each is aimed) and `SH` projectile numbers (speed, radius, damage)
- Sound: `sfx(name)` plays an effect from `FX`; all synthesised with Web Audio
- Land: `buildLand()` makes a random map; `mask` is the collision grid, `land` the picture; `carve()` cuts both
- State and turns: `begin()`, `next()`, `fired()`, `over()`; `phase` is menu, wait, turn or act
- `fly()` moves projectiles. Play, the aiming dots and the bot share it, so keep it one function
- Bot: `plan()` simulates shots, `think()` acts, `SKILL` sets the aiming error per level
- `step(dt)` is the fixed 60 Hz update; `draw()` only draws
- `window.game` is a hook for the tests

## Rules learned the hard way
- Each side keeps its own weapon: yours is stored in `mine`. The bot's choice must never carry over.
- iPhone audio: must be unlocked from a finished tap, and `navigator.audioSession.type='playback'`
  keeps it audible when the phone is on silent. Do not remove either.
- When the next mole is off screen, the camera pulls back, then moves in (`cam.wide`).
- Player names are untrusted text: use `textContent`, never `innerHTML`.
- Do not use Worms names, characters or art. Team17 owns them.
- No loot boxes, energy timers or paid power. Sell cosmetics.

## Not built yet
1. GitHub Pages hosting for the browser version
2. Leaderboard and online play. Needs a server; Supabase was suggested, not yet confirmed
3. A new name. "Mole Mayhem" and "Molehill Mayhem" are already on the App Store.
   Unchecked ideas: Molehill Militia, Dirty Diggers, Undermined

### Proposed online design
- Join a queue; the server pairs two players and gives both the same map
- The phone whose turn it is runs the turn and streams positions and events; the other only displays them.
  Send a full state at each handover. Do not rely on both phones computing the same physics
- After about 15 seconds with no opponent, offer a bot. If someone leaves, a bot takes over
- Also offer "play a friend" by link
- Leaderboard scores sent by the browser can be faked: check them on the server

### Ideas after that
Collapsing tunnels, buried weapons and ambushes from below; a guided first match; replays of big hits;
more maps; hats and outfits.

## Also here
`prototypes/dice-caravan.html`: an earlier dice roguelike. Dropped because it was boring.
