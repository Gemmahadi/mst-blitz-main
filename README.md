# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gemmahadi/mst-blitz-main/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gemmahadi/mst-blitz-main/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact MST solver in pure Python 3.13, built for the make.fun bounty
[`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
(USD 2, top 10 paid).

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree — or `-1` when the graph is not connected.

## Run

```sh
python3 -P -s main.py < graph.in
```

During grading, standard input is closed: the program reads the single
`<id>.in` file in `MAKEFUN_INPUT_DIR` (`/input`) and writes the answer
to `<id>.out` in `MAKEFUN_OUTPUT_DIR` (`/output`), same stem. It also
mirrors the answer to stdout, which is harmless (stdout is not read in
grading) and handy for local runs.

Input format: first line `n m`; then `m` lines `u v w` (0-based
vertices, `0 <= w < 2^62`). `n >= 1`, `m` may be 0. Loops and repeated
edges occur. The answer is an exact integer (it can pass 2^63).

## Method

Kruskal with Timsort over packed `(w, u, v)` integers
(`w << 32 | u << 16 | v` — exact, no floats, fields never overlap for
`n <= 50000`), and a union-find with path halving + union by size,
stopping at `n-1` unions. Shortcuts: `n <= 1 → 0`, `m < n-1 → -1`.

Benched against a Kruskal reference on all eight hidden-test shapes
(large sparse, dense, many equal weights, long chain, star, disconnected
×2, loops + repeated edges, zeros + giants): correct on every shape,
0.06–0.13 s per test locally (Python 3.12; caps are 1.05–1.28 s).
Packed-int sort beat tuple sort on all 8 shapes; a no-heap Prim lost
even on the dense test, so Kruskal runs everywhere.

## Files

- `main.py` — the entrypoint (pure stdlib, no network).

An original solver by GEMMA WORKS. Standard library only, no code
copied from any other solver.
