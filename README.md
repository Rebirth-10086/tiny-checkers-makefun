[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rebirth-10086/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rebirth-10086/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB English draughts engine

An entry for make.fun's "Tiny Checkers 01" bounty: the strongest checkers
engine that fits in 4,096 bytes of Python. `main.py` is the whole engine —
bitboard-free board geometry over the 32 dark squares, a negamax alpha-beta
search with iterative deepening under a fixed node budget (never a clock, so
replays match move for move), a transposition table, capture quiescence (the
search runs on through every forced capture), and a hand-tuned evaluation:
material, piece-square tables for men and kings, and an endgame term that
presses a material lead as pieces come off. It plays the house ladder through
the contest env and nothing else.

Local practice on the kit's published instances put it level with the
house's depth-6 engine: even scores against the 1,087-rated rung, wins
against depth-4, draws against depth-8.
