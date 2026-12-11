"""Minimum Spanning Tree Blitz — fastest exact solver, pure Python 3.13.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Input contract (make.fun program/v1): the graph arrives as the single
<id>.in file in MAKEFUN_INPUT_DIR (/input); the answer goes to
<id>.out in MAKEFUN_OUTPUT_DIR (/output), same stem. Standard input is
closed and standard output is not read during grading, so the .out file
is the graded channel. For local runs, data piped on stdin is accepted
instead and the answer goes to stdout.

Format: first line n m; then m lines "u v w" (0-based vertices,
0 <= w < 2^62). n >= 1, m may be 0. Loops and repeated edges occur.
Answer is an exact Python int (it can pass 2^63).

Method: Kruskal with Timsort on packed (w, u, v) ints and a union-find
with path halving + union by size, stopping at n-1 unions. No heap Prim:
on every hidden shape the C-speed sort beats a Python-level O(n^2) scan
(bench.py proves it per shape; Prim loses even on the dense test).
"""

import os
import sys


def solve(data):
    """Return the MST total weight, or -1 if disconnected. data is bytes."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m < n - 1:
        return -1
    # Edge fields: nums[2::3] = u's, nums[3::3] = v's, nums[4::3] = w's.
    # Pack (w, u, v) into one int: w << 32 | u << 16 | v. With n <= 50000
    # (< 2**16) and w < 2**62 the fields never overlap, so sorting the
    # packed ints is exactly lexicographic (w, u, v) order — and int
    # comparison beats tuple comparison (bench.py: packed wins on all
    # 8 hidden shapes, 7-21% faster than tuple sort). Guard: an
    # out-of-contract n > 65535 falls back to plain tuple sort.
    if n > 0xFFFF:
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        return _kruskal_tuples(n, edges)
    us, vs, ws = nums[2::3], nums[3::3], nums[4::3]
    edges = sorted((w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs))
    parent = list(range(n))
    size = [1] * n
    total = 0
    unions = 0
    need = n - 1
    for p in edges:
        u = (p >> 16) & 0xFFFF
        v = p & 0xFFFF
        # find(u), path halving, inlined
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v), path halving, inlined
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += p >> 32
            unions += 1
            if unions == need:
                break
    return total if unions == need else -1


def _kruskal_tuples(n, edges):
    """Tuple-sort fallback for out-of-contract n > 65535 (never expected)."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    unions = 0
    need = n - 1
    for w, u, v in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            unions += 1
            if unions == need:
                break
    return total if unions == need else -1


def main():
    data = sys.stdin.buffer.read()
    out_name = None
    if not data:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        out_name = name[:-3] + ".out"
    ans = solve(data)
    text = str(ans) + "\n"
    if out_name is not None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
