import collections
import math


def solve_p1(lines: list[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common(3))


def solve_p2(lines: list[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common()[-3:])
