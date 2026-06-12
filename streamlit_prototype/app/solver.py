import pandas as pd
from z3 import If, Int, Optimize, Or, Sum, sat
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
    person_vars = []
    # exclusions
    for person_index, p in enumerate(persons):
        x = Int(f"person_{person_index}")
        person_vars.append(x)
        allowed_groups = [g for g in groups if g not in p.excluded]
        solver.add(Or([x == groups_map[g] for g in allowed_groups]))
    # kapazität
    for group in groups:
        group_index = groups_map[group]
        count = Sum(
            [
                If(person_vars[index] == group_index, 1, 0)
                for index, _ in enumerate(persons)
            ]
        )
        solver.add(count <= capacity)
    # score pro person berechnen
    score_per_person = [
        Sum(
            [
                If(person_vars[index] == groups_map[group], score, 0)
                for group, score in p.preferred_with_scores.items()
            ]
        )
        for index, p in enumerate(persons)
    ]
    # score-optimierung
    zero_scores = Sum([If(score == 0, 1, 0) for score in score_per_person])
    min_score = Int("min_score")
    for score in score_per_person:
        solver.add(min_score <= score)
    total_score = Sum(score_per_person)
    solver.minimize(zero_scores)
    solver.maximize(min_score)
    solver.maximize(total_score)
    # solven
    if solver.check() == sat:
        model = solver.model()
        assignments = []
        for index, p in enumerate(persons):
            group_index = model[person_vars[index]].as_long()
            assigned_group = groups[group_index]
            assignments.append(
                [p.name, assigned_group, p.preferred_with_scores.get(assigned_group, 0)]
            )
        df = pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
        return df
    else:
        return None
