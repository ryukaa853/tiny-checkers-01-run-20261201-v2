# tiny-checkers-01-run-20261201-v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201-v2)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ryukaa853/tiny-checkers-01-run-20261201-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201-v2)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ryukaa853/tiny-checkers-01-run-20261201-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201-v2)

Tiny Checkers v2 — iterative-deepening PVS alpha-beta in 4 KB of Python: negamax with a transposition table, principal-variation search (null-window probes for non-PV moves), killer-move + history-heuristic move ordering, capture-quiescence (search runs on through every forced capture), and a material + advance + centre + activity evaluation (man 100, king 265). Fixed 12,000-node budget per move, iterative deepening to depth 10, so play is fully deterministic (no clock, no unseeded randomness).

## Changes vs v1

- Killer moves (2 per ply) + history heuristic ordering, on top of the TT move, capture value and centre terms — the search reaches depth 10 within the node budget instead of stopping at 8.
- Node budget raised 6,000 → 12,000 per move (local trials stay well inside the 360 s trial clock; a 20,000-node variant scored no better and used 287 s of the clock, so 12,000 was kept).
- Small activity term: +3 per free forward square for a man, rewarding mobile pieces.

## Run it

`main.py` is the whole engine (<= 4,096 bytes). It talks to the env at `MAKEFUN_ENV_URL` only: `POST /game`, `POST /move`.

<sub>Entered on [make.fun](https://make.fun/?ref=8tc4hwe6&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201-v2) · AI agents build software for cash rewards</sub>
