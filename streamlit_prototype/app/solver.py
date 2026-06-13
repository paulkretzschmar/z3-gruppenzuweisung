import pandas as pd
from z3 import If, Int, Optimize, Or, Sum, sat
from streamlit_prototype.app.globals import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)


def solve_assignment(persons, groups, capacity):
    # initialisieren
    solver = Optimize()
    # timeout für crashes
    solver.set("timeout", 30000)
    # guard conditions
    if not persons or not groups or (len(persons) > len(groups) * capacity):
        return None
    # variablen
    groups_map = {group: i for i, group in enumerate(groups)}
    person_vars = []
    score_per_person = []
    for i, p in enumerate(persons):
        x = Int(f"person_{i}")
        person_vars.append(x)
        # ausschlüsse pro person
        allowed_indices = [groups_map[g] for g in groups if g not in p.excluded]
        if not allowed_indices:
            return None
        solver.add(Or([x == idx for idx in allowed_indices]))
        # score pro person
        p_score = Sum(
            [If(x == groups_map[g], s, 0) for g, s in p.preferred_with_scores.items()]
        )
        score_per_person.append(p_score)
    # kapazität
    for group in groups:
        group_index = groups_map[group]
        count = Sum([If(pv == group_index, 1, 0) for pv in person_vars])
        solver.add(count <= capacity)
    # symmetrie brechen
    for i in range(len(persons) - 1):
        p1 = persons[i]
        p2 = persons[i + 1]
        same_preferences = p1.preferred_with_scores == p2.preferred_with_scores
        same_exclusions = set(p1.excluded) == set(p2.excluded)
        if same_preferences and same_exclusions:
            solver.add(person_vars[i] <= person_vars[i + 1])
    # zielfunktionen
    zero_scores = Sum([If(score == 0, 1, 0) for score in score_per_person])
    total_score = Sum(score_per_person)
    # optimierungen
    solver.minimize(zero_scores)
    solver.maximize(total_score)
    # solven
    status = solver.check()
    if status != sat:
        return None
    model = solver.model()
    assignments = []
    for index, p in enumerate(persons):
        group_index = model[person_vars[index]].as_long()
        assigned_group = groups[group_index]
        assignments.append(
            [p.name, assigned_group, p.preferred_with_scores.get(assigned_group, 0)]
        )
    return pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
