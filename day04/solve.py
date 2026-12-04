from collections.abc import Sequence


def has_period(barcode: str, period: int) -> bool:
    for offset in range(period):
        known = None
        for char in barcode[offset::period]:
            if char == "?":
                continue
            if known is None:
                known = char
            elif known != char:
                return False
    return True


def min_cycle(barcode: str) -> int:
    for cycle in range(1, len(barcode)):
        if has_period(barcode, cycle):
            return cycle
    return len(barcode)


def solve_p1(lines: Sequence[str]) -> int | str:
    return sum(min_cycle(line) for line in lines)


def solve_p2(lines: Sequence[str]) -> int | str:
    return min_cycle("".join(lines))
