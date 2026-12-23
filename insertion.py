from makespan import makespan


def best_insertion(order, job, p):
    """Try the job in every position and return the best order and its makespan."""
    best_order = None
    best_value = float("inf")
    for pos in range(len(order) + 1):
        candidate = order[:pos] + [job] + order[pos:]
        value = makespan(candidate, p)
        if value < best_value:
            best_value = value
            best_order = candidate
    return best_order, best_value
