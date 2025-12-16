from nqueens_problem import NQueensProblem
from astar_metrics import astar_with_metrics
from csp_metrics import csp_with_metrics
import matplotlib.pyplot as plt
import os


def h_remaining_queens(state, problem):
    # Simple heuristic: returns the number of queens yet to be placed
    return problem.n - len(state)


def run():
    # Data Collection Initialization 
    # A* Metrics
    astar_times = []
    astar_expanded = []
    astar_memory = []
    astar_avg_branching = []
    astar_max_branching = [] 
    astar_min_branching = []

    # CSP Metrics
    csp_times = []
    csp_conflicts = []
    csp_decisions = []

    # Print table header for real-time monitoring
    header = (
        f"{'n':<3} | {'A* Time':<9} | {'A* Exp':<9} | "
        f"{'Br(Avg)':<7} | {'Br(Max)':<7} | {'Br(Min)':<7} | "
        f"{'CSP Time':<9} | {'CSP Conf':<9} | {'CSP Dec':<9}"
    )
    print(header)
    print("-" * len(header))

    n_values = []
    # Benchmark Loop: Iterate through board sizes (N=4 to N=30)
    for n in range(4, 31):
        problem = NQueensProblem(n)

        # Execute both solvers and capture their performance metrics
        astar_result = astar_with_metrics(problem, h_remaining_queens)
        csp_result = csp_with_metrics(n)

        # Extract data safely 
        t_astar = astar_result.get('time', 0)
        n_expanded = astar_result.get('nodes_expanded', 0)

        br_avg = astar_result.get('avg_branching_factor', 0)
        br_max = astar_result.get('max_branching_factor', 0)
        br_min = astar_result.get('min_branching_factor', 0)
        t_csp = csp_result.get('time', 0)
        n_conflicts = csp_result.get('conflicts', 0)
        n_decisions = csp_result.get('decisions', 0)

        # Avoid log(0) errors in plots by setting a minimal epsilon for 0 times
        if t_astar == 0: t_astar = 1e-6
        if t_csp == 0: t_csp = 1e-6

        # Log current iteration results to console
        print(
            f"{n:<3} | "
            f"{t_astar:<9.4f} | "
            f"{n_expanded:<9} | "
            f"{br_avg:<7.2f} | "
            f"{br_max:<7} | "
            f"{br_min:<7} | "
            f"{t_csp:<9.4f} | "
            f"{n_conflicts:<9} | "
            f"{n_decisions:<9}"
        )

        # Store data for plotting
        n_values.append(n)

        astar_times.append(t_astar)
        astar_expanded.append(n_expanded)
        astar_memory.append(astar_result.get('max_memory', 0))
        
        astar_avg_branching.append(br_avg)
        astar_max_branching.append(br_max)
        astar_min_branching.append(br_min)

        csp_times.append(t_csp)
        csp_conflicts.append(n_conflicts)
        csp_decisions.append(n_decisions)
    
    # Sanitize data for log plots (replace 0 with epsilon)
    astar_expanded = [x if x > 0 else 1e-6 for x in astar_expanded]
    astar_memory   = [x if x > 0 else 1e-6 for x in astar_memory]

    # Calculate Heuristic Efficiency (Nodes Expanded / Total Search Space n^n)
    heuristic_efficiency = [
        expanded / (n**n) if n**n > 0 else 0
        for n, expanded in zip(n_values, astar_expanded)
    ]

    print("\nGenerating plots...")
    create_plots(n_values, 
                 astar_times, csp_times, 
                 astar_expanded, astar_memory, 
                 astar_avg_branching, astar_max_branching, astar_min_branching, 
                 heuristic_efficiency,
                 csp_conflicts, csp_decisions)
    print("Done! Check the .png files in your folder.")


def create_plots(n_values, 
                 astar_times, csp_times, 
                 astar_expanded, astar_memory, 
                 astar_avg_branching, astar_max_branching, astar_min_branching,
                 heuristic_efficiency,
                 csp_conflicts, csp_decisions):    
    # Visualization Setup
    output_dir = "Images"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")
    # Plot Generation 
    # Plot 1: Execution Time
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, astar_times, marker='o', label='A* (Search)', linewidth=2)
    plt.plot(n_values, csp_times, marker='s', label='CSP Solver', linewidth=2)
    plt.title('Execution Time: A* vs CSP')
    plt.xlabel('N (Board Size)')
    plt.ylabel('Time (seconds)')
    plt.yscale('log')
    plt.grid(True, which="both", ls="-", alpha=0.2)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '1_execution_time.png'))
    plt.close()

    # Plot 2: Nodes Expanded
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, astar_expanded, marker='o', color='green', label='A* Nodes Expanded')
    plt.title('A* Search Effort: Nodes Expanded')
    plt.xlabel('N')
    plt.ylabel('Count')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '2_nodes_expanded.png'))
    plt.close()

    # Plot 3: Max Memory
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, astar_memory, marker='^', color='purple', label='Max Nodes in Memory')
    plt.title('A* Space Complexity: Memory Usage')
    plt.xlabel('N')
    plt.ylabel('Nodes (Frontier + Explored)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '3_memory_usage.png'))
    plt.close()

    # Plot 4: Branching Factor
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, astar_max_branching, marker='^', linestyle='--', color='red', alpha=0.6, label='Max Branching')
    plt.plot(n_values, astar_avg_branching, marker='o', color='orange', linewidth=2, label='Avg Branching')
    plt.plot(n_values, astar_min_branching, marker='v', linestyle=':', color='green', alpha=0.6, label='Min Branching')
    
    plt.title('A* Search Properties: Branching Factors')
    plt.xlabel('N')
    plt.ylabel('Branching Factor')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '4_branching_factor.png'))
    plt.close()

    # Plot 5: Heuristic Efficiency
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, heuristic_efficiency, marker='o', color='red', label='Heuristic Efficiency')
    plt.title('A* Heuristic Efficiency: Nodes Expanded / n^n')
    plt.xlabel('N (Board Size)')
    plt.ylabel('Efficiency')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '5_heuristic_efficiency.png'))
    plt.close()

    # Plot 6: CSP Conflicts
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, csp_conflicts, marker='d', color='blue', label='CSP Conflicts')
    plt.title('CSP Solver Difficulty: Number of Conflicts')
    plt.xlabel('N')
    plt.ylabel('Conflicts')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '6_csp_conflicts.png'))
    plt.close()

    # Plot 7: CSP Decisions
    plt.figure(figsize=(10, 6))
    plt.plot(n_values, csp_decisions, marker='*', color='magenta', label='CSP Decisions')
    plt.title('CSP Solver Effort: Number of Decisions')
    plt.xlabel('N')
    plt.ylabel('Decisions')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig(os.path.join(output_dir, '7_csp_decisions.png'))
    plt.close()

if __name__ == "__main__":
    run()
