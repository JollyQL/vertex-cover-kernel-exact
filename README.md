# vertex-cover-kernel-exact

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/JollyQL/vertex-cover-kernel-exact/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/JollyQL/vertex-cover-kernel-exact/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of up to 64 undirected
graphs (at most 40 vertices each), in pure Python, least CPU wins.

The cover size is `n - alpha`, where `alpha` is the independence
number. Each graph is split into connected components, degree-0/1
reductions peel leaves off (some maximum independent set contains
every leaf, so take the leaf and drop it with its neighbour), and
the survivors go to a bitmask branch and bound for `alpha`:
branch on a vertex, taking it into the independent set or dropping
it, with a greedy clique-cover colouring of the remaining graph as
the upper bound — an independent set meets each clique at most
once. Adjacency lives in Python integers, so neighbourhood
operations are single big-int ops, and a greedy independent set
seeds the incumbent before the search starts.

Verified against the kit's public examples (brief, edges and the
38-graph practice batch) and against brute force on small random
graphs.

## Run it

```sh
python3 main.py
```

Reads the batch from `/input/<id>.in` and writes one integer per
line to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
