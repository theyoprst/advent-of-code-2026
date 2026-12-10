import collections
import dataclasses
import heapq
import math
import typing


@dataclasses.dataclass(frozen=True, order=True)
class Pos:
    row: int
    col: int

    def __add__(self, other: typing.Self) -> typing.Self:
        return type(self)(self.row + other.row, self.col + other.col)


ALL_DIRECTIONS = [Pos(-1, 0), Pos(1, 0), Pos(0, -1), Pos(0, 1)]


def split_grids(lines: list[str]) -> typing.Iterator[list[str]]:
    chunk = list[str]()
    for line in lines:
        if line != "":
            chunk.append(line)
        else:
            yield chunk
            chunk = list[str]()
    if chunk:
        yield chunk


def solve_single_grid(lines: list[str]) -> int:
    grid = [list(line) for line in lines]
    robots = [Pos(row, col) for row, line in enumerate(grid) for col, ch in enumerate(line) if ch == "@"]

    q = collections.deque([(r, 0) for r in robots])
    min_dist = dict.fromkeys(robots, 0)
    while q:
        p, dist = q.popleft()
        if grid[p.row][p.col] == "#":
            continue
        for d in ALL_DIRECTIONS:
            nr = p + d
            if nr not in min_dist:
                min_dist[nr] = dist + 1
                q.append((nr, dist + 1))

    shelters = [Pos(row, col) for row, line in enumerate(grid) for col, ch in enumerate(line) if ch == "S"]

    return sum(min_dist[s] for s in shelters)


def solve_single_grid_broadcast(lines: list[str]) -> int:
    grid = [list(line) for line in lines]
    robots = tuple(Pos(row, col) for row, line in enumerate(grid) for col, ch in enumerate(line) if ch == "@")
    shelters = tuple(Pos(row, col) for row, line in enumerate(grid) for col, ch in enumerate(line) if ch == "S")

    dist_to_s = dict.fromkeys(shelters, 0)
    q = collections.deque([(s, 0) for s in shelters])
    while q:
        p, dist = q.popleft()
        for d in ALL_DIRECTIONS:
            np = p + d
            if grid[np.row][np.col] == "#":
                continue
            if np in dist_to_s:
                continue
            dist_to_s[np] = dist + 1
            q.append((np, dist + 1))

    def move(src: Pos, d: Pos):
        dst = src + d
        if grid[dst.row][dst.col] == "#":
            return src
        return dst

    def min_steps(pp: typing.Iterable[Pos]) -> int:
        return max(dist_to_s[p] for p in pp)

    q = [(min_steps(robots), 0, robots)]
    min_dist = {robots: 0}
    while q:
        _, minus_dist, pp = heapq.heappop(q)
        dist = -minus_dist
        if dist > min_dist[pp]:
            continue
        if min_steps(pp) == 0:
            return dist
        for d in ALL_DIRECTIONS:
            npp = tuple(move(p, d) for p in pp)
            if min_dist.get(npp, math.inf) <= dist + 1:
                continue
            min_dist[npp] = dist + 1
            heapq.heappush(q, (dist + 1 + min_steps(npp), -dist - 1, npp))

    raise AssertionError()


def solve_p1(lines: list[str]) -> int | str:
    return math.prod(solve_single_grid(ll) for ll in split_grids(lines))


def solve_p2(lines: list[str]) -> int | str:
    return math.prod(solve_single_grid_broadcast(ll) for ll in split_grids(lines))
