"""Check a conic family of forced inequalities by reconstructing integer marks."""
from itertools import product


def axis_edges(p):
    assert p % 8 == 3
    roots = {}
    for y in range(p):
        roots.setdefault(y*y % p, []).append(y)
    inverse_two = (p+1)//2

    def mark(t, v, q, z):
        # x=t+v*omega, z_field=q+z*omega, omega^2=2, alpha=2+omega.
        u0 = (t*t+2*v*v+2*q*q+4*q*z+4*z*z) % p
        u1 = (2*t*v+q*q+4*q*z+2*z*z) % p
        assert (u0 + 2*(t*q+2*v*z)) % p == 0
        digits = (t, v % p, u0, u1, q % p, z)
        return sum(a*(2*p)**i for i, a in enumerate(digits)), (t*z+v*q) % p

    edges = set()
    samples = 0
    ordinary = 0
    for t, z in product(range((p+3)//4, (p+1)//2), range(1, p)):
        q = (-t-2*z) % p
        if not q:
            continue
        for y in roots.get((-t*t*inverse_two-z*z) % p, []):
            if not y:
                continue
            corners = [mark(t, v, b, z) for b in (0, q) for v in (y-z, -y-z)]
            (a, u), (b, v), (c, r), (d, s) = corners
            assert u == v and r != s
            assert r == (2*t*z+2*z*z-(t+2*z)*y) % p
            assert s == (2*t*z+2*z*z+(t+2*z)*y) % p
            samples += 1
            if a+d == b+c:
                ordinary += 1
                edges.add(tuple(sorted((r, s))))
    return samples, ordinary, edges


if __name__ == '__main__':
    checks = ((19, 70, 32, 16), (43, 418, 208, 98), (83, 1680, 736, 358),
              (163, 6478, 2798, 1344), (283, 19738, 8824, 4152),
              (499, 61750, 27634, 13130))
    for p, expected_samples, expected_matches, expected_edges in checks:
        samples, ordinary, edges = axis_edges(p)
        assert (samples, ordinary, len(edges)) == (expected_samples, expected_matches, expected_edges)
        print(p, samples, ordinary, len(edges))
