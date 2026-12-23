"""Both solvers must give valid boards, and agree when a board does not exist."""

import pytest

from astar import astar, h_remaining_queens
from compare_encodings import boolean, distinct, is_valid, pairs, solve
from csp_metrics import csp_with_metrics
from nqueens_csp import n_queens_csp
from nqueens_problem import NQueensProblem


@pytest.mark.parametrize("n", range(4, 13))
def test_astar_finds_a_valid_board(n):
    path = astar(NQueensProblem(n), h_remaining_queens)
    assert len(path) == n + 1          # the empty board, then one queen at a time
    assert len(path[-1]) == n and is_valid(path[-1])


@pytest.mark.parametrize("n", range(4, 11))
def test_csp_finds_a_valid_board(n):
    solution, stats = n_queens_csp(n)
    assert len(solution) == n and is_valid(solution)
    assert isinstance(stats, dict)


@pytest.mark.parametrize("n", [2, 3])
def test_boards_without_solution(n):
    assert astar(NQueensProblem(n), h_remaining_queens) is None
    assert n_queens_csp(n) == (None, {})
    assert csp_with_metrics(n)["solution"] is None


def test_the_heuristic_does_not_guide_the_search():
    """h = queens left and cost = queens placed: f is n for every state."""
    problem = NQueensProblem(6)
    states = [[]]
    while states:
        state = states.pop()
        assert len(state) + h_remaining_queens(state, problem) == problem.n
        states += problem.successors(state)


@pytest.mark.parametrize("encoding", [pairs, distinct, boolean])
@pytest.mark.parametrize("n", [4, 8, 10])
def test_every_encoding_solves_the_same_problem(encoding, n):
    assert solve(encoding, n, seed=0, timeout_ms=60_000) is not None
    assert solve(encoding, 3, seed=0, timeout_ms=60_000) is None
