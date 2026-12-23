def read_instances(path):
    """Read every instance in a Taillard file.

    Each instance is a dict. Its "p" table is used as p[machine][job].
    """
    with open(path) as file:
        lines = [line.split() for line in file if line.strip()]

    instances = []
    i = 0
    while i < len(lines):
        # lines[i] is a title, lines[i + 1] holds the numbers,
        # lines[i + 2] is a title, then there is one line per machine.
        n, m, seed, upper, lower = [int(x) for x in lines[i + 1]]
        p = [[int(x) for x in row] for row in lines[i + 3 : i + 3 + m]]
        if len(p) != m or any(len(row) != n for row in p):
            raise ValueError(f"Unexpected format in {path}")
        instances.append({"n": n, "m": m, "upper": upper, "p": p})
        i += 3 + m
    return instances
