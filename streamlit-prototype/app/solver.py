import pandas as pd
from z3 import *
from globals import OUTPUT_COLUMNS

def find_groups(persons):
    groups = []
    for p in persons:
        for choice in p.preferred:
            if choice not in groups:
                groups.append(choice)
        for exclusion in p.excluded:
            if exclusion not in groups:
                groups.append(exclusion)
    return groups

def solve_groups(persons, groups, capacity):
    # solver initialisieren
    solver = Solver()
    # mappings
    groups_map = {group: i for i, group in enumerate(groups)}
    persons_map = {}
    for p in persons:
        x = Int(p.name)
        persons_map[p.name] = x
        allowed_groups = [g for g in groups if g not in p.excluded]
        solver.add(Or([x == groups_map[g] for g in allowed_groups]))
    # kapazität
    for group in groups:
        group_index = groups_map[group]
        count = Sum([If(persons_map[p.name] == group_index, 1, 0) for p in persons])
        solver.add(count <= capacity)
    # solven
    if solver.check() == sat:
        model = solver.model()
        assignments = []
        for p in persons:
            group_index = model[persons_map[p.name]].as_long()
            assignments.append([p.name, groups[group_index]])
        df = pd.DataFrame(assignments, columns=OUTPUT_COLUMNS)
        return df
    else:
        return None