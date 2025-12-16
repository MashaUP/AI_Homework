## Artificial Intelligence Homework: N-Queens Solver

Artificial Intelligence 2025/2026
Andrea Masciarelli 1771443


## Project Description
This project implements and compares two distinct Artificial Intelligence techniques to solve the **N-Queens Problem**:

1.  **A* Search (A-Star):** A path-finding approach using the "Graph Search" algorithm with duplicate elimination. It utilizes a domain-specific heuristic (*Remaining Queens*) to guide the search towards the goal state.
2.  **Constraint Satisfaction Problem (CSP):** A declarative approach where the problem is modeled as a set of variables and constraints (row, column, and diagonal checks) and solved using the **Z3 Theorem Prover**.

The project includes an automated experimental pipeline (`run_experiments.py`) that scales the problem size from **N=4 to N=30**, collecting and visualizing metrics such as:
* Execution Time.
* Memory Usage (Frontier + Explored Set).
* Search Effort (Nodes Expanded).
* Branching Factors (Min, Max, Avg).
* CSP Metrics (Conflicts and Decisions).

## Prerequisites & Installation
The project is developed in **Python 3**. To run the code, you need to install the following external libraries:

* **z3-solver**: For the CSP implementation.
* **matplotlib**: To generate the performance plots.

### Installation
You can install the dependencies via `pip` by running the following command in your terminal:

```bash
pip install z3-solver matplotlib
```

## How to Run
To reproduce the experimental results and generate the plots:

1.  Clone this repository or download the source code.
2.  Open a terminal in the project root directory.
3.  Run the main experiment script:

```bash
python run_experiments.py
```

### Output
The script will:
* Print a summary table of the results in the console.
* Create a `results/` directory (if it doesn't exist).
* Save the generated plots (PNG images) inside the `results/` folder.

## Project Structure
* `astar.py`: Implementation of the A* algorithm and Node data structure.
* `nqueens_problem.py`: Definition of the environment, state representation, and successors.
* `nqueens_csp.py`: Implementation of the Z3 solver logic.
* `run_experiments.py`: Main entry point to run tests and plotting.
* `astar_metrics.py` & `csp_metrics.py`: Helper modules for data collection.