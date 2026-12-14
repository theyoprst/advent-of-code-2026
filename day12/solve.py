import collections
import heapq
import itertools
import math
import typing


class Room(typing.NamedTuple):
    id: str
    template: list[str]
    mundane: list[str]


class Pos(typing.NamedTuple):
    row: int
    col: int


Side = typing.Literal["U", "D", "R", "L"]

# Block of each level has up to 1 entrypoint for each side, exactly in the middle.
# The solution relies on that, also it validates it on the go.
# BlockEdges contains distances between middles of the edges of the same block.
BlockEdges = dict[Side, dict[Side, int]]

SIDE_DIR: dict[Side, Pos] = {
    "U": Pos(-1, 0),
    "D": Pos(1, 0),
    "L": Pos(0, -1),
    "R": Pos(0, 1),
}

OPPOSITE_SIDE: dict[Side, Side] = {
    "U": "D",
    "D": "U",
    "L": "R",
    "R": "L",
}


def parse_rooms(lines: list[str]) -> dict[str, Room]:
    blocks = [list(g) for nonempty, g in itertools.groupby(lines, key=bool) if nonempty]
    rooms = [
        Room(header[0].split('"')[1], template, mundane)
        for header, template, mundane in zip(blocks[::3], blocks[1::3], blocks[2::3], strict=True)
    ]
    return {room.id: room for room in rooms}


def mundane_block_edges(lines: list[str]) -> BlockEdges:
    n = len(lines)
    edges = BlockEdges()

    def at(pos: Pos) -> str:
        row, col = pos
        if 0 <= row < len(lines) and 0 <= col < len(lines[row]):
            return lines[row][col]
        return "#"

    sides: dict[Pos, Side] = {
        Pos(n // 2, 0): "L",
        Pos(n // 2, n - 1): "R",
        Pos(0, n // 2): "U",
        Pos(n - 1, n // 2): "D",
    }
    for x in range(n):
        if x == n // 2:
            continue
        assert lines[0][x] == "#"
        assert lines[n - 1][x] == "#"
        assert lines[x][0] == "#"
        assert lines[x][n - 1] == "#"

    def bfs(start: Pos):
        assert at(start) == "."
        edges[sides[start]] = dict[Side, int]()
        dist = {start: 0}
        queue = collections.deque([start])
        while queue:
            pos = queue.popleft()
            row, col = pos
            for drow, dcol in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nrow, ncol = row + drow, col + dcol
                npos = Pos(nrow, ncol)
                if npos not in dist and at(npos) == ".":
                    dist[npos] = dist[pos] + 1
                    queue.append(npos)
        for other in sides:
            if other == start:
                continue
            if other in dist:
                edges[sides[start]][sides[other]] = dist[other]

    for side in sides:
        bfs(side)

    return {k: v for k, v in edges.items() if v}


class Vertex(typing.NamedTuple):
    pos: Pos
    side: Side


def template_block_edges(template: list[str], blocks: dict[str, BlockEdges]) -> BlockEdges:
    n = len(template)

    def is_edge(v: Vertex):
        return (
            (v.pos.row == 0 and v.side == "U")
            or (v.pos.row == n - 1 and v.side == "D")
            or (v.pos.col == 0 and v.side == "L")
            or (v.pos.col == n - 1 and v.side == "R")
        )

    vertex: dict[tuple[int, int, Side], Vertex] = {
        (row, col, side): Vertex(Pos(row, col), side)
        for row, line in enumerate(template)
        for col, ch in enumerate(line)
        for side in blocks[ch]
    }

    adj: dict[Vertex, list[tuple[int, Vertex]]] = {}
    for (row, col, side), v in vertex.items():
        ch = template[row][col]
        conns = [(dist, vertex[row, col, other_side]) for other_side, dist in blocks[ch][side].items()]
        dr, dc = SIDE_DIR[side]
        opposite = vertex.get((row + dr, col + dc, OPPOSITE_SIDE[side]))
        if opposite is not None:
            conns.append((1, opposite))
        adj[v] = conns

    edge_vertices = [v for v in vertex.values() if is_edge(v)]

    def dist_to_edges(start: Vertex) -> dict[Vertex, int]:
        dist = {start: 0}
        queue = [(0, start)]
        while queue:
            du, u = heapq.heappop(queue)
            if du > dist[u]:
                continue
            for duv, v in adj[u]:
                dv = duv + du
                if dv < dist.get(v, math.inf):
                    dist[v] = dv
                    heapq.heappush(queue, (dv, v))
        return {v: dist[v] for v in edge_vertices if v != start and v in dist}

    edges_graph = {v: d for v in edge_vertices if (d := dist_to_edges(v))}

    allowed: set[Vertex] = {
        Vertex(Pos(0, n // 2), "U"),
        Vertex(Pos(n - 1, n // 2), "D"),
        Vertex(Pos(n // 2, 0), "L"),
        Vertex(Pos(n // 2, n - 1), "R"),
    }
    assert allowed.issuperset(edges_graph.keys())

    return {u.side: {v.side: weight for v, weight in neigh.items()} for u, neigh in edges_graph.items()}


RECURSIVE_EXPANSIONS = 8


def solve_p1(lines: list[str]) -> int | str:
    rooms = parse_rooms(lines)
    blocks = {room.id: mundane_block_edges(room.mundane) for room in rooms.values()}
    for _ in range(RECURSIVE_EXPANSIONS):
        nblocks = {}
        for room in rooms.values():
            nblocks[room.id] = template_block_edges(room.template, blocks)
        blocks = nblocks
    return template_block_edges(rooms["T"].template, blocks)["L"]["R"]
