"""Find necessary inequalities for every correction depending on the hidden digit."""
from collections import defaultdict
from itertools import combinations

from cone_blocks import blocks


def forced_pairs(p):
    _, later = blocks(p)
    entries = []
    groups = defaultdict(list)
    for x0, x1, y0, y1, z0, z1 in later:
        u = (x0*z1+x1*z0) % p
        digits = (x0, x1, y0, y1, z0, z1)
        mark = sum(a*(2*p)**i for i, a in enumerate(digits))
        entries.append((mark, u))
        groups[u].append(mark)

    equal_label_gaps = {abs(a-b) for group in groups.values() for a, b in combinations(group, 2)}
    forced = set()
    for (a, u), (b, v) in combinations(entries, 2):
        if u != v and abs(a-b) in equal_label_gaps:
            forced.add((min(u, v), max(u, v)))
    return forced


if __name__ == "__main__":
    for p, expected in ((7, 10), (11, 45), (13, 65), (17, 133), (19, 171), (23, 253)):
        forced = forced_pairs(p)
        assert len(forced) == expected
        print(p, len(forced), p*(p-1)//2)
