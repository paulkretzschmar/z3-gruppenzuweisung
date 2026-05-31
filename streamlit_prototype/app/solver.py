import pandas as pd
from z3 import *
from streamlit_prototype.app.globals import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)

def find_groups(persons):
    groups = []
    for p in persons:
        for group in p.preferred_with_scores.keys():
            if group not in groups:
                groups.append(group)
        for group in p.excluded:
            if group not in groups:
                groups.append(group)
    return groups

def solve_assignment(persons, capacity):
    # initialisieren
    solver = Optimize()
    groups = find_groups(persons)
    # guard conditions
    if not groups:
        return None
    # mappings
    groups_map = {group: i for i, group in enumerate(groups)}
    persons_map = {}
    # exclusions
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
    # score-optimierung
    total_score = Sum([
        If(persons_map[p.name] == groups_map[group], score, 0)
        for p in persons
        for group, score in p.preferred_with_scores.items()
    ])
    solver.maximize(total_score)
    # solven
    if solver.check() == sat:
        model = solver.model()
        assignments = []
        for p in persons:
            group_index = model[persons_map[p.name]].as_long()
            assigned_group = groups[group_index]
            assignments.append([
                p.name,
                assigned_group,
                p.preferred_with_scores.get(assigned_group, 0)
            ])
        df = pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
        return df
    else:
        return None
