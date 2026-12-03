import itertools
import sys

from collections.abc import Sequence


def solve_p1(lines: Sequence[str]) -> int | str:
    n_squares = 0
    for i, line in enumerate(lines):
        indices = [i for i, c in enumerate(line) if c == "#"]
        for i1, i2 in itertools.combinations(range(len(indices)), 2):
            x1, x2 = indices[i1], indices[i2]
            top = i
            left = x1
            right = x2
            bottom = top + (right - left)
            if bottom < len(lines) and lines[bottom][left] == "#" and lines[bottom][right] == "#":
                n_squares += 1
    return n_squares


def solve_p2(lines: Sequence[str]) -> int | str:
    def is_valid_point(p):
        row, col = p
        return 0 <= row < len(lines) and 0 <= col < len(lines[row]) and lines[row][col] == "#"

    n_squares = 0
    points = []
    for i, line in enumerate(lines):
        for j, c in enumerate(line):
            if c == "#":
                points.append((i, j))
    for ip1 in range(len(points)):
        for ip2 in range(ip1 + 1, len(points)):
            (row1, col1), (row2, col2) = points[ip1], points[ip2]
            # transpose vector (row2 - row1, col2 - col1) to get the other two points
            drow, dcol = col2 - col1, row1 - row2
            if is_valid_point((row1 + drow, col1 + dcol)) and is_valid_point((row2 + drow, col2 + dcol)):
                n_squares += 1
            if is_valid_point((row1 - drow, col1 - dcol)) and is_valid_point((row2 - drow, col2 - dcol)):
                n_squares += 1
    assert n_squares % 4 == 0, f"n_squares = {n_squares} is not divisible by 4"
    return n_squares // 4


def main(lines: Sequence[str]) -> int:
    print("Part 1:", solve_p1(lines))
    print("Part 2:", solve_p2(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.stdin.read().splitlines()))
