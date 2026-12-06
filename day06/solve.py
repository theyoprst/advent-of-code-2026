import collections
import itertools
import math

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Self

import numpy as np


@dataclass(frozen=True)
class Pos:
    row: int
    col: int

    def __add__(self, other: Self) -> Self:
        return type(self)(self.row + other.row, self.col + other.col)

    def __sub__(self, other: Self) -> Self:
        return type(self)(self.row - other.row, self.col - other.col)

    def transpose(self) -> Self:
        return type(self)(self.col, self.row)

    def rotate(self) -> Self:
        return type(self)(-self.col, self.row)


def parse_graph(lines: list[str]) -> dict[int, list[int]]:
    graph: dict[int, list[int]] = collections.defaultdict(list)
    for line in lines:
        (src_str, dsts) = line.split("-")
        src = int(src_str)
        for dst in map(int, dsts.split(",")):
            graph[src].append(dst)
            graph[dst].append(src)
    return graph


def build_grid(lines: list[str]) -> list[list[int]]:
    graph = parse_graph(lines)
    size = math.isqrt(len(graph))
    assert size * size == len(graph)
    assert size >= 3

    corner = next(node for node, neigh in graph.items() if len(neigh) == 2)

    grid = [[0] * size for _ in range(size)]
    grid[0][0] = corner
    seen = {corner}
    for col in range(1, size):
        prev = grid[0][col - 1]
        next_val = next(x for x in graph[prev] if x not in seen and len(graph[x]) < 4)
        grid[0][col] = next_val
        seen.add(next_val)
    for row in range(1, size):
        for col in range(0, size):
            top = grid[row - 1][col]
            (next_val,) = [x for x in graph[top] if x not in seen]
            grid[row][col] = next_val
            seen.add(next_val)
    return grid


def solve_p1(lines: list[str]) -> int | str:
    grid = build_grid(lines)
    size = len(grid)
    assert size % 2 == 1
    return grid[size // 2][size // 2]


def solve_p2(lines: list[str]) -> int | str:
    grid = build_grid(lines)
    size = len(grid)

    if size == 3:
        targets = {1: Pos(11, 20), 2: Pos(10, 22), 3: Pos(12, 20)}
        want = 7
    else:
        targets = {1: Pos(47, 30), 2: Pos(29, 59), 3: Pos(56, 35)}
        want = 2026

    def orientations() -> Iterator[dict[int, Pos]]:
        positions = {
            val: Pos(row, col)
            for row, line in enumerate(grid)
            for col, val in enumerate(line)
            if val in targets or val == want
        }
        for _ in range(2):
            positions = {key: p.transpose() for key, p in positions.items()}
            for _ in range(4):
                positions = {key: p.rotate() for key, p in positions.items()}
                yield positions

    for positions in orientations():
        shifts = {t_pos - positions[key] for key, t_pos in targets.items()}
        if len(shifts) == 1:
            (shift,) = shifts
            ans = positions[want] + shift
            return f"{ans.row},{ans.col}"

    raise AssertionError("Unreachable")


def solve_p2_numpy(lines: list[str]) -> int | str:
    grid = np.array(build_grid(lines))
    if grid.shape == (3, 3):
        targets = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        want = 7
    else:
        targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        want = 2026

    def pos(val: int) -> np.ndarray:
        (p,) = np.argwhere(grid == val)
        return p

    src = np.array([pos(key) for key in targets])
    dst = np.array(list(targets.values()))
    want_pos = pos(want)

    def orientations() -> Iterator[np.ndarray]:
        identity = np.identity(2, dtype=int)
        swap = np.array([[0, 1], [1, 0]])
        for perm in (identity, swap):
            for signs in itertools.product((1, -1), repeat=2):
                yield np.diag(signs) @ perm

    for m in orientations():
        shifts = dst - src @ m
        if (shifts == shifts[0]).all():
            (row, col) = want_pos @ m + shifts[0]
            return f"{row},{col}"

    raise AssertionError("Unreachable")
