# Fastest Python Maze Shortest-Path Solver

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zhangzy3g-code/maze-path-fresh-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zhangzy3g-code/maze-path-fresh-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Shortest S-to-E path lengths for batches of grid mazes, in pure
Python. Entry for the
[make.fun competition](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

Approach: each maze is copied into a wall-padded byte grid so the
four neighbours of a cell are plain index offsets with no edge
checks and no wrap-around. A bidirectional breadth-first search
expands the smaller frontier one level at a time, with signed
distance lists for both sides, and stops once the two frontier
depths can no longer beat the best meeting found. Verified against
all three kit examples and 4,000 random mazes against a plain BFS
oracle with zero divergence.
