import pandas as pd
from z3 import Optimize, If, Int, Or, Sum, sat
from streamlit_prototype.app.globals import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)


def build_problem(persons, groups, capacity):
    # initialisieren
    solver = Optimize()
    # timeout für crashes
    solver.set("timeout", 30000)
    # vars erstellen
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
    # zielfunktionen
    zero_scores = Sum([If(score == 0, 1, 0) for score in score_per_person])
    total_score = Sum(score_per_person)
    # zippen
    return (solver, person_vars, zero_scores, total_score)


def solve_assignment(persons, groups, capacity):
    # guard conditions
    if not persons or not groups or (len(persons) > len(groups) * capacity):
        return None
    # erstes problem bauen
    problem = build_problem(persons, groups, capacity)
    if problem is None:
        return None
    # entzippen
    solver, person_vars, zero_scores, total_score = problem
    # erste optimierung
    solver.minimize(zero_scores)
    # auf lösbarkeit prüfen
    status = solver.check()
    if status != sat:
        return None
    # optimierung merken
    model = solver.model()
    best_zero = model.evaluate(zero_scores, model_completion=True).as_long()
    # zweites problem bauen und entzippen
    problem = build_problem(persons, groups, capacity)
    solver, person_vars, zero_scores, total_score = problem
    # vorherige optimierung übernehmen
    solver.add(zero_scores == best_zero)
    # zweite optimierung
    solver.maximize(total_score)
    # auf lösbarkeit prüfen
    status = solver.check()
    if status != sat:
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
