from streamlit_prototype.app.solver import *
from streamlit_prototype.app.parser import Person

def test_find_groups_standard():
    persons = [Person("Alice", {"Gruppe A": 4, "Gruppe B": 3}, ["Gruppe C", "Gruppe D"])]
    groups = find_groups(persons)
    assert len(groups) == 4
    assert groups == ["Gruppe A", "Gruppe B", "Gruppe C", "Gruppe D"]