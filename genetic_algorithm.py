import random
import time

from local_search import local_search
from makespan import makespan
from neh import neh


def select_parent(population):
    """Choose one order by rank. The population is sorted from worst to best.

    The worst order has weight 1, the next one 2, ..., the best one the
    highest weight, so better orders become parents more often.
    """
    ranks = range(1, len(population) + 1)
    return random.choices(population, weights=ranks)[0][1]


def crossover(parent1, parent2):
    """Keep the front of parent1, then add the other jobs in parent2's sequence."""
    cut = random.randint(1, len(parent1) - 1)
    front = parent1[:cut]
    return front + [job for job in parent2 if job not in front]


def shift_mutation(order):
    """Move one random job to another random position."""
    order = order[:]
    job = order.pop(random.randrange(len(order)))
    order.insert(random.randint(0, len(order)), job)
    return order


def genetic_algorithm(p, size, mutation, decay, threshold, ls_rate, time_limit):
    """Genetic algorithm (Reeves, 1995) with insertion local search.

    Returns the best order, its makespan and the second at which it was found.
    """
    start = time.perf_counter()
    n = len(p[0])

    # First population: the NEH order and random orders.
    order, value = neh(p)
    population = [(value, order)]
    while len(population) < size:
        order = random.sample(range(n), n)
        population.append((makespan(order, p), order))
    population.sort(reverse=True)  # worst first, best last
    best_value, best_order = population[-1]
    best_time = time.perf_counter() - start
    rate = mutation

    while time.perf_counter() - start < time_limit:
        # 1. Selection and crossover
        child = crossover(select_parent(population), select_parent(population))
        # 2. Mutation
        if random.random() < rate:
            child = shift_mutation(child)
        # 3. Local search
        if random.random() < ls_rate:
            child, value = local_search(child, p)
        else:
            value = makespan(child, p)
        # 4. Replacement: the child takes the place of a random order that is
        # not better than the average. A copy of an existing order is not added.
        average = sum(v for v, _ in population) / size
        weak = [i for i, (v, _) in enumerate(population) if v >= average]
        if (value, child) not in population:
            population[random.choice(weak)] = (value, child)
            population.sort(reverse=True)
            if value < best_value:
                best_value, best_order = value, child
                best_time = time.perf_counter() - start
        # 5. The mutation rate falls slowly, and goes back to its first value
        # when the orders in the population have become too similar.
        rate *= decay
        average = sum(v for v, _ in population) / size
        if population[-1][0] / average > threshold:
            rate = mutation

    return best_order, best_value, best_time
