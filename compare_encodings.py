"""One solver, three ways to write the same problem.

``nqueens_csp.py`` states the diagonals as one absolute-value constraint for every pair of
queens. Z3 also accepts two other encodings of exactly the same rules:

* ``pairs``    the original: Abs(q[i] - q[j]) != |i - j| for every pair
* ``distinct`` q[i] + i all different, q[i] - i all different
* ``boolean``  one Boolean per square, at most one true on each row, column and diagonal

Usage:
    python compare_encodings.py
    python compare_encodings.py --sizes 8 16 24 --seeds 5
"""

import argparse
import time
from collections import defaultdict
from statistics import median

from z3 import Abs, Bool, Distinct, Int, Or, PbLe, Solver, is_true, sat


def pairs(solver, n):
    queens = [Int(f"q{i}") for i in range(n)]
    for q in queens:
        solver.add(q >= 0, q < n)
    solver.add(Distinct(queens))
    for i in range(n):
        for j in range(i + 1, n):
            solver.add(Abs(queens[i] - queens[j]) != Abs(i - j))
    return lambda model: [model[q].as_long() for q in queens]


def distinct(solver, n):
    queens = [Int(f"q{i}") for i in range(n)]
    for q in queens:
        solver.add(q >= 0, q < n)
    solver.add(Distinct(queens))
    solver.add(Distinct([q + i for i, q in enumerate(queens)]))
    solver.add(Distinct([q - i for i, q in enumerate(queens)]))
    return lambda model: [model[q].as_long() for q in queens]


def boolean(solver, n):
    board = [[Bool(f"b{r}_{c}") for c in range(n)] for r in range(n)]
    lines = defaultdict(list)
    for r in range(n):
        for c in range(n):
            for key in (("row", r), ("col", c), ("down", r - c), ("up", r + c)):
                lines[key].append(board[r][c])
    for (kind, _), squares in lines.items():
        if len(squares) > 1:
            solver.add(PbLe([(s, 1) for s in squares], 1))
        if kind == "row":
            solver.add(Or(squares))
    return lambda model: [next(c for c in range(n) if is_true(model[board[r][c]])) for r in range(n)]


def is_valid(queens):
    n = len(queens)
    return all(len({f(r, c) for r, c in enumerate(queens)}) == n for f in (lambda r, c: c, lambda r, c: r + c, lambda r, c: r - c))


def solve(encoding, n, seed, timeout_ms):
    solver = Solver()
    solver.set("random_seed", seed)
    solver.set("timeout", timeout_ms)
    read = encoding(solver, n)
    start = time.perf_counter()
    result = solver.check()
    elapsed = time.perf_counter() - start
    if result != sat:
        return None
    if not is_valid(read(solver.model())):
        raise AssertionError(f"{encoding.__name__}: wrong solution for n={n}")
    return elapsed


def main():
    parser = argparse.ArgumentParser(description="Compare three Z3 encodings of N-Queens.")
    parser.add_argument("--sizes", type=int, nargs="+", default=[8, 12, 16, 20, 24, 28, 30])
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=120, help="seconds, per run")
    args = parser.parse_args()

    encodings = (pairs, distinct, boolean)
    print("median solving time in seconds, model building excluded")
    print(f"{'n':>4}" + "".join(f"{e.__name__:>12}" for e in encodings))
    for n in args.sizes:
        row = f"{n:>4}"
        for encoding in encodings:
            times = [solve(encoding, n, seed, args.timeout * 1000) for seed in range(args.seeds)]
            row += f"{'timeout':>12}" if None in times else f"{median(times):>12.2f}"
        print(row, flush=True)


if __name__ == "__main__":
    main()
