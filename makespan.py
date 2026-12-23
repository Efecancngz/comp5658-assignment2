def makespan(order, p):
    """Return the time at which the last job leaves the last machine."""
    m = len(p)
    finish = [0] * m
    for job in order:
        finish[0] += p[0][job]
        for i in range(1, m):
            # Wait for both the machine and the job, then process the job.
            finish[i] = max(finish[i], finish[i - 1]) + p[i][job]
    return finish[-1]
