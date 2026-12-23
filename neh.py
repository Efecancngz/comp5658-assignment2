from insertion import best_insertion


def neh(p):
    """NEH heuristic (Nawaz, Enscore and Ham, 1983)."""
    n = len(p[0])
    totals = [sum(row[j] for row in p) for j in range(n)]
    jobs = sorted(range(n), key=lambda j: totals[j], reverse=True)
    order = []
    for job in jobs:
        order, value = best_insertion(order, job, p)
    return order, value
