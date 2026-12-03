import collections
import math

from collections.abc import Sequence


def solve_p1(lines: Sequence[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common(3))


def solve_p2(lines: Sequence[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common()[-3:])
