import re
import typing

LINE_RE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")

class Instr(typing.NamedTuple):
    sign: int
    shift: int
    cond: tuple[str, int] | None


def parse(line: str) -> Instr:
    m = LINE_RE.fullmatch(line)
    if m is None:
        raise ValueError(f"bad line: {line!r}")
    add, sub, op, y = m.groups()
    sign, const = (1, int(add)) if add is not None else (-1, int(sub))
    return Instr(sign, const, (op, int(y)) if op is not None else None)


def solve_p1(lines: list[str]) -> int | str:
    acc = 2026
    for instr in map(parse, lines):
        if instr.cond is not None:
            op, y = instr.cond
            cond = acc < y if op == "<" else acc > y
            if not cond:
                continue
        acc = instr.sign * acc + instr.shift
    return acc


def solve_p2(lines: list[str]) -> int | str:
    curr = [(2026, 2026)]  # Segments are sorted and not-intersecting.
    for instr in map(parse, reversed(lines)):
        if instr.sign > 0:
            prev = [(lo - instr.shift, hi - instr.shift) for lo, hi in curr]
        else:
            prev = [(instr.shift - hi, instr.shift - lo) for lo, hi in reversed(curr)]

        if instr.cond is None:
            curr = prev
            continue
        op, y = instr.cond
        if op == "<":
            left = [(lo, min(hi, y - 1)) for lo, hi in prev if lo <= y - 1]
            right = [(max(lo, y), hi) for lo, hi in curr if hi >= y]
        else:
            right = [(max(lo, y + 1), hi) for lo, hi in prev if hi >= y + 1]
            left = [(lo, min(hi, y)) for lo, hi in curr if lo <= y]
        # left and right are separated by y: only left[-1] and right[0] can be adjacent.
        if left and right and left[-1][1] + 1 == right[0][0]:
            right[0] = (left[-1][0], right[0][1])
            left.pop()
        curr = left + right

    return sum(hi - lo + 1 for lo, hi in curr)
