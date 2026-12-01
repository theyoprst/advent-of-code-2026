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
    p1: str | None
    p2: str | None


CASES = [
    Case(1, "day01/input_example01.txt", p1="186276", p2="193050"),
    Case(1, "day01/input.txt", p1="134626765", p2="220355787"),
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

    assert solve(path.read_text().splitlines()) == expected
