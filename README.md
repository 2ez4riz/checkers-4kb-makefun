# checkers-4kb-makefun

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/2ez4riz/checkers-4kb-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/2ez4riz/checkers-4kb-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for "The strongest checkers engine in 4 KB of Python" (make.fun).

`main.py` (2,925 bytes) is the whole engine: bitboard move generator,
negamax alpha-beta + transposition table + capture-only quiescence,
house-style eval, fixed 4,000-node cap per move. Fully
deterministic — no clock, no randomness. Plays via `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`).

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`

Rules are OpenSpiel checkers as enforced by the kit referee. Baseline
idea: checkers-lite (ljiang9, MIT); evaluation mirrors the house eval.
