# Run tests for every day, or for one day (just test 1)
test day="":
    #!/usr/bin/env bash
    set -euo pipefail
    args=(-v --durations=0 --durations-min=0)
    if [ -n '{{day}}' ]; then
        args+=(-k "$(printf 'day%02d' '{{day}}')")
    fi
    # pytest exits with 5 when nothing matched -- say so in plain words
    code=0
    uv run pytest "${args[@]}" || code=$?
    if [ "$code" -eq 5 ] && [ -n '{{day}}' ]; then
        echo "no cases for $(printf 'day%02d' '{{day}}') in tests/test_days.py" >&2
        exit 1
    fi
    exit "$code"

# Run a day's solution on every input*.txt (just run 1), or on one file (just run 1 input.txt)
run day file="":
    #!/usr/bin/env bash
    set -euo pipefail
    shopt -s nullglob

    dir=$(printf 'day%02d' '{{day}}')
    [ -f "$dir/solve.py" ] || { echo "no $dir/solve.py" >&2; exit 1; }

    if [ -n '{{file}}' ]; then
        files=("$dir/{{file}}")
    else
        files=("$dir"/input*.txt)
    fi

    if [ ${#files[@]} -eq 0 ]; then
        echo "no input*.txt in $dir" >&2
        exit 1
    fi

    for f in "${files[@]}"; do
        [ -f "$f" ] || { echo "no $f" >&2; exit 1; }
        echo "== $(basename "$f") =="
        uv run python aoc.py '{{day}}' < "$f"
        echo
    done

# Lint everything (just lint), or let ruff fix what it can (just lint --fix)
lint *args:
    uv run ruff check {{args}}

# Reformat every file (just fmt), or only report what would change (just fmt --diff)
fmt *args:
    uv run ruff format {{args}}

# Type-check everything (just types), or one path (just types day05)
types *args:
    uv run ty check {{args}}

# What CI would run: tests, lint, types and formatting, without changing anything
check:
    uv run pytest -q
    uv run ruff check
    uv run ty check
    uv run ruff format --check
