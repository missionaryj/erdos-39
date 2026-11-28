"""Build the 8-, 12-, and 18-digit example and sort all integer pair sums."""
from collections import Counter
from itertools import product

import numpy as np


def digits(value, radix, length):
    result = []
    for _ in range(length):
        value, digit = divmod(value, radix)
        result.append(digit)
    assert not value
    return tuple(result)


def encode(row, radix):
    return sum(v*radix**i for i, v in enumerate(row))


class Field729:
    """The multiplicative table of F_729, in a polynomial basis over F_3."""

    def __init__(self):
        size = 729
        self.trits = [digits(i, 3, 6) for i in range(size)]
        # Find a monic primitive sextic by testing the orbit of its root.
        for coefficients in product(range(3), repeat=6):
            if not coefficients[0]:
                continue
            powers = []
            seen = set()
            value = 1
            while value and value not in seen:
                seen.add(value)
                powers.append(value)
                row = self.trits[value]
                shifted = (0,) + row[:-1]
                value = encode([(a-row[-1]*b) % 3 for a, b in zip(shifted, coefficients)], 3)
            if len(powers) == size-1 and value == 1:
                break
        else:
            raise AssertionError("No primitive polynomial found")
        self.powers = powers
        self.logs = {v: i for i, v in enumerate(powers)}

    def add(self, *values):
        return encode([sum(column) % 3 for column in zip(*(self.trits[v] for v in values))], 3)

    def mul(self, a, b):
        return self.powers[(self.logs[a]+self.logs[b]) % 728] if a and b else 0

    def div(self, a, b):
        assert b
        return self.powers[(self.logs[a]-self.logs[b]) % 728] if a else 0


def coordinates(field, scalars, basis):
    table = {}
    for row in product(scalars, repeat=len(basis)):
        v = field.add(*(field.mul(a, b) for a, b in zip(row, basis)))
        assert v not in table
        table[v] = row
    return table


def three_levels():
    field = Field729()
    add, mul, div = field.add, field.mul, field.div
    sq = lambda a: mul(a, a)
    gen9 = field.powers[91]
    gen27 = field.powers[28]
    h9 = coordinates(field, range(3), (1, gen9))
    h27 = coordinates(field, range(3), (1, gen27, sq(gen27)))
    theta = field.powers[1]
    cubic9 = coordinates(field, h9, (1, theta, sq(theta)))
    xi = field.powers[14]
    assert sq(xi) == gen27
    quad27 = coordinates(field, h27, (1, xi))
    assert len(cubic9) == len(quad27) == 729

    def base_digits(x, y):
        r, b, c = cubic9[x]
        v0, v1, v2 = cubic9[y]
        return h9[r]+h9[v1]+h9[v0]+h9[v2]+h9[b]+h9[c]

    def label_real(r, b, c, nonsquare):
        # Re((r+c*xi)/(1+2*b*xi)) in characteristic three.
        den = add(1, mul(2, mul(sq(b), nonsquare)))
        return div(add(r, mul(mul(b, c), nonsquare)), den)

    early = []
    for a, b in product(h9, repeat=2):
        if h9[a][0] == 0:
            y0, y1 = add(sq(a), mul(gen9, sq(b))), mul(2, mul(a, b))
            early.append(encode(h9[a]+h9[b]+h9[y0]+h9[y1], 6))

    middle = []
    for x, (r, b, c) in cubic9.items():
        if (b or c) and h9[label_real(r, b, c, gen9)][0] == 1:
            a, _ = quad27[x]
            middle.append((h27[a][0], encode(base_digits(x, sq(x)), 6)))
    old_color = Counter(color for color, _ in middle).most_common(1)[0][0]
    middle = [n for color, n in middle if color == old_color]

    # Use theta^3=theta+constant for the last cubic extension over F_27.
    image = {add(mul(sq(a), a), mul(2, a)) for a in h27}
    constant = next(a for a in h27 if a not in image)
    large = []
    for b, c in product(h27, repeat=2):
        if not (b or c):
            continue
        bc2 = mul(2, mul(b, c))
        c2 = sq(c)
        for r in h27:
            if h27[label_real(r, b, c, gen27)][0] != (old_color+1) % 3:
                continue
            y0 = add(sq(r), mul(bc2, constant))
            y1 = add(mul(2, mul(r, b)), bc2, mul(c2, constant))
            y2 = add(sq(b), mul(2, mul(r, c)), c2)
            x_low, y_low = add(r, mul(xi, y1)), add(y0, mul(xi, y2))
            large.append(encode(base_digits(x_low, y_low)+h27[b]+h27[c], 6))
    spaced = []
    for n in sorted(large):
        if not spaced or n-spaced[-1] > 6**8:
            spaced.append(n)
    return early, middle, spaced


def verify_sums(levels):
    values = np.sort(np.array([19*n+3**i for i, level in enumerate(levels) for n in level],
                              dtype=np.int64))
    assert len(np.unique(values)) == len(values)
    size = len(values)*(len(values)+1)//2
    sums = np.empty(size, dtype=np.int64)
    offset = 0
    for i, value in enumerate(values):
        length = len(values)-i
        sums[offset:offset+length] = value+values[i:]
        offset += length
    sums.sort()
    assert not np.any(sums[1:] == sums[:-1])
    return int(size), [int(np.count_nonzero(values <= 19*6**k)) for k in (8,12,18)]


if __name__ == "__main__":
    levels = three_levels()
    print("Block sizes:", [len(level) for level in levels])
    print("Distinct unordered sums and cumulative checkpoint counts:", verify_sums(levels))
