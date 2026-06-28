import time
import logging
import pandas as pd
from z3 import Optimize, Bool, If, Sum, Not, sat
from .constants import (
    NAME_COL,
    GROUP_COL,
    SCORE_COL,
)

logger = logging.getLogger(__name__)


def solve_assignment(persons, groups, capacity):
    # guard conditions
    if not persons or not groups or (len(persons) > len(groups) * capacity):
        return None
    # solver und startzeit initialisieren
    start = time.perf_counter()
    solver = Optimize()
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
    # zielfunktionen
    score_terms = []
    zero_score_terms = []
    for i, person in enumerate(persons):
        person_score = Sum(
            [
                If(assign[(i, j)], person.preferred_with_scores.get(groups[j], 0), 0)
                for j in range(len(groups))
            ]
        )
        zero_score_terms.append(If(person_score == 0, 1, 0))
        score_terms.append(person_score)
    total_zero_scores = Sum(zero_score_terms)
    total_score = Sum(score_terms)
    # optimierungen
    solver.minimize(total_zero_scores)
    solver.maximize(total_score)
    # zeit-tracking für initialisierung und erstellung
    logger.info("   Erstellt fertig nach %.3fs", time.perf_counter() - start)
    # auf lösbarkeit prüfen und optimieren + zeit-tracking
    optimize_start = time.perf_counter()
    if solver.check() != sat:
        return None
    logger.info(
        "   Optimierung fertig nach %.3fs", time.perf_counter() - optimize_start
    )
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
    # zuweisung alphabetisch sortieren und zurückgeben
    df = pd.DataFrame(assignments, columns=[NAME_COL, GROUP_COL, SCORE_COL])
    df = df.sort_values(by=NAME_COL).reset_index(drop=True)
    # zeit-tracking gesamt
    logger.info("   Gesamtzeit: %.3fs\n", time.perf_counter() - start)
    return df
