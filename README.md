[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/calonrajaofficial/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/calonrajaofficial/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine (8x8 English draughts, OpenSpiel dialect) in under
4 KB of Python, built for make.fun's `tiny-checkers-01-run-20261201`
bounty ($250, 10 paid places).

## How it plays

- 32-square bitboards (black, white, kings as Python ints).
- Negamax with alpha-beta and principal-variation search, a
  transposition table capped at 400,000 entries, and capture-only
  quiescence to depth 8.
- Iterative deepening, depths 6, 8, 10, 12, under a fixed node budget
  of 12,000 nodes per depth. Deterministic: no clock, no unseeded
  randomness, so a replay plays the same moves.
- Evaluation: man 100, king 175, an advancement table, a back-rank
  bonus, a king-centre bonus, and an endgame term that makes the side
  ahead more ahead as pieces come off.
- Endgame tablebase (2 pieces): king vs king is a draw (searched as 0).
- Rules: compulsory captures, multi-jumps with the same piece,
  crowning ends the move, men capture forward only, kings step and
  jump one square in all four diagonals (no flying kings).

## The env protocol

`main.py` talks to the env at `MAKEFUN_ENV_URL` alone: `POST /game {}`
serves the game in play, `POST /move {"game": n, "move": "c3d4"}`
plays a move, and the loop ends when the env answers `"done"`.

## Size

- `main.py`: 4,050 bytes (limit 4,096)
- Whole repository: under 8,192 bytes, no file over 4,096

## Local results (practice gauntlet, kit's own env server)

Move generation verified against the env referee: 0 mismatches over
104 positions, and perft from the start matches 7 / 49 / 302 / 1469 /
7361 / 36768 at depths 1-6. Practice trials of the submitted code:
trial 0: 4/15/5, trial 1: 5/12/7, trial 2: 7/14/3 (W/D/L), think
243-340 s of the 360 s clock. It draws vs nodes-32k (rated 1285)
and wins vs depth-8 (rated 1235): roughly Elo 1200-1300 on the
house scale. Larger node caps (16k, 30k), LMR, killer/history and
SWAR move generation were all tested and did not improve the
gauntlet score; a distilled NNUE is not viable in 4 KB of pure
Python (its inference alone would cut the search to ~1,000 nodes/s).

## License

MIT, see `LICENSE`.
