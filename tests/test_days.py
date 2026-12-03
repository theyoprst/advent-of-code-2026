"""Table tests for all days.

New day = one line in CASES.
"""

import importlib

from pathlib import Path
from typing import NamedTuple

import pytest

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
]


@pytest.mark.parametrize("part", [1, 2], ids=lambda part: f"p{part}")
@pytest.mark.parametrize("case", CASES, ids=lambda case: f"day{case.day:02d}-{Path(case.path).stem}")
def test_solve(case: Case, part: int) -> None:
    expected = getattr(case, f"p{part}")
    if expected is None:
        pytest.skip("not solved yet")

    path = ROOT / case.path
    if not path.exists():
        pytest.skip(f"no such file {case.path}")

    module = importlib.import_module(f"day{case.day:02d}.solve")
    solve = getattr(module, f"solve_p{part}")
    got = solve(path.read_text().splitlines())

    # int and str never compare equal, but say so plainly instead of "16 != '16'".
    assert type(got) is type(expected), f"expected {type(expected).__name__}, got {got!r}"
    assert got == expected
