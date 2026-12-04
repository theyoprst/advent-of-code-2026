from collections.abc import Sequence


def is_cycle(barcode: str, cycle: int) -> bool:
    prefix = list(barcode[:cycle])

    def matches(chunk: str) -> bool:
        for i, ch in enumerate(chunk):
            if ch == "?":
                continue
            if prefix[i] == "?":
                prefix[i] = ch
                continue
            if prefix[i] != ch:
                return False
        return True

    chunks = -(len(barcode) // -cycle)  # ceil division
    return all(matches(barcode[i * cycle : (i + 1) * cycle]) for i in range(1, chunks))


def min_cycle(barcode: str) -> int:
    for cycle in range(1, len(barcode)):
        if is_cycle(barcode, cycle):
            return cycle
    return len(barcode)


def solve_p1(lines: Sequence[str]) -> int | str:
    return sum(min_cycle(line) for line in lines)


def solve_p2(lines: Sequence[str]) -> int | str:
    return min_cycle("".join(lines))
