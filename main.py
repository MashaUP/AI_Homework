from nqueens_problem import NQueensProblem
from astar import astar, h_remaining_queens


def h_remaining_queens(state, problem):
    return problem.n - len(state)


if __name__ == "__main__":
    n = 8
    problem = NQueensProblem(n)

    solution = astar(problem, h_remaining_queens)

    if solution is None:
        print("No solution found")
    else:
        print(f"Solution found with {len(solution) - 1} moves:\n")
        final_state = solution[-1]
        problem.pretty_print(final_state)
