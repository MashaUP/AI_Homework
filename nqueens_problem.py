
class NQueensProblem:
    # Defines the N-Queens problem.
    def __init__(self, n):
        self.n = n
    # Problem Definition 
    def initial_state(self):
        # Start with an empty board (no queens placed)
        return []

    def is_goal(self, state):
        # Goal is reached when we have successfully placed N queen
        return len(state) == self.n

    # Constraint Logic 
    def is_safe(self, state, col):
        # Check if placing a queen at the given column is safe
        row = len(state)
        for r, c in enumerate(state):
            # Same column
            if c == col:
                return False
            # Same diagonal
            if abs(r - row) == abs(c - col):
                return False
        return True
    # State Expansion 
    def successors(self, state):
        # Generate all possible successor states by placing a queen in the next row
        successors = []

        for col in range(self.n):
            # Only add the state if the move is valid
            if self.is_safe(state, col):
                new_state = state + [col]
                successors.append(new_state)

        return successors

    def cost(self, state, successor):
        # Uniform cost for each action
        return 1

    def pretty_print(self, state):
        # Renders the board: 'Q' for queen, '.' for empty space
        board = []
        for row in range(self.n):
            line = []
            for col in range(self.n):
                if row < len(state) and state[row] == col:
                    line.append("Q")
                else:
                    line.append(".")
            board.append(" ".join(line))

        print("\n".join(board))
        print()
