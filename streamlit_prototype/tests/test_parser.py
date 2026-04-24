from io import StringIO
from streamlit_prototype.app.parser import parse_csv

def test_parse_csv():
    csv = StringIO(
        """Vollständiger Name,Erstwunsch,Zweitwunsch,Ausschluss 1,Ausschluss 2
        Alice,Gruppe A,Gruppe B,Gruppe C,Gruppe D"""
    )
    #
    persons = parse_csv(csv)
    #
    assert len(persons) == 1
    assert persons[0].name == "Alice"
    assert persons[0].preferred_with_scores == {"Gruppe A": 3, "Gruppe B": 2}
    assert persons[0].excluded == ["Gruppe C", "Gruppe D"]
