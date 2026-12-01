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
        uv run python "$dir/solve.py" < "$f"
        echo
    done
