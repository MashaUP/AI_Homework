import heapq

class SearchNode:
    # Helper class to manage the state, parent reference, and costs (g, h, f).
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h
    # Comparison operator needed for the priority queue (heapq) to order nodes by f-score
    def __lt__(self, other):
        return self.f < other.f

def h_remaining_queens(state, problem):
    # Simple heuristic: counts the number of queens left to place
    return problem.n - len(state)

def reconstruct_path(node):
    # Backtracks from the goal node to the start to build the solution path
    path = []
    while node is not None:
        path.append(node.state)
        node = node.parent
    return list(reversed(path))


def astar(problem, heuristic):
    # Initialization
    start_state = problem.initial_state()
    start_h = heuristic(start_state, problem)
    start_node = SearchNode(start_state, None, 0, start_h)

    # Priority queue to explore the lowest f-score nodes first
    frontier = []
    heapq.heappush(frontier, start_node)
    # Closed set to keep track of visited states and avoid cycles
    explored = set()
    # Main Search Loop
    while frontier:
        current = heapq.heappop(frontier)

        # Goal test
        if problem.is_goal(current.state):
            return reconstruct_path(current)
        # Skip processing if state has already been visited
        state_key = tuple(current.state)
        if state_key in explored:
            continue

        explored.add(state_key)
        # Expand Neighbors
        for succ in problem.successors(current.state):
            succ_key = tuple(succ)
            if succ_key in explored:
                continue
            # Calculate costs for the new node
            g = current.g + problem.cost(current.state, succ)
            h = heuristic(succ, problem)
            node = SearchNode(succ, current, g, h)
            heapq.heappush(frontier, node)

    return None