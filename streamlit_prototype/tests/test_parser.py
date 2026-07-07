from io import StringIO
from streamlit_prototype.app.utils.parser import parse_csv


# parse_csv tests
def test_parse_csv_standard():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch,Ausschluss 1,Ausschluss 2
        Alice,Gruppe A,Gruppe B,Gruppe C,Gruppe D
        Bob,Gruppe B,Gruppe C,Gruppe D,Gruppe E"""
    )
    persons, groups = parse_csv(csv)
    assert len(persons) == 2
    if persons[0].name == "Alice":
        assert persons[0].preferred_with_scores == {"Gruppe A": 2, "Gruppe B": 1}
        assert persons[0].excluded == ["Gruppe C", "Gruppe D"]
        assert persons[1].name == "Bob"
        assert persons[1].preferred_with_scores == {"Gruppe B": 2, "Gruppe C": 1}
        assert persons[1].excluded == ["Gruppe D", "Gruppe E"]
    else:
        assert persons[0].preferred_with_scores == {"Gruppe B": 2, "Gruppe C": 1}
        assert persons[0].excluded == ["Gruppe D", "Gruppe E"]
        assert persons[1].name == "Alice"
        assert persons[1].preferred_with_scores == {"Gruppe A": 2, "Gruppe B": 1}
        assert persons[1].excluded == ["Gruppe C", "Gruppe D"]
    assert "Gruppe A" in groups
    assert len(groups) == 5


def test_parse_csv_missing_values():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch,Ausschluss 1
        Alice,Gruppe A,,Gruppe C"""
    )
    persons, groups = parse_csv(csv)
    assert len(persons) == 1
    assert persons[0].name == "Alice"
    assert persons[0].preferred_with_scores == {"Gruppe A": 2}
    assert persons[0].excluded == ["Gruppe C"]
    assert set(groups) == {"Gruppe A", "Gruppe C"}


def test_parse_csv_no_exclusions():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch
        Alice,Gruppe A,Gruppe B"""
    )
    persons, groups = parse_csv(csv)
    assert persons[0].preferred_with_scores == {"Gruppe A": 2, "Gruppe B": 1}
    assert persons[0].excluded == []
    assert set(groups) == {"Gruppe A", "Gruppe B"}


def test_parse_csv_strips_whitespace():
    csv = StringIO(
        """Vollständiger Name,Ausschluss 1,Ausschluss 2
        Alice , Gruppe A , Gruppe B """
    )
    persons, groups = parse_csv(csv)
    assert persons[0].name == "Alice"
    assert persons[0].excluded == ["Gruppe A", "Gruppe B"]
    assert set(groups) == {"Gruppe A", "Gruppe B"}


def test_parse_csv_no_preferences():
    csv = StringIO(
        """Vollständiger Name
        Alice"""
    )
    persons, groups = parse_csv(csv)
    assert len(persons) == 1
    assert persons[0].name == "Alice"
    assert persons[0].preferred_with_scores == {}
    assert persons[0].excluded == []
    assert len(groups) == 0
