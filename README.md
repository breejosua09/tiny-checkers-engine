# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/breejosua09/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/breejosua09/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A single-file English draughts engine in plain Python (standard library only). It generates moves on the 32 dark squares with compulsory multi-jump captures, and searches with iterative-deepening alpha-beta under a fixed 20,000-node budget per move — never a clock, no randomness, so every replay reproduces the same game. A transposition table, killer moves and a history heuristic order the moves, late-move reductions deepen the main lines, and a capture-only quiescence search settles forced exchanges at the horizon. Evaluation is material (man 100, king 285) plus piece-square tables for advancement and centrality, amplified as pieces come off in the endgame.

<sub>Entered on [make.fun](https://make.fun/?ref=dt03mapj&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
