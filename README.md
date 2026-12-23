# COMP 5658 Assignment 2: Permutation Flow-Shop Scheduling

NEH and Iterated Greedy with insertion local search, minimizing the makespan.

## Quick start

Python 3.12, no extra packages.

    python main.py              # 10 runs per instance, prints the result table
    python -m unittest          # tests
    python compare_d.py         # how IG_D was chosen

The instances, run times and parameters are at the top of `main.py`.

## Adding an algorithm

1. Write it in its own file, for example `genetic_algorithm.py`. Use `makespan.py` to evaluate an order.
2. Stop at `time_limit` and return `best_order, best_value, best_time`.
3. In `main.py`, write a `run_...(p, time_limit)` function and add one line to `ALGORITHMS`.
4. Run `python -m unittest`. It also checks the new algorithm.

## Instances

Taillard (1993) benchmark files in `instances/`, 10 instances per file:
http://mistic.heig-vd.ch/taillard/problemes.dir/ordonnancement.dir/ordonnancement.html
