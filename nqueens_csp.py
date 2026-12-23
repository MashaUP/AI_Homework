from z3 import *

def n_queens_csp(n):
    # Create a solver
    solver = Solver()

    # Create variables for each queen (n variables, one per row)
    queens = [Int(f"q{i}") for i in range(n)]

    # Domain constraints: Columns must be within valid board boundaries [0, n-1]
    for q in queens:
        solver.add(q >= 0, q < n)

    # Column constraint: All queens must be placed in distinct columns
    solver.add(Distinct(queens))

    # Diagonal constraint: No two queens can share a diagonal
    for i in range(n):
        for j in range(i + 1, n):
            solver.add(Abs(queens[i] - queens[j]) != Abs(i - j))

    # Solve the CSP
    if solver.check() == sat:
        model = solver.model()
        # Extract the solution
        solution = [model[queens[i]].as_long() for i in range(n)]
        
        # Extract Z3 statistics
        stats_obj = solver.statistics()
        stats = {k: v for k, v in stats_obj}

        return solution, stats
    else:
        # No solution (n = 2 and n = 3): keep the (solution, stats) shape the callers expect
        return None, {}
