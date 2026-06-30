import pandas as pd
from streamlit_prototype.app.utils.analyzer import (
    analyze_scores,
    analyze_unsat,
    calc_metrics,
)
from streamlit_prototype.tests.test_solver import find_groups
from streamlit_prototype.app.utils.parser import Person
from streamlit_prototype.app.utils.config import settings


# analyze_score tests
def test_analyze_scores_standard():
    df = pd.DataFrame(
        [["Alice", "G1", 4], ["Bob", "G2", 3]],
        columns=[settings.NAME_COL, settings.GROUP_COL, settings.SCORE_COL],
    )
    assert analyze_scores(df) is None


def test_analyze_scores_with_zero():
    df = pd.DataFrame(
        [["Alice", "G1", 4], ["Bob", "G2", 0]],
        columns=[settings.NAME_COL, settings.GROUP_COL, settings.SCORE_COL],
    )
    message = analyze_scores(df)
    assert message is not None
    assert "1 Teilnehmende" in message


# calc_metrics tests
def test_calc_metrics_standard():
    df = pd.DataFrame(
        [["Alice", "G1", 4], ["Bob", "G1", 2], ["Carl", "G2", 0]],
        columns=[settings.NAME_COL, settings.GROUP_COL, settings.SCORE_COL],
    )
    metrics = calc_metrics(df)
    assert metrics["participants"] == 3
    assert metrics["groups"] == 2
    assert metrics["zero_scores"] == 1
    assert metrics["average_score"] == 2.0


# analyze_unsat tests
def test_analyze_unsat_no_groups():
    message = analyze_unsat([], [], capacity=5)
    assert "keine Gruppen gefunden" in message


def test_analyze_unsat_insufficient_capacity():
    persons = [Person("A", {"G1": 2}, []), Person("B", {"G1": 2}, [])]
    groups = find_groups(persons)
    message = analyze_unsat(persons, groups, capacity=1)
    assert "Kapazität reicht nicht" in message


def test_analyze_unsat_too_many_exclusions():
    persons = [Person("A", {"G2": 2}, ["G1"]), Person("B", {}, ["G1"])]
    groups = find_groups(persons)
    message = analyze_unsat(persons, groups, capacity=1)
    assert "von zu vielen Teilnehmenden ausgeschlossen" in message
    assert "G1" in message
