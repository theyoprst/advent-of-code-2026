import collections
import math
import sys

from collections.abc import Sequence


def solve_p1(lines: Sequence[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common(3))


def solve_p2(lines: Sequence[str]) -> int | str:
    counter = collections.Counter(int(x) for x in lines)
    return math.prod(x for x, _ in counter.most_common()[-3:])


def main(lines: Sequence[str]) -> int:
    print("Part 1:", solve_p1(lines))
    print("Part 2:", solve_p2(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.stdin.read().splitlines()))
