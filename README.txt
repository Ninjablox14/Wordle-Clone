# Wordle Clone (Python + Pygame)

A fully playable clone of Wordle, built from scratch in Python using Pygame — no game engine shortcuts, just raw event handling, custom-drawn UI, and manually implemented game logic.

This was a learning project, and the goal was less "make a Wordle clone" and more "actually understand every line of the code that makes it work." I started from a tutorial's skeleton, then rewrote, debugged, and extended most of it myself.

## What it does

- Full Wordle gameplay: type letters, backspace, submit guesses with Enter
- Color-coded feedback per letter (green / yellow / grey) based on correctness
- An on-screen keyboard that updates colors as you guess, mirroring real Wordle
- Win/loss detection across 6 guesses, with a "play again" screen showing the correct word
- Random word selection each game from a word list
- A hidden easter egg — trigger it by typing a specific secret word instead of a real guess. It won't spoil it further than that; find it yourself.

## What I actually learned building this

This project ended up teaching me a lot more than "how to use Pygame":

- **Object-Oriented Programming** — built out `Letter` and `indicator` classes to represent game state and rendering logic, instead of tracking everything with loose variables. Learned how `__init__`, instance attributes, and methods like `.draw()` actually work together.
- **Mutable vs immutable objects, and reference vs value semantics** — tracked down a real bug where `guesses = [[]] * 6` created 6 references to the *same* list instead of 6 independent lists, and fixed it with a list comprehension (`[[] for _ in range(6)]`).
- **Variable scope and the `global` keyword** — learned exactly when `global` is required (reassigning a variable inside a function) versus when it isn't (mutating a list/object you already have access to), after hitting several `UnboundLocalError`s the hard way.
- **Pygame's event loop model** — how `KEYDOWN` events work, the difference between `event.key` (physical key) and `event.unicode` (actual typed character), and how to structure `if`/`elif`/`else` branching correctly across multiple key types.
- **Coordinate systems and pixel-perfect UI positioning** — measured actual pixel offsets from my background image using PIL/Pillow instead of guessing spacing constants, and learned why small spacing errors compound across a grid.
- **Debugging methodology** — reading tracebacks, isolating typos (`bg_colour` vs `bg_color`, `cuurent_letter_bg_x`), and verifying assumptions about "working" tutorial code instead of trusting it blindly.

## Tech used

- Python 3
- Pygame
- Pillow (used during development to measure image asset coordinates)

## Running it

```bash
pip install pygame
python game.py
```

Make sure the `assets/` folder (background image, icon, font) stays in the same directory as `game.py`.

## Notes

This code is a personal learning project, not a polished production app — some naming inconsistencies and rough edges are still being cleaned up as I go. That's part of the point.