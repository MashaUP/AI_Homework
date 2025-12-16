from nqueens_csp import n_queens_csp

if __name__ == "__main__":
    n = 8
    solution, stats = n_queens_csp(n)
    
    if solution is None:
        print("No solution found.")
    else:
        print(f"Solution found for n={n}: {solution}")
        print(f"Solver Stats: {stats}")
        # Visualize the solution on the board
        for row in range(n):
            board = ["." for _ in range(n)]
            board[solution[row]] = "Q"
            print(" ".join(board))
