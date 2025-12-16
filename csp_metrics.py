import time
from nqueens_csp import n_queens_csp


def csp_with_metrics(n):
    start = time.time()
    solution, stats = n_queens_csp(n)
    end = time.time()

    num_conflicts = stats.get('conflicts', 0)
    num_decisions = stats.get('decisions', 0)

    return {
        "solution": solution,
        "time": end - start,
        "conflicts": num_conflicts,
        "decisions": num_decisions
    }
