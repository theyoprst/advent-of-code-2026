import itertools

from collections.abc import Callable, Sequence


def _hash_checker(lines: Sequence[str]) -> Callable[[int, int], bool]:
    def is_hash(row: int, col: int) -> bool:
        return 0 <= row < len(lines) and 0 <= col < len(lines[row]) and lines[row][col] == "#"

    return is_hash


def _hashes(lines: Sequence[str]) -> list[tuple[int, int]]:
    return [(row, col) for row, line in enumerate(lines) for col, char in enumerate(line) if char == "#"]


def solve_p1(lines: Sequence[str]) -> int | str:
    is_hash = _hash_checker(lines)

    n_squares = 0
    for i, line in enumerate(lines):
        indices = [i for i, c in enumerate(line) if c == "#"]
        for i1, i2 in itertools.combinations(range(len(indices)), 2):
            x1, x2 = indices[i1], indices[i2]
            top = i
            left = x1
            right = x2
            bottom = top + (right - left)
            if is_hash(bottom, left) and is_hash(bottom, right):
                n_squares += 1
    return n_squares


def solve_p2(lines: Sequence[str]) -> int | str:
    """Count every square by treating each pair of points as one of its sides."""
    is_hash = _hash_checker(lines)

    n_squares = 0
    for (row1, col1), (row2, col2) in itertools.combinations(_hashes(lines), 2):
        # transpose vector (row2 - row1, col2 - col1) to get the other two points
        drow, dcol = col2 - col1, row1 - row2
        if is_hash(row1 + drow, col1 + dcol) and is_hash(row2 + drow, col2 + dcol):
            n_squares += 1
        if is_hash(row1 - drow, col1 - dcol) and is_hash(row2 - drow, col2 - dcol):
            n_squares += 1
    # every square is found once from each of its four sides
    assert n_squares % 4 == 0, f"n_squares = {n_squares} is not divisible by 4"
    return n_squares // 4


def solve_p2_diagonal(lines: Sequence[str]) -> int | str:
    """Same count, but each pair of points is taken as a diagonal instead of a side."""
    is_hash = _hash_checker(lines)

    n_squares = 0
    for (row1, col1), (row2, col2) in itertools.combinations(_hashes(lines), 2):
        # transpose vector (row2 - row1, col2 - col1) to get the other diagonal
        drow, dcol = col2 - col1, row1 - row2
        if (drow + dcol) % 2 != 0:
            # the other two points are not on the grid
            continue
        if is_hash((row1 + row2 + drow) // 2, (col1 + col2 + dcol) // 2) and is_hash(
            (row1 + row2 - drow) // 2, (col1 + col2 - dcol) // 2
        ):
            n_squares += 1
    # every square is found once from each of its two diagonals
    assert n_squares % 2 == 0, f"n_squares = {n_squares} is not divisible by 2"
    return n_squares // 2
