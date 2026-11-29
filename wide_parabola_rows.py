"""Exhaust all ordinary conflicts in one row of two degree-four to five layouts."""
from itertools import combinations, product

from field_bridge import square


def encode(v, p):
    return sum(a*(2*p)**i for i, a in enumerate(v))


def bounds(points, old_gaps):
    neighbors = [set() for _ in points]
    for i, j in combinations(range(len(points)), 2):
        if abs(points[i]-points[j]) in old_gaps:
            neighbors[i].add(j)
            neighbors[j].add(i)
    left = set(range(len(points)))
    independent = []
    while left:
        v = min(left, key=lambda i: (len(neighbors[i] & left), i))
        independent.append(v)
        left.difference_update(neighbors[v] | {v})
    assert all(j not in neighbors[i] for i,j in combinations(independent,2))

    # Independent sets can meet each clique of this partition at most once.
    cliques = []
    for v in sorted(range(len(points)), key=lambda i: (-len(neighbors[i]), i)):
        for clique in cliques:
            if clique <= neighbors[v]:
                clique.add(v)
                break
        else:
            cliques.append({v})
    assert all(j in neighbors[i] for c in cliques for i,j in combinations(c,2))
    return sum(map(len,neighbors))//2, len(independent), len(cliques)


def check(p, small_mod, large_mod):
    early = [encode(a+square(a, small_mod, p), p) for a in product(range(p), repeat=4)
             if 4*a[0] < p]
    old_gaps = {abs(a-b) for a,b in combinations(early,2)}
    assert len(old_gaps) == len(early)*(len(early)-1)//2
    layouts = [[], []]
    for r in product(range(p), repeat=3):
        y = square(r+(1,0), large_mod, p)
        layouts[0].append(encode(r+(y[4],)+y[:4], p))
        # Reduce the five ordinate coefficients modulo the old quartic.
        horizontal = tuple((a-y[4]*b) % p for a,b in zip(y, small_mod))
        layouts[1].append(encode(horizontal+r+(y[4],), p))
    for points in layouts:
        assert len(set(points)) == p**3
        print(p, len(early), len(points), *bounds(points, old_gaps))


if __name__ == '__main__':
    check(5, (2,0,0,0), (1,4,0,0,0))
    check(7, (1,1,0,0), (3,1,0,0,0))
