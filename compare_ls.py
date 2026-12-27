"""Compare local search probabilities for the GA (this is how GA_LS in main.py is chosen).

Uses the same instances, runs and time limits as compare_d.py.
A probability of 0 is the genetic algorithm without local search.
"""

import random
from concurrent.futures import ProcessPoolExecutor

from compare_d import FILES, NUMBERS, RUNS, WORKERS
from genetic_algorithm import genetic_algorithm
from instance import read_instances
from main import GA_DECAY, GA_MUTATION, GA_SIZE, GA_THRESHOLD, INSTANCE_DIR
from makespan import makespan

LS_VALUES = [0, 0.05, 0.1, 0.2, 0.5]


def one_run(task):
    """Return the percentage above the upper bound for one run."""
    file_name, time_limit, number, seed, ls_rate = task
    instance = read_instances(INSTANCE_DIR / file_name)[number - 1]
    p = instance["p"]
    random.seed(seed)
    order, value, _ = genetic_algorithm(
        p, GA_SIZE, GA_MUTATION, GA_DECAY, GA_THRESHOLD, ls_rate, time_limit
    )
    if sorted(order) != list(range(instance["n"])) or makespan(order, p) != value:
        raise ValueError(f"wrong result: {task}")
    return 100 * (value - instance["upper"]) / instance["upper"]


def main():
    # The probability changes fastest, so every value runs under the same load.
    tasks = [
        (file_name, time_limit, number, seed, ls_rate)
        for file_name, time_limit in FILES
        for number in NUMBERS
        for seed in range(1, RUNS + 1)
        for ls_rate in LS_VALUES
    ]
    with ProcessPoolExecutor(WORKERS) as pool:
        gaps = dict(zip(tasks, pool.map(one_run, tasks)))

    print("Average percentage above the upper bound")
    print(f"{'Instance':<14}" + "".join(f"{'ls=' + str(v):>9}" for v in LS_VALUES))
    for file_name, _ in FILES:
        for number in NUMBERS:
            print(f"{file_name.removesuffix('.txt')} #{number}".ljust(14), end="")
            for v in LS_VALUES:
                runs = [g for t, g in gaps.items() if (t[0], t[2], t[4]) == (file_name, number, v)]
                print(f"{sum(runs) / len(runs):>9.3f}", end="")
            print()
    print(f"{'Average':<14}", end="")
    for v in LS_VALUES:
        runs = [g for t, g in gaps.items() if t[4] == v]
        print(f"{sum(runs) / len(runs):>9.3f}", end="")
    print()


if __name__ == "__main__":
    main()
