# COMP 5658 Assignment 2: Permutation Flow-Shop Scheduling

NEH, Iterated Greedy and a genetic algorithm, minimizing the makespan. Iterated Greedy and the
genetic algorithm use the same insertion local search.

## Quick start

Python 3.12 or newer, no extra packages.

    python main.py              # 10 runs per instance, prints the result table
    python main.py GA           # the same, only for the genetic algorithm
    python -m unittest          # tests
    python compare_d.py         # how IG_D was chosen
    python compare_ls.py        # how GA_LS was chosen

`python main.py` takes about 15 minutes, because Iterated Greedy and the genetic algorithm use their
whole time limit in every run. Each row of the table is printed when it is ready.

The instances, run times and parameters are at the top of `main.py`.

## Adding an algorithm

1. Write it in its own file, for example `tabu_search.py`. Use `makespan.py` to evaluate an order.
2. Stop at `time_limit` and return `best_order, best_value, best_time`.
3. In `main.py`, write a `run_...(p, time_limit)` function and add one line to `ALGORITHMS`.
4. Run `python -m unittest`. It also checks the new algorithm.

## Instances

Taillard (1993) benchmark files in `instances/`, 10 instances per file:
http://mistic.heig-vd.ch/taillard/problemes.dir/ordonnancement.dir/ordonnancement.html
