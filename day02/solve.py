import collections
import itertools

from collections.abc import Sequence

RING = "roygbv"
START = RING[0]
INDEX = {c: i for i, c in enumerate(RING)}


def steps(src: str, dst: str) -> int:
    src_i = INDEX[src]
    dst_i = INDEX[dst]
    diff = dst_i - src_i
    return diff if diff > 0 else len(RING) + diff


def solve_p1(lines: Sequence[str]) -> int | str:
    (program,) = lines
    return sum(steps(a, b) for a, b in itertools.pairwise(START + program))


def solve_p2(lines: Sequence[str]) -> int | str:
    """Longest distance the instructions can cover when run in any order."""
    (program,) = lines
    counter = collections.Counter(program)

    distance = 0
    prev_c = START
    order = START + RING[:0:-1]
    for c in order:
        if counter[c] > 0:
            distance += (counter[c] - 1) * len(RING) + steps(prev_c, c)
            prev_c = c

    return distance
