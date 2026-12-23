# N-Queens, twice

**The same puzzle given to a search algorithm written by hand (A\*) and to a theorem prover (Z3), from 4 to 30 queens.**

```text
. . Q . . . . .
. . . . . Q . .        Place n queens on an n × n board
. . . Q . . . .        so that no two of them share
. Q . . . . . .        a row, a column or a diagonal.
. . . . . . . Q
. . . . Q . . .        n = 8, found by A*
. . . . . . Q .
Q . . . . . . .
```

![Overview of the results](Images/overview.png)

## What came out

**A\* works, but the heuristic is not the reason.** With one queen per move and *h* = queens still to place, every state has the same value: *f* = placed + missing = *n*. The heuristic is admissible and tells the search nothing, so the order of the queue decides everything. That is why 28 queens cost 1.88 million states and 29 queens only 745 thousand.

**Z3 is not slow, my first model was.** The homework writes the diagonals as one absolute value for every pair of queens and Z3 falls behind A\*. The rules can also be written with sums and differences that are all different, or with one Boolean per square:

| Median time, 3 seeds | n = 20 | n = 24 | n = 28 | n = 30 |
|:--|--:|--:|--:|--:|
| `pairs`, used in the homework | 0.51 s | 2.85 s | 13.23 s | over 120 s |
| `distinct`, three all-different constraints | 0.23 s | 0.93 s | 1.56 s | 3.51 s |
| `boolean`, at most one queen per line | 0.02 s | 0.01 s | 0.02 s | 0.02 s |

Times depend on the machine and on the version of Z3; the gap between the rows is what matters.

## Try it

```bash
git clone https://github.com/MashaUP/AI_Homework.git
cd AI_Homework
pip install -r requirements.txt

python main.py                   # one board with A*
python main_csp.py               # one board with Z3
python compare_encodings.py      # the table above, some minutes
python run_experiments.py        # the full benchmark of the report, n = 4 to 30, and its plots
```

`run_experiments.py` needs patience and about 2.4 million states in memory for the largest board. To run the tests: `pip install pytest && python -m pytest`.

## Files

| File | What it does |
|:--|:--|
| `nqueens_problem.py` | The puzzle: states, legal moves, goal |
| `astar.py` | A\* graph search with a priority queue |
| `nqueens_csp.py` | The homework model for Z3 |
| `compare_encodings.py` | The same puzzle in three encodings |
| `astar_metrics.py`, `csp_metrics.py` | The solvers with counters for time, states, memory and branching |
| `run_experiments.py` | Runs everything and draws the plots in `Images/` |
| [`Report.pdf`](Report.pdf) | The report handed in for the course |

The report came before this comparison: where it credits the heuristic, or blames the constraint solver, trust this page.

Artificial Intelligence course, Sapienza University of Rome, 2025/2026. By [Andrea Masciarelli](https://github.com/MashaUP), [MIT license](LICENSE).
