import heapq
import time

class SearchNode:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f

def astar_with_metrics(problem, heuristic):
    start_time = time.time()

    start_state = problem.initial_state()
    start_node = SearchNode(start_state, None, 0, heuristic(start_state, problem))

    frontier = []
    heapq.heappush(frontier, start_node)
    explored = set()

    expanded_nodes = 0
    max_memory = 1  
    total_branching = 0
    nodes_with_children = 0

    max_branching_factor = 0
    min_branching_factor = float('inf')

    while frontier:
        current = heapq.heappop(frontier)

        # If goal is reached 
        if problem.is_goal(current.state):
            end_time = time.time()
            avg_branching_factor = (total_branching / nodes_with_children
                                    if nodes_with_children > 0 else 0)
            
            if min_branching_factor == float('inf'): min_branching_factor = 0

            return {
"solution": current.state,
                "time": end_time - start_time,
                "nodes_expanded": expanded_nodes,
                "max_memory": max_memory,
                "avg_branching_factor": avg_branching_factor,
                "max_branching_factor": max_branching_factor,
                "min_branching_factor": min_branching_factor
            }

        state_key = tuple(current.state)
        if state_key in explored:
            continue

        explored.add(state_key)
        expanded_nodes += 1

        children = problem.successors(current.state)
        n_children = len(children)

        if n_children > 0:
            total_branching += n_children
            nodes_with_children += 1
            if n_children > max_branching_factor: max_branching_factor = n_children
            if n_children < min_branching_factor: min_branching_factor = n_children

        for succ in children:
            succ_key = tuple(succ)
            if succ_key in explored:
                continue

            g = current.g + problem.cost(current.state, succ)
            h = heuristic(succ, problem)
            heapq.heappush(frontier, SearchNode(succ, current, g, h))

        max_memory = max(max_memory, len(frontier) + len(explored))

    # No solution found
    end_time = time.time()
    avg_branching_factor = (total_branching / nodes_with_children
                            if nodes_with_children > 0 else 0)
    return {
        "solution": None,
        "time": end_time - start_time,
        "expanded": expanded_nodes,
        "nodes_expanded": expanded_nodes,
        "max_memory": max_memory,
        "avg_branching_factor": avg_branching_factor,
        "max_branching_factor": 0,
        "min_branching_factor": 0
    }
