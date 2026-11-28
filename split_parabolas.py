"""Check Sidon uniqueness at four and six digits using a mixed coordinate order."""
from itertools import combinations, combinations_with_replacement, product

from field_bridge import square


def witnesses(p):
    d = next(i for i in range(2, p) if pow(i, (p-1)//2, p) == p-1)
    small_modulus = (-d, 0)
    # A cubic without a base-field root is irreducible.
    large_modulus = next((b, a, 0) for a, b in product(range(p), repeat=2)
                         if all((t**3+a*t+b) % p for t in range(p)))
    early = [v+square(v, small_modulus, p)+(0, 0)
             for v in product(range(p), repeat=2) if 4*v[0] < p]
    later = []
    for b, c in product(range(p), repeat=2):
        if b == c == 0:
            continue
        inverse = pow((1-4*b*b*d) % p, -1, p)
        for r in range(p):
            # Real coefficient of (r+c*xi)/(1+2*b*xi).
            label = (r-2*b*c*d)*inverse % p
            if p <= 4*label < 2*p:
                y0, y1, y2 = square((r, b, c), large_modulus, p)
                later.append((r, y1, y0, y2, b, c))
    return early, later


def check(p):
    early, later = witnesses(p)
    threshold = (2*p)**4
    stride = (2*p)**6

    def encode(digits):
        return sum(v*(2*p)**i for i, v in enumerate(digits))

    values = [4*encode(v)+1 for v in early]+[4*encode(v)+2 for v in later]
    assert sum(n <= 4*threshold for n in values) == len(early)
    assert max(values) <= 4*stride
    sums = {a+b for a, b in combinations_with_replacement(values, 2)}
    assert len(sums) == len(values)*(len(values)+1)//2
    if p <= 7:
        def signed_gaps(points):
            gaps = set()
            for a, b in combinations(points, 2):
                gap = tuple((x-y) % p for x, y in zip(a,b))
                gaps.add(gap)
                gaps.add(tuple((-x) % p for x in gap))
            assert len(gaps) == len(points)*(len(points)-1)
            return gaps
        assert signed_gaps(early).isdisjoint(signed_gaps(later))
    print(p, len(early), len(later), len(values), len(sums))


if __name__ == "__main__":
    for prime in (5, 7, 11, 13, 17, 19):
        check(prime)
