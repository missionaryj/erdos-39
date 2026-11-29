"""Verify prefix balancing and level coding on ordinary Sidon blocks."""
from itertools import combinations, combinations_with_replacement

from difference_blocks import differences_unique
from interlaced import marked
from split_parabolas import witnesses


def rotated_parts(block, width):
    # A minimum of width*count([0,t)) - size*t is attained just
    # before an occupied position, or at 0.
    points = sorted(block)
    n = len(points)
    start = min(enumerate(points), key=lambda item: width*item[0]-n*item[1])[1]
    return ([v-start for v in points if v >= start],
            [v+width-start for v in points if v < start])


def check_prefix(parts, width):
    points = sorted(parts[0]+parts[1])
    n = len(points)
    assert all(count*width >= n*next_point for count, next_point in enumerate(points))
    assert points[-1] < width


def main():
    count = 0
    for width in range(1, 13):
        for size in range(1, width+1):
            for block in combinations(range(width), size):
                check_prefix(rotated_parts(block, width), width)
                count += 1
    early, later = witnesses(11)
    pieces = []
    for rows, width in ((early, 22**4), (later, 22**6)):
        block = [sum(d*22**i for i,d in enumerate(row)) for row in rows]
        parts = rotated_parts(block, width)
        check_prefix(parts, width)
        pieces.extend(parts)
    assert differences_unique(pieces)
    values = [marked(i,x) for i,part in enumerate(pieces,1) for x in part]
    size = len({a+b for a,b in combinations_with_replacement(values,2)})
    assert size == len(values)*(len(values)+1)//2
    print(count, len(values), size)


if __name__ == '__main__':
    main()
