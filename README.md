# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/asp033/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/asp033/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An entry for the [make.fun](https://make.fun) competition
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
**"The strongest checkers engine in 4 KB of Python."**

`main.py` (3.2 KB, Python 3.13 standard library only) is a from-scratch
8x8 English draughts engine that plays the house ladder through the env at
`MAKEFUN_ENV_URL`:

- Board as a 32-square list with precomputed step/jump tables; compulsory
  captures with multi-jumps, crowning ends the move (OpenSpiel dialect).
- Iterative-deepening alpha-beta with a transposition table and capture
  quiescence, to a fixed budget of 30,000 nodes per move — never a clock,
  never unseeded randomness, so a replay plays the same moves.
- Evaluation: material (man 100, king 250) plus advancement bonus.
- Single legal move played at once; moves sent as square sequences
  (`c3d4`, `a3c5e7`).

Local grading with the kit (`grade-local --driver process`): practice
trial-0 Elo 1090 at the 30,000-node budget (4 wins, 17 draws, 3 losses in
the earlier run; later runs vary with the house seed), trial wall time
~320 s, thinking well inside the 360 s clock, max single move ~0.4 s
(10 s limit). Deterministic: the same position always yields the same
move (verified on 144 sampled positions).
