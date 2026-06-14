import pandas as pd
from z3 import Optimize, Bool, If, Sum, Not, Or, sat
from utils.constants import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)


def solve_assignment(persons, groups, capacity):
    # guard conditions
    if not persons or not groups or (len(persons) > len(groups) * capacity):
        return None
    # initialisieren
    solver = Optimize()
    solver.set(timeout=40000)
    solver.set(priority="lex")
    # matrix für person-zu-gruppe-assingnment
    assign = {}
    for i in range(len(persons)):
        for j in range(len(groups)):
            assign[(i, j)] = Bool(f"a_{i}_{j}")
    # symmetry-breaking für Personen mit identischen Wünschen
    signatures = {}
    for i, person in enumerate(persons):
        signature = (
            tuple(sorted(person.preferred_with_scores.items())),
            tuple(sorted(person.excluded)),
        )
        signatures.setdefault(signature, []).append(i)
    for indices in signatures.values():
        if len(indices) < 2:
            continue
        for k in range(len(indices) - 1):
            i1 = indices[k]
            i2 = indices[k + 1]
            for j in range(len(groups)):
                left = Sum([If(assign[(i1, g)], 1, 0) for g in range(j + 1)])
                right = Sum([If(assign[(i2, g)], 1, 0) for g in range(j + 1)])
                solver.add(left >= right)
    # eine gruppe pro person
    for i in range(len(persons)):
        solver.add(Sum([If(assign[(i, j)], 1, 0) for j in range(len(groups))]) == 1)
    # ausschlüsse
    for i, person in enumerate(persons):
        for j, group in enumerate(groups):
            if group in person.excluded:
                solver.add(Not(assign[(i, j)]))
    # kapazität
    for j in range(len(groups)):
        solver.add(
            Sum([If(assign[(i, j)], 1, 0) for i in range(len(persons))]) <= capacity
        )
    # zielfunktion als soft-constraints
    for i, person in enumerate(persons):
        preferred_groups = []
        for j, group in enumerate(groups):
            score = person.preferred_with_scores.get(group)
            if score is None:
                continue
            preferred_groups.append(assign[(i, j)])
            weight = 10**score
            solver.add_soft(assign[(i, j)], weight=str(weight))
        # person bekommt irgendeinen wunsch
        if preferred_groups:
            solver.add_soft(Or(preferred_groups), weight="1000000")
    # auf lösbarkeit prüfen
    if solver.check() != sat:
        return None
    # finale zuweisung extrahieren
    model = solver.model()
    assignments = []
    for i, person in enumerate(persons):
        assigned_group = None
        for j, group in enumerate(groups):
            if model.evaluate(assign[(i, j)]):
                assigned_group = group
                break
        assignments.append(
            [
                person.name,
                assigned_group,
                person.preferred_with_scores.get(assigned_group, 0),
            ]
        )
    # zuweisung zurückgeben
    return pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
