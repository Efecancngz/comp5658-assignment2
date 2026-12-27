import math
import random
import sys
import time
from pathlib import Path

from genetic_algorithm import genetic_algorithm
from instance import read_instances
from iterated_greedy import iterated_greedy
from makespan import makespan
from neh import neh

# (file, which instance in the file, time limit of one run in seconds)
# The time limit is 0.03 * jobs * machines.
EXPERIMENTS = [
    ("tai20_5.txt", 1, 3.0),
    ("tai20_10.txt", 1, 6.0),
    ("tai20_20.txt", 1, 12.0),
    ("tai50_5.txt", 1, 7.5),
    ("tai50_10.txt", 1, 15.0),
]
RUNS = 10
SEED = 1  # the first run uses this seed, the next one SEED + 1, ...

# Iterated Greedy parameters
IG_D = 6  # number of jobs removed in the destruction step (see compare_d.py)
IG_T = 0.4  # temperature factor

# Genetic algorithm parameters (the first four are the values of Reeves, 1995)
GA_SIZE = 30  # number of orders in the population
GA_MUTATION = 0.8  # first value of the mutation rate
GA_DECAY = 0.99  # the mutation rate is multiplied by this after every child
GA_THRESHOLD = 0.95  # best / average makespan above this resets the mutation rate
GA_LS = 0.05  # probability of local search on a child (see compare_ls.py)

INSTANCE_DIR = Path(__file__).parent / "instances"


# Every run_... function takes (p, time_limit) and returns
# (best order, its makespan, the second at which it was found).


def run_neh(p, time_limit):
    # NEH stops by itself, so it does not need the time limit.
    start = time.perf_counter()
    order, value = neh(p)
    return order, value, time.perf_counter() - start


def run_iterated_greedy(p, time_limit):
    times = [x for row in p for x in row]
    temperature = IG_T * sum(times) / len(times) / 10
    return iterated_greedy(p, IG_D, temperature, time_limit)


def run_genetic_algorithm(p, time_limit):
    return genetic_algorithm(
        p, GA_SIZE, GA_MUTATION, GA_DECAY, GA_THRESHOLD, GA_LS, time_limit
    )


# To add an algorithm, write its run_... function and add one line here.
ALGORITHMS = [
    ("NEH", run_neh),
    ("IG", run_iterated_greedy),
    ("GA", run_genetic_algorithm),
]


def run_experiment(algorithm, p, time_limit):
    """Run one algorithm RUNS times on one instance and return the table values."""
    results = []  # one (makespan, time of finding it, total time) per run
    for run in range(RUNS):
        random.seed(SEED + run)
        start = time.perf_counter()
        order, value, best_time = algorithm(p, time_limit)
        total_time = time.perf_counter() - start
        # Do not trust the algorithm: check its answer.
        if sorted(order) != list(range(len(p[0]))) or makespan(order, p) != value:
            raise ValueError(f"{algorithm.__name__} returned a wrong result")
        results.append((value, best_time, total_time))

    best = min(value for value, _, _ in results)
    average = sum(value for value, _, _ in results) / RUNS
    # Fastest among the runs that reached the best makespan.
    time_of_best = min(t for value, t, _ in results if value == best)
    average_time = sum(total for _, _, total in results) / RUNS
    return best, average, time_of_best, average_time


def main():
    # "python main.py" runs everything, "python main.py GA" only the GA.
    labels = sys.argv[1:] or [label for label, _ in ALGORITHMS]
    # NEH stops by itself; the others use the whole time limit in every run.
    timed = [label for label in labels if label != "NEH"]
    seconds = len(timed) * RUNS * sum(limit for _, _, limit in EXPERIMENTS)
    minutes = max(1, math.ceil(seconds / 60))
    print(f"{RUNS} runs per instance, this takes up to {minutes} min.\n", flush=True)
    print(
        f"{'Instance':<14}{'Upper':>7}  {'Algorithm':<10}{'Best':>7}{'Average':>10}"
        f"{'Best time(s)':>14}{'Avg time(s)':>13}"
    )
    for file_name, number, time_limit in EXPERIMENTS:
        instance = read_instances(INSTANCE_DIR / file_name)[number - 1]
        name = f"{file_name.removesuffix('.txt')} #{number}"
        for label, algorithm in ALGORITHMS:
            if label not in labels:
                continue
            best, average, time_of_best, average_time = run_experiment(
                algorithm, instance["p"], time_limit
            )
            print(
                f"{name:<14}{instance['upper']:>7}  {label:<10}{best:>7}{average:>10.1f}"
                f"{time_of_best:>14.3f}{average_time:>13.3f}",
                flush=True,
            )


if __name__ == "__main__":
    main()
