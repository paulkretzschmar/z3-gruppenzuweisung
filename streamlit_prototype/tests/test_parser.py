from io import StringIO
from streamlit_prototype.app.parser import parse_csv

def test_parse_csv_standard():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch,Ausschluss 1,Ausschluss 2
        Alice,Gruppe A,Gruppe B,Gruppe C,Gruppe D"""
    )
    persons = parse_csv(csv)
    assert len(persons) == 1
    assert persons[0].name == "Alice"
    assert persons[0].preferred_with_scores == {"Gruppe A": 4, "Gruppe B": 3}
    assert persons[0].excluded == ["Gruppe C", "Gruppe D"]

def test_parse_csv_missing_values():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch,Ausschluss 1
        Alice,Gruppe A,,Gruppe C"""
    )
    persons = parse_csv(csv)
    assert persons[0].preferred_with_scores == {"Gruppe A": 4}
    assert persons[0].excluded == ["Gruppe C"]

def test_parse_csv_no_exclusions():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch
        Alice,Gruppe A,Gruppe B"""
    )
    persons = parse_csv(csv)
    assert persons[0].excluded == []

def test_parse_csv_multiple_persons():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch
        Alice,Gruppe A,Gruppe B
        Bob,Gruppe C,Gruppe D"""
    )
    persons = parse_csv(csv)
    assert len(persons) == 2
    assert persons[1].name == "Bob"
    assert persons[1].preferred_with_scores == {"Gruppe C": 4, "Gruppe D": 3}

def test_parse_csv_strips_whitespace():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch
        Alice , Gruppe A , Gruppe B """
    )
    persons = parse_csv(csv)
    assert persons[0].name == "Alice"
    assert list(persons[0].preferred_with_scores.keys()) == ["Gruppe A", "Gruppe B"]

def test_parse_csv_no_preferences():
    csv = StringIO(
        """Vollständiger Name
        Alice"""
    )
    persons = parse_csv(csv)
    assert persons[0].preferred_with_scores == {}