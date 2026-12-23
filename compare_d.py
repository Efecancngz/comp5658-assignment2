"""Compare values of d for Iterated Greedy (this is how IG_D in main.py is chosen).

Uses instances 2 and 3 of each file, so the instances in main.py stay unseen.
"""

import random
from concurrent.futures import ProcessPoolExecutor

from instance import read_instances
from iterated_greedy import iterated_greedy
from main import IG_T, INSTANCE_DIR
from makespan import makespan

D_VALUES = [2, 4, 6, 8]
# (file, time limit of one run in seconds): 0.03 * jobs * machines
FILES = [
    ("tai20_5.txt", 3.0),
    ("tai20_10.txt", 6.0),
    ("tai20_20.txt", 12.0),
    ("tai50_5.txt", 7.5),
    ("tai50_10.txt", 15.0),
]
NUMBERS = [2, 3]
RUNS = 5
WORKERS = 5  # runs at the same time; fewer than the 6 cores


def one_run(task):
    """Return the percentage above the upper bound for one run."""
    file_name, time_limit, number, seed, d = task
    instance = read_instances(INSTANCE_DIR / file_name)[number - 1]
    p = instance["p"]
    times = [x for row in p for x in row]
    temperature = IG_T * sum(times) / len(times) / 10
    random.seed(seed)
    order, value, _ = iterated_greedy(p, d, temperature, time_limit)
    if sorted(order) != list(range(instance["n"])) or makespan(order, p) != value:
        raise ValueError(f"wrong result: {task}")
    return 100 * (value - instance["upper"]) / instance["upper"]


def main():
    # d changes fastest, so every d value runs under the same computer load.
    tasks = [
        (file_name, time_limit, number, seed, d)
        for file_name, time_limit in FILES
        for number in NUMBERS
        for seed in range(1, RUNS + 1)
        for d in D_VALUES
    ]
    with ProcessPoolExecutor(WORKERS) as pool:
        gaps = dict(zip(tasks, pool.map(one_run, tasks)))

    print("Average percentage above the upper bound")
    print(f"{'Instance':<14}" + "".join(f"{'d=' + str(d):>8}" for d in D_VALUES))
    for file_name, _ in FILES:
        for number in NUMBERS:
            print(f"{file_name.removesuffix('.txt')} #{number}".ljust(14), end="")
            for d in D_VALUES:
                runs = [g for t, g in gaps.items() if (t[0], t[2], t[4]) == (file_name, number, d)]
                print(f"{sum(runs) / len(runs):>8.3f}", end="")
            print()
    print(f"{'Average':<14}", end="")
    for d in D_VALUES:
        runs = [g for t, g in gaps.items() if t[4] == d]
        print(f"{sum(runs) / len(runs):>8.3f}", end="")
    print()


if __name__ == "__main__":
    main()
