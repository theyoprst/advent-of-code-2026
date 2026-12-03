"""Runner for a day's solution:

    python aoc.py 3 < day03/input.txt

A day lives in dayNN/solve.py and exports solve_p1(lines) and solve_p2(lines), each
taking the input's lines and returning that part's answer.
Days are plain modules of functions - nothing in a day imports this file.

A part may have more than one implementation: solve_pN is the canonical one, and
any solve_pN_<variant> beside it is an alternative that must give the same answers.
The runner and the tests find them all by name, so a module-level helper must NOT be named solve_pN_something.
"""

import importlib
import sys

from collections.abc import Callable, Sequence
from types import ModuleType

# A part's answer is usually a number, but some days ask for a string.
Solver = Callable[[Sequence[str]], int | str]


def load_day(day: int) -> ModuleType:
    """Import dayNN/solve.py. Raises ModuleNotFoundError for a day that doesn't exist yet."""
    return importlib.import_module(f"day{day:02d}.solve")


def solvers(day: int, part: int) -> dict[str, Solver]:
    """Every implementation of a part, keyed by variant name -- "" for the canonical solve_pN."""
    prefix = f"solve_p{part}"
    found = {
        name.removeprefix(prefix).removeprefix("_"): fn
        for name, fn in vars(load_day(day)).items()
        if name == prefix or name.startswith(f"{prefix}_")
    }
    # "" sorts before any variant name, so the canonical implementation comes first.
    return dict(sorted(found.items()))


def main(argv: Sequence[str]) -> int:
    if len(argv) != 1 or not argv[0].isdigit():
        print("usage: python aoc.py <day> < input.txt", file=sys.stderr)
        return 2

    day = int(argv[0])
    try:
        parts = {part: solvers(day, part) for part in (1, 2)}
    except ModuleNotFoundError as exc:
        # Say it plainly for a day that isn't written yet, but let a broken import
        # inside the day itself surface with its traceback.
        if exc.name not in (f"day{day:02d}", f"day{day:02d}.solve"):
            raise
        print(f"no day{day:02d}/solve.py", file=sys.stderr)
        return 1

    lines = sys.stdin.read().splitlines()
    for part, impls in parts.items():
        if not impls:
            print(f"Part {part}: no solve_p{part} yet", file=sys.stderr)
            continue
        for variant, solve in impls.items():
            label = f"Part {part} ({variant})" if variant else f"Part {part}"
            print(f"{label}:", solve(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
