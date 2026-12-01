# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jis987/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jis987/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

**A checkers engine in under 4 KB of Python.** It plays 8x8 English draughts (OpenSpiel dialect) against the house ladder over HTTP: negamax alpha-beta with a transposition table, killer-move ordering, capture-only quiescence and iterative deepening to a fixed node budget, so every trial replays move for move. Practice trial Elo: **1,145** (6 wins, 15 draws, 3 losses over 24 games, kit's own `grade-local`; a deeper endgame variant measured 1,248).

## How it works

`main.py` is self-contained (Python 3.13, standard library only, no network but the env). It builds everything from the board geometry at startup:

- **32-square board, two direction tables.** One table per square for the two forward diagonals and one for the two backward diagonals, so men use their forward table, kings use both; a jump landing off the board is marked and skipped, which is what makes edge steps like g3-h4 legal.
- **Move generation from the rules.** Captures are compulsory and multi-jumps must continue with the same piece until they cannot; crowning ends the move. Perft from the start position: 7 / 49 / 302.
- **Search.** Negamax alpha-beta, transposition table keyed by board bytes plus side to move, killer moves, captures ordered by victim value, quiescence over forced captures only (no stand-pat while a capture is available, since captures are compulsory), iterative deepening to a fixed 25,000-node budget per move — 45,000 once eight pieces or fewer remain, where games are decided — never the clock, so replays are deterministic.
- **Evaluation.** Material (man 100, king 200) plus piece-square tables for advancement and centralisation, mirrored for White, with a small boost to the leading side once ten pieces or fewer remain.

## Run it

The engine is a make.fun agent: it reads `MAKEFUN_ENV_URL` and plays the trial the env serves. Against the kit, from the unpacked kit directory:

```sh
node cli/makefun.mjs grade-local --kit . --bot <repository> --driver process
```
