"""Exact minimum vertex cover size for a batch of small graphs.

The cover size is n - alpha, where alpha is the independence
number.  Each graph is split into connected components (isolated
vertices need no cover), degree-0/1 reductions peel leaves off
(some maximum independent set contains every leaf, so take the
leaf and drop it with its neighbour), and the survivors go to a
bitmask branch and bound for alpha: branch on a vertex, taking it
into the independent set or dropping it, with a clique-cover
colouring of the remaining graph as the upper bound -- an
independent set meets each clique at most once, so the colour
count bounds what a branch can still add.  A greedy independent
set seeds the incumbent before the search starts.  Adjacency is
held in Python integers, so neighbourhood operations are single
big-int ops.
"""

import os


def alpha(adj, n):
    """Independence number of the graph with adjacency masks `adj`."""
    if n == 0:
        return 0
    # Greedy seed, lowest degree first.
    best = 0
    chosen = 0
    for v in sorted(range(n), key=lambda v: adj[v].bit_count()):
        if not adj[v] & chosen:
            chosen |= 1 << v
            best += 1

    def expand(cands, depth):
        nonlocal best
        # Greedy clique cover of `cands`: colour classes are
        # cliques of the graph (independent sets of the
        # complement).  Vertices come out with non-decreasing
        # colours, and colour[i] bounds any independent set
        # inside verts[:i + 1].
        verts = []
        colours = []
        colour = 0
        uncoloured = cands
        while uncoloured:
            colour += 1
            avail = uncoloured
            uncoloured = 0
            while avail:
                bit = avail & -avail
                v = bit.bit_length() - 1
                avail ^= bit
                verts.append(v)
                colours.append(colour)
                # Neighbours of v may share its colour (they form
                # a clique with it); the rest wait for later ones.
                uncoloured |= avail & ~adj[v]
                avail &= adj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = verts[i]
            rest = cands & ~((1 << v) | adj[v])
            if rest:
                expand(rest, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            cands &= ~(1 << v)

    expand((1 << n) - 1, 0)
    return best


def cover_size(n, edges):
    """Minimum vertex cover size of one graph on vertices 0..n-1."""
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u

    total = 0
    unseen = (1 << n) - 1
    while unseen:
        bit = unseen & -unseen
        start = bit.bit_length() - 1
        unseen ^= bit
        if not adj[start]:
            continue
        # One connected component, by flood fill on masks.
        comp = bit
        frontier = adj[start]
        while frontier:
            comp |= frontier
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            frontier = nxt & ~comp
        unseen &= ~comp

        # Leaf peeling inside the component.
        alive = comp
        taken = 0
        changed = True
        while changed:
            changed = False
            rest = alive
            while rest:
                b = rest & -rest
                v = b.bit_length() - 1
                rest ^= b
                if not alive & b:
                    continue
                nbrs = adj[v] & alive
                if not nbrs:
                    alive ^= b
                    taken += 1
                    changed = True
                elif nbrs & (nbrs - 1) == 0:
                    alive &= ~(b | nbrs)
                    taken += 1
                    changed = True

        if alive:
            # Relabel the survivors 0..k-1 for the search.
            verts = []
            rest = alive
            while rest:
                b = rest & -rest
                verts.append(b.bit_length() - 1)
                rest ^= b
            index = {v: i for i, v in enumerate(verts)}
            sub = []
            for v in verts:
                mask = 0
                nbrs = adj[v] & alive
                while nbrs:
                    b = nbrs & -nbrs
                    mask |= 1 << index[b.bit_length() - 1]
                    nbrs ^= b
                sub.append(mask)
            taken += alpha(sub, len(verts))
        total += comp.bit_count() - taken
    return total


def main():
    name = next(f for f in os.listdir("/input") if f.endswith(".in"))
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    cases = nums[pos]
    pos += 1
    answers = []
    for _ in range(cases):
        n, m = nums[pos], nums[pos + 1]
        pos += 2
        edges = list(zip(nums[pos:pos + 2 * m:2],
                         nums[pos + 1:pos + 2 * m:2]))
        pos += 2 * m
        answers.append(str(cover_size(n, edges)))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w", encoding="utf-8") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
