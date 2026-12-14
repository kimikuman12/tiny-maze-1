# Tiny Maze

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/kimikuman12/tiny-maze-1/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/kimikuman12/tiny-maze-1/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

Exact BFS shortest path (S to E, -1 if unreachable) in golfed Python: each maze is a big-int bitmask, one BFS layer per shift/mask step, last-column mask blocks row wrap.

## Run

Reads the sole `/input/<id>.in` (T mazes, each `R C` then R rows), writes answers to `/output/<id>.out`:

```sh
python3 main.py
```
