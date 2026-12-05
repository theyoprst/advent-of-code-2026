from collections.abc import Sequence
from dataclasses import dataclass
from typing import assert_never

P1_PRESSES = 3
MAX_VALUE = 9999


@dataclass(frozen=True)
class ButtonDigit:
    digit: int


@dataclass(frozen=True)
class ButtonMul:
    mul: int


@dataclass(frozen=True)
class ButtonDiv:
    div: int


@dataclass(frozen=True)
class ButtonReplace:
    from_digit: int
    to_digit: int


@dataclass(frozen=True)
class ButtonOct:
    pass


@dataclass(frozen=True)
class ButtonBksp:
    pass


type Button = ButtonDigit | ButtonMul | ButtonDiv | ButtonReplace | ButtonOct | ButtonBksp


def parse_button(token: str) -> Button:
    assert token.startswith("[")
    assert token.endswith("]")
    token = token[1:-1]
    if token == "oct":
        return ButtonOct()
    if token == "bksp":
        return ButtonBksp()
    if token.startswith("*"):
        return ButtonMul(int(token[1:]))
    if token.startswith("/"):
        return ButtonDiv(int(token[1:]))
    if len(token) == 1 and token.isdigit():
        return ButtonDigit(int(token))
    if "->" in token:
        from_digit, to_digit = map(int, token.split("->"))
        return ButtonReplace(from_digit, to_digit)
    raise ValueError(f"Unknown button: {token}")


def parse_buttons(line: str) -> list[Button]:
    return [parse_button(token) for token in line.split()]


def press(button: Button, val: int) -> int:
    match button:
        case ButtonDigit(digit):
            next_val = val * 10 + digit
        case ButtonMul(mul):
            next_val = val * mul
        case ButtonDiv(div):
            next_val = val // div
        case ButtonReplace(from_digit, to_digit):
            next_val = int(str(val).replace(str(from_digit), str(to_digit)))
        case ButtonOct():
            next_val = int(f"{val:o}")
        case ButtonBksp():
            next_val = val // 10
        case _:
            assert_never(button)
    return next_val if next_val <= MAX_VALUE else val


def solve_p1(lines: Sequence[str]) -> int | str:
    (buttons_line,) = lines
    buttons = parse_buttons(buttons_line)
    seen, frontier = {0}, {0}
    for _ in range(P1_PRESSES):
        frontier = {press(button, x) for x in frontier for button in buttons} - seen
        seen |= frontier
    return sum(seen)


def solve_p2(lines: Sequence[str]) -> int | str:
    (buttons_line,) = lines
    buttons = parse_buttons(buttons_line)
    seen, frontier = {0}, {0}
    while frontier:
        frontier = {press(button, x) for x in frontier for button in buttons} - seen
        seen |= frontier
    return sum(seen)
