"""Compare reflection orbits with direct modular and ordinary equal-sum counts."""
import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from random import Random

from cone_blocks import blocks
from field_bridge import square


def geometry(p):
    d = next(i for i in range(2, p) if pow(i, (p-1)//2, p) == p-1)
    els = list(product(range(p), repeat=2))
    sq = {x: square(x, (-d, 0), p) for x in els}
    nonsquares = set(els) - set(sq.values())
    alpha = min(nonsquares)

    def add(x, y):
        return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)

    def mul(x, y):
        return ((x[0]*y[0]+d*x[1]*y[1]) % p, (x[0]*y[1]+x[1]*y[0]) % p)

    gamma = next(g for g in els if add(mul(alpha, sq[g]), (-1, 0)) in nonsquares)

    def ordinate(v):
        return add(sq[v[:2]], mul(alpha, sq[v[2:]]))

    def form(v):
        x, z = v[:2], v[2:]
        y = ordinate(v)
        return (mul(gamma, y)[0]+2*mul(x, z)[0]) % p

    def partner(v):
        # Multiply the conjugate over L by h=theta*sqrt(d) and divide by
        # x^2-alpha*z^2. This h spans the common kernel in this basis.
        x, z = v[:2], v[2:]
        az2 = mul(alpha, sq[z])
        norm = add(sq[x], (-az2[0], -az2[1]))
        a, b = norm
        inv_norm = pow((a*a-d*b*b) % p, -1, p)
        scalar = mul((0, 1), (a*inv_norm % p, -b*inv_norm % p))
        return mul(mul(alpha, (-z[0], -z[1])), scalar) + mul(x, scalar)

    return form, partner, ordinate


def direction(v, p):
    pivot = next(a for a in v if a)
    inverse = pow(pivot, -1, p)
    return tuple(a*inverse % p for a in v)


def orbit_total(p):
    form, partner, _ = geometry(p)
    cone_size = p**3-p*(p-1)
    total = 0
    for first in range(4):
        for tail in product(range(p), repeat=3-first):
            d = (0,)*first + (1,) + tail
            e = direction(partner(d), p)
            assert e != d and direction(partner(e), p) == d
            if d > e or not (form(d) and form(e)):
                continue
            # det(Q) is a nonsquare. W=(d,e)^perp splits if -det(W) is a square.
            split = pow((-form(d)*form(e)) % p, (p-1)//2, p) == p-1
            fixed_both = 2*p-1 if split else 1
            free_points = cone_size-2*p*p+fixed_both
            assert free_points % 4 == 0
            total += free_points//4
    return total


def collisions(points, p, modular):
    totals = Counter()
    if modular:
        for u, v in combinations(points, 2):
            totals[tuple((a+b) % p for a, b in zip(u, v))] += 1
    else:
        marks = [sum(a*(2*p)**i for i, a in enumerate(u)) for u in points]
        for a, b in combinations(marks, 2):
            totals[a+b] += 1
    return sum(k*(k-1)//2 for k in totals.values())


def full_points(p):
    form, _, ordinate = geometry(p)
    for pt in product(range(p), repeat=4):
        if form(pt) == 0:
            yield pt[:2]+ordinate(pt)+pt[2:]


def sample(p, trials):
    form, partner, ordinate = geometry(p)
    rng = Random(39)
    inv = {i: pow(i, -1, p) for i in range(1, p)}

    def random_vector():
        return tuple(rng.randrange(p) for _ in range(4))

    def reflected(point, v, qv):
        summed = tuple((a+b) % p for a, b in zip(point, v))
        # The input point is on the cone, so Q(point)=0.
        c = (form(summed)-qv)*inv[qv] % p
        return tuple((a-c*b) % p for a, b in zip(point, v))

    seed = random_vector()
    while not any(seed) or form(seed):
        seed = random_vector()
    cone_size = p**3-p*(p-1)
    modular = ordinary = 0
    for _ in range(trials):
        # Reflecting a fixed vertex in the direction of its chord reaches
        # each cone point off its generator by one projective direction.
        if rng.randrange(cone_size) < p:
            scale = rng.randrange(p)
            point = tuple(scale*a % p for a in seed)
        else:
            while True:
                v = random_vector()
                qv = form(v)
                if qv:
                    point = reflected(seed, v, qv)
                    if point != seed:
                        break
        d = random_vector()
        while not any(d):
            d = random_vector()
        e = partner(d)
        qd, qe = form(d), form(e)
        if not qd or not qe:
            continue
        b, c = reflected(point, d, qd), reflected(point, e, qe)
        if point == b or point == c:
            continue
        f = tuple((v+w-u) % p for u, v, w in zip(point, b, c))
        corners = (point, b, c, f)
        if not all(p <= 4*v[0] < 2*p and any(v[2:]) for v in corners):
            continue
        modular += 1
        assert all(form(v) == 0 for v in corners)
        digit_rows = [v+ordinate(v) for v in corners]
        ordinary += all(first+last == second+third for first, second, third, last in zip(*digit_rows))
    return modular, ordinary


def verify_corrections():
    path = Path(__file__).parent / "data" / "cone-corrections.json"
    for key, digits in json.loads(path.read_text()).items():
        p = int(key)
        old, later = blocks(p)
        assert len(digits) == len(later)
        stride = (2*p)**6
        labels = [0]*len(old) + [int(digit) for digit in digits]
        points = old + later
        marks = [1 + sum(a*(2*p)**i for i, a in enumerate(point)) + label*stride
                 for point, label in zip(points, labels)]
        assert sum(n <= (2*p)**4 for n in marks) == len(old)
        assert max(marks) <= (1+max(labels))*stride
        sums = {a+b for a, b in combinations_with_replacement(marks, 2)}
        assert len(sums) == len(points)*(len(points)+1)//2
        print("Full repaired set:", p, len(old), len(later), 1+max(labels), len(sums))


if __name__ == "__main__":
    for p in (5, 7, 11, 13, 17):
        full = orbit_total(p)
        if p <= 11:
            assert full == collisions(list(full_points(p)), p, True)
        _, marks = blocks(p)
        modular = collisions(marks, p, True)
        ordinary = collisions(marks, p, False)
        print(p, len(marks), full, modular, ordinary)
    verify_corrections()
    p, trials = 101, 100000
    print("Sampled oriented incidences:", p, trials, *sample(p, trials))
