from streamlit_prototype.app.utils.solver import solve_assignment
from streamlit_prototype.app.utils.parser import Person
from streamlit_prototype.app.utils.config import settings


# Hilfsmethode für solver-tests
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


# solve_groups tests
def test_solve_assignment_standard():
    persons = [
        Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe C", "Gruppe D"]),
        Person("Bob", {"Gruppe B": 4, "Gruppe C": 3}, ["Gruppe D", "Gruppe E"]),
        Person("Carl", {"Gruppe C": 4, "Gruppe D": 3}, ["Gruppe E", "Gruppe A"]),
        Person("Diana", {"Gruppe D": 4, "Gruppe E": 3}, ["Gruppe A", "Gruppe B"]),
        Person("Eve", {"Gruppe E": 4, "Gruppe A": 3}, ["Gruppe B", "Gruppe C"]),
    ]
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is not None
    assert len(df) == 5
    assert set(df[settings.NAME_COL]) == {"Alice", "Bob", "Carl", "Diana", "Eve"}
    assert df[settings.GROUP_COL].value_counts().max() <= 1


def test_solve_assignment_unsat():
    persons = [Person("Alice", {"Gruppe A": 4}, []), Person("Bob", {"Gruppe A": 4}, [])]
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is None


def test_solve_assignment_exclusions():
    persons = [Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe A"])]
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is not None
    assert df.iloc[0][settings.GROUP_COL] == "Gruppe B"


def test_solve_assignment_prefers_higher_score():
    persons = [
        Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, []),
    ]
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is not None
    assert df.iloc[0][settings.GROUP_COL] == "Gruppe A"
    assert df.iloc[0][settings.SCORE_COL] == 4


def test_solve_assignment_empty_persons():
    persons = []
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is None


def test_solve_assignment_no_groups():
    persons = [Person("Alice", {}, [])]
    groups = find_groups(persons)
    df = solve_assignment(persons, groups, capacity=1)
    assert df is None
