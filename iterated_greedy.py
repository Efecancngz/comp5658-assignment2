import math
import random
import time

from insertion import best_insertion
from local_search import local_search
from neh import neh


def iterated_greedy(p, d, temperature, time_limit):
    """Iterated Greedy (Ruiz and Stützle, 2007).

    Returns the best order, its makespan and the second at which it was found.
    """
    start = time.perf_counter()
    order, value = neh(p)
    order, value = local_search(order, p)
    best_order, best_value = order, value
    best_time = time.perf_counter() - start

    while time.perf_counter() - start < time_limit:
        # 1. Destruction
        removed = random.sample(order, d)
        candidate = [j for j in order if j not in removed]
        # 2. Construction
        for job in removed:
            candidate, cand_value = best_insertion(candidate, job, p)
        # 3. Local search
        candidate, cand_value = local_search(candidate, p)
        # 4. Acceptance
        diff = cand_value - value
        if diff <= 0 or random.random() < math.exp(-diff / temperature):
            order, value = candidate, cand_value
            if value < best_value:
                best_order, best_value = order, value
                best_time = time.perf_counter() - start

    return best_order, best_value, best_time
