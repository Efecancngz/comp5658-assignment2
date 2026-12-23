import random

from insertion import best_insertion
from makespan import makespan


def local_search(order, p):
    """Reinsert the jobs one by one until a full round brings no improvement."""
    best_value = makespan(order, p)
    improved = True
    while improved:
        improved = False
        for job in random.sample(order, len(order)):
            rest = [j for j in order if j != job]
            candidate, value = best_insertion(rest, job, p)
            if value < best_value:
                order, best_value = candidate, value
                improved = True
    return order, best_value
