"""The registration rules from the case study, as code."""


def problems(chosen, units, prerequisites, passed, low=15, high=24):
    total = sum(units[c] for c in chosen)
    out = []
    if not low <= total <= high:
        out.append(f"{total} units is outside {low}-{high}")
    for course in chosen:
        missing = set(prerequisites.get(course, [])) - set(passed)
        if missing:
            out.append(f"{course} needs {', '.join(sorted(missing))}")
    return out


if __name__ == "__main__":
    units = {"CSC201": 3, "CSC301": 3}
    print(problems(["CSC201", "CSC301"], units, {"CSC301": ["CSC201"]}, passed=[]))
