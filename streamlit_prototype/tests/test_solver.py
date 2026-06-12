from streamlit_prototype.app.solver import solve_assignment, find_groups
from streamlit_prototype.app.parser import Person
from streamlit_prototype.app.globals import NAME_COL, GROUP_COL, SCORE_COL


# find_groups tests
def test_find_groups_standard():
    persons = [
        Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe C", "Gruppe D"]),
        Person("Bob", {"Gruppe B": 4, "Gruppe C": 3}, ["Gruppe D", "Gruppe E"]),
    ]
    groups = find_groups(persons)
    assert groups == ["Gruppe A", "Gruppe B", "Gruppe C", "Gruppe D", "Gruppe E"]


def test_find_groups_only_exclusions():
    persons = [Person("Alice", {}, ["Gruppe C", "Gruppe D"])]
    groups = find_groups(persons)
    assert groups == ["Gruppe C", "Gruppe D"]


def test_find_groups_empty():
    groups = find_groups([])
    assert len(groups) == 0
    assert groups == []


# solve_groups tests
def test_solve_assignment_standard():
    persons = [
        Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe C", "Gruppe D"]),
        Person("Bob", {"Gruppe B": 4, "Gruppe C": 3}, ["Gruppe D", "Gruppe E"]),
        Person("Carl", {"Gruppe C": 4, "Gruppe D": 3}, ["Gruppe E", "Gruppe A"]),
        Person("Diana", {"Gruppe D": 4, "Gruppe E": 3}, ["Gruppe A", "Gruppe B"]),
        Person("Eve", {"Gruppe E": 4, "Gruppe A": 3}, ["Gruppe B", "Gruppe C"]),
    ]
    df = solve_assignment(persons, capacity=1)
    assert df is not None
    assert len(df) == 5
    assert set(df[NAME_COL]) == {"Alice", "Bob", "Carl", "Diana", "Eve"}
    assert df[GROUP_COL].value_counts().max() <= 1


def test_solve_assignment_unsat():
    persons = [Person("Alice", {"Gruppe A": 4}, []), Person("Bob", {"Gruppe A": 4}, [])]
    df = solve_assignment(persons, capacity=1)
    assert df is None


def test_solve_assignment_exclusions():
    persons = [Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe A"])]
    df = solve_assignment(persons, capacity=1)
    assert df is not None
    assert df.iloc[0][GROUP_COL] == "Gruppe B"


def test_solve_assignment_prefers_higher_score():
    persons = [
        Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, []),
    ]
    df = solve_assignment(persons, capacity=1)
    assert df is not None
    assert df.iloc[0][GROUP_COL] == "Gruppe A"
    assert df.iloc[0][SCORE_COL] == 4


def test_solve_assignment_empty_persons():
    persons = []
    df = solve_assignment(persons, capacity=1)
    assert df is None
