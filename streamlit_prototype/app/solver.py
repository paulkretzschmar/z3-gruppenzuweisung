import pandas as pd
from z3 import Optimize, If, Int, Or, Sum, sat
from streamlit_prototype.app.globals import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)


def solve_assignment(persons, groups, capacity):
    # initialisieren
    solver = Optimize()
    solver.set(priority="lex")
    # timeout für crashes
    solver.set("timeout", 30000)
    # guard conditions
    if not persons or not groups or (len(persons) > len(groups) * capacity):
        return None
    # vars erstellen
    group_indices = {g: i for i, g in enumerate(groups)}
    person_vars = []
    score_vars = []
    zero_scores = []
    for i, p in enumerate(persons):
        x = Int(f"person_{i}")
        person_vars.append(x)
        # ausschlüsse
        allowed_indices = [group_indices[g] for g in groups if g not in p.excluded]
        if not allowed_indices:
            return None
        solver.add(Or([x == idx for idx in allowed_indices]))
        # scores
        score_map = {group_indices[g]: s for g, s in p.preferred_with_scores.items()}
        score_var = Int(f"score_{i}")
        #
        solver.add(score_var == Sum([If(x == gi, s, 0) for gi, s in score_map.items()]))
        score_vars.append(score_var)
        # bad assignment (score == 0)
        zero_scores.append(If(score_var == 0, 1, 0))
    # kapazität
    for group in groups:
        gi = group_indices[group]
        count = Sum([If(pv == gi, 1, 0) for pv in person_vars])
        solver.add(count <= capacity)
    # zielfunktionen
    total_zero_scores = Sum(zero_scores)
    total_score = Sum(score_vars)
    # optimierungen
    solver.minimize(total_zero_scores)
    solver.maximize(total_score)
    # auf lösbarkeit prüfen
    if solver.check() != sat:
        return None
    # finale zuweisung extrahieren
    model = solver.model()
    assignments = []
    for index, p in enumerate(persons):
        group_index = model[person_vars[index]].as_long()
        assigned_group = groups[group_index]
        assignments.append(
            [p.name, assigned_group, p.preferred_with_scores.get(assigned_group, 0)]
        )
    # zuweisung zurückgeben
    return pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
