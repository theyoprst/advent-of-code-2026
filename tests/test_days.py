"""Table tests for all days.

New day = one line in CASES. Each test case runs every implementation of each part, so a
second solve_pN_<variant> in a day is checked against the same expected answers.
"""

import contextlib

from pathlib import Path
from typing import NamedTuple

import pytest

import aoc

ROOT = Path(__file__).parent.parent


class Case(NamedTuple):
    """An input and expected outputs for it. None = not solved yet."""

    day: int
    path: str
    p1: int | str | None
    p2: int | str | None


CASES = [
    Case(1, "day01/input_example01.txt", p1=186276, p2=193050),
    Case(1, "day01/input.txt", p1=134626765, p2=220355787),
    Case(2, "day02/input_example01.txt", p1=16, p2=25),
    Case(2, "day02/input_example02.txt", p1=11, p2=31),
    Case(2, "day02/input_example03.txt", p1=30, p2=31),
    Case(2, "day02/input_example04.txt", p1=35, p2=35),
    Case(2, "day02/input_example05.txt", p1=16, p2=32),
    Case(2, "day02/input_example06.txt", p1=21, p2=33),
    Case(2, "day02/input_example07.txt", p1=37, p2=55),
    Case(2, "day02/input_example08.txt", p1=23, p2=103),
    Case(2, "day02/input.txt", p1=3963, p2=6427),
    Case(3, "day03/input_example01.txt", p1=1, p2=1),
    Case(3, "day03/input_example02.txt", p1=1, p2=1),
    Case(3, "day03/input_example03.txt", p1=1, p2=1),
    Case(3, "day03/input_example04.txt", p1=1, p2=5),
    Case(3, "day03/input_example05.txt", p1=2, p2=2),
    Case(3, "day03/input_example06.txt", p1=2, p2=2),
    Case(3, "day03/input_example07.txt", p1=2, p2=4),
    Case(3, "day03/input_example08.txt", p1=2, p2=3),
    Case(3, "day03/input_example09.txt", p1=5, p2=6),
    Case(3, "day03/input_example10.txt", p1=30, p2=50),
    Case(3, "day03/input_example11.txt", p1=0, p2=1),
    Case(3, "day03/input_example12.txt", p1=0, p2=1),
    Case(3, "day03/input_example13.txt", p1=0, p2=1),
    Case(3, "day03/input_example14.txt", p1=5, p2=6),
    Case(3, "day03/input_example15.txt", p1=0, p2=6),
    Case(3, "day03/input_example16.txt", p1=91, p2=196),
    Case(3, "day03/input.txt", p1=377, p2=1773),
    Case(4, "day04/input_example01.txt", p1=16, p2=29),
    Case(4, "day04/input_example02.txt", p1=31, p2=16),
    Case(4, "day04/input.txt", p1=8101, p2=1628),
    Case(5, "day05/input_example01.txt", p1=4268, p2=35332647),
    Case(5, "day05/input.txt", p1=21037, p2=40146633),
    Case(6, "day06/input_example01.txt", p1=6, p2="12,22"),
    Case(6, "day06/input.txt", p1=1347, p2="33,41"),
    Case(10, "day10/input_example01.txt", p1=48384, p2=11424),
    Case(10, "day10/input.txt", p1=37190016000, p2=695520000),
    Case(11, "day11/input_example01.txt", p1=3545, p2=40),
    Case(11, "day11/input.txt", p1=38347073, p2=144549295777798),
    Case(12, "day12/input_example01.txt", p1=19472200, p2=None),
    Case(12, "day12/input.txt", p1=955035694227354, p2=None),
]


def _id(test_case: Case, part: int, variant: str) -> str:
    name = f"day{test_case.day:02d}-{Path(test_case.path).stem}-p{part}"
    return f"{name}-{variant}" if variant else name


def _params() -> list[pytest.ParameterSet]:
    """Expand CASES over both parts and over each part's implementations."""
    params: list[pytest.ParameterSet] = []
    for test_case in CASES:
        for part in (1, 2):
            variants = [""]
            if getattr(test_case, f"p{part}") is not None:
                # Discovery needs the day imported, which happens at collection time.
                # A day that isn't written yet stays one param, for the test body to report.
                with contextlib.suppress(ModuleNotFoundError):
                    variants = list(aoc.solvers(test_case.day, part)) or [""]
            params += [pytest.param(test_case, part, v, id=_id(test_case, part, v)) for v in variants]
    return params


@pytest.mark.parametrize(("test_case", "part", "variant"), _params())
def test_solve(test_case: Case, part: int, variant: str) -> None:
    expected = getattr(test_case, f"p{part}")
    if expected is None:
        pytest.skip("not solved yet")

    path = ROOT / test_case.path
    if not path.exists():
        pytest.skip(f"no such file {test_case.path}")

    impls = aoc.solvers(test_case.day, part)
    assert variant in impls, f"no solve_p{part} in day{test_case.day:02d}/solve.py"
    got = impls[variant](path.read_text().splitlines())

    # int and str never compare equal, but say so plainly instead of "16 != '16'".
    assert type(got) is type(expected), f"expected {type(expected).__name__}, got {got!r}"
    assert got == expected
